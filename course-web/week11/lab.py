"""11회차 실습 · 화성 탐사차의 바퀴 — 임무가 끝날 때까지의 평균 시간과 그때까지 버틸 확률을 구한다."""
import math
import random

WHEELS = 6          # 바퀴 수
LIMIT = 3           # 멈춘 바퀴가 이만큼이면 임무 끝 (흡수)
MTTF = 2000.0       # 바퀴 하나가 멈추기까지 평균 (화성일)
STRONG = 3000.0     # 강화 바퀴의 평균
REVIVE = 400.0      # 멈춘 바퀴 하나를 원격 명령으로 되살리는 평균 시간
GOAL = 900.0        # 기본 임무 기간
RUNS = 2000         # 흉내 낼 임무 수
SEED = 11


def moves(k, mttf, revive):
    """멈춘 바퀴가 k 개일 때 가능한 (율, 다음 k). 되살리기는 한 번에 하나씩이고 LIMIT 에 닿으면 모두 막힌다."""
    if k >= LIMIT:
        return []                                   # inhibitor arc 가 두 전이를 막는다: 흡수 상태
    out = [((WHEELS - k) / mttf, k + 1)]
    if k and revive:
        out.append((1 / revive, k - 1))
    return out


def minus_qt(mttf, revive):
    """일시 상태(k < LIMIT)의 행과 열만 남긴 -Q_T."""
    a = [[0.0] * LIMIT for _ in range(LIMIT)]
    for k in range(LIMIT):
        for rate, n in moves(k, mttf, revive):
            a[k][k] += rate
            if n < LIMIT:
                a[k][n] -= rate
    return a


def inverse(a):
    """가우스-조르당 소거로 역행렬을 구한다. -Q_T 의 역행렬이 기본행렬 N 이다."""
    n = len(a)
    w = [row[:] + [float(i == j) for j in range(n)] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(w[r][c]))
        w[c], w[p] = w[p], w[c]
        w[c] = [x / w[c][c] for x in w[c]]
        for r in range(n):
            if r != c:
                w[r] = [x - w[r][c] * y for x, y in zip(w[r], w[c])]
    return [row[n:] for row in w]


def survival(t, mttf, revive, start=0):
    """균등화로 구한 P(T > t): 시각 t 에 아직 일시 상태에 있을 확률."""
    lam = WHEELS / mttf + (1 / revive if revive else 0)
    v = [float(k == start) for k in range(LIMIT)]
    total, n = 0.0, 0
    while n < lam * t + 12 * math.sqrt(lam * t) + 20:
        total += sum(v) * (math.exp(n * math.log(lam * t) - lam * t - math.lgamma(n + 1)) if t else n == 0)
        nxt = v[:]
        for k in range(LIMIT):
            for rate, m in moves(k, mttf, revive):
                nxt[k] -= v[k] * rate / lam
                if m < LIMIT:
                    nxt[m] += v[k] * rate / lam
        v, n = nxt, n + 1
    return total


def mission(rng, mttf, revive):
    """임무 하나를 토큰 게임으로 흉내 내어 끝난 시각을 돌려준다."""
    k, t = 0, 0.0
    while k < LIMIT:
        opts = moves(k, mttf, revive)
        total = sum(r for r, _ in opts)
        t += rng.expovariate(total)
        k = opts[0][1] if rng.random() * total < opts[0][0] else opts[1][1]
    return t


PLANS = {"그대로": (MTTF, None), "강화 바퀴": (STRONG, None), "원격 복구": (MTTF, REVIVE)}
rng, result = random.Random(SEED), {}
for name, (mttf, revive) in PLANS.items():
    N = inverse(minus_qt(mttf, revive))
    mean = [sum(row) for row in N]                                  # m = N·1
    sd = math.sqrt(2 * sum(a * b for a, b in zip(N[0], mean)) - mean[0]**2)
    times = [mission(rng, mttf, revive) for _ in range(RUNS)]
    result[name] = dict(N=N, mean=mean, sd=sd, times=times)

print("원격 복구의 기본행렬 N (행: 출발, 열: 머문 상태, 멈춘 바퀴 0·1·2개)")
for k, row in enumerate(result["원격 복구"]["N"]):
    print(f"  {k}개에서 출발  " + "  ".join(f"{x:8.2f}" for x in row) + f"   합 {sum(row):8.2f}")

print("\n방안        평균(화성일)  표준편차  흉내 낸 평균")
for name, r in result.items():
    print(f"  {name}{' ' * (10 - 2 * len(name) + name.count(' '))}{r['mean'][0]:8.2f}   {r['sd']:8.2f}   {sum(r['times']) / RUNS:8.1f}")

print("\n버틸 확률 P(T > t)")
print("  t(화성일)  " + "  ".join(PLANS))
for t in (300, 600, GOAL, 1200, 1800, 3000):
    print(f"  {t:6.0f}     " + "   ".join(f"{survival(t, *p):.4f}" for p in PLANS.values()))

for name, p in PLANS.items():
    r = result[name]
    s = survival(GOAL, *p)
    assert abs(sum(r["times"]) / RUNS - r["mean"][0]) < 4 * r["sd"] / math.sqrt(RUNS)
    assert abs(sum(t > GOAL for t in r["times"]) / RUNS - s) < 4 * math.sqrt(s * (1 - s) / RUNS)
    if p[1] is None:                                                # 복구가 없으면 닫힌 식이 있다
        q = 1 - math.exp(-GOAL / p[0])                              # 바퀴 하나가 GOAL 안에 멈출 확률
        assert abs(s - sum(math.comb(WHEELS, k) * q**k * (1 - q)**(WHEELS - k) for k in range(LIMIT))) < 1e-9
        assert abs(r["mean"][0] - sum(p[0] / (WHEELS - k) for k in range(LIMIT))) < 1e-6
m = result["원격 복구"]["mean"][0]
area = sum(survival(m / 12 * i, MTTF, REVIVE) * m / 12 * (0.5 if i == 0 else 1) for i in range(121))
assert abs(area - m) < 0.003 * m                     # 생존 곡선 아래 면적(사다리꼴) = 평균
print("PASS 기본행렬, 생존 곡선의 면적, 이항식, 흉내 낸 임무가 모두 일치")
