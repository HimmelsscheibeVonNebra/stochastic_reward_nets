"""7회차 실습 · 지하철역 에스컬레이터 — 장기 비율 π 를 세 가지 방법으로 구해 비교한다."""
import random

CHECK_EVERY = 100.0     # 정기 점검까지 평균 운행 시간
FAIL_EVERY = 400.0      # 고장까지 평균 운행 시간
REPAIR = 20.0           # 수리 한 건의 평균 시간
CHECK = 2.0             # 점검 한 번의 평균 시간 (수리가 끝난 뒤에도 점검을 통과해야 다시 돈다)
MONTH = 600.0           # 한 달 운행 시간 (하루 20시간 × 30일)
GOAL = 0.95             # 역장이 바라는 정상 운행 비율
SEED = 7
PLACES = ("Run", "Check", "Broken")
KOREAN = ("정상", "점검", "고장")


def model(check_every=CHECK_EVERY, fail_every=FAIL_EVERY, repair=REPAIR, check=CHECK):
    """전이 목록: 이름, 입력 place, 출력 place, 평균 지연."""
    return [("ToCheck", "Run", "Check", check_every), ("Fail", "Run", "Broken", fail_every),
            ("Repair", "Broken", "Check", repair), ("Pass", "Check", "Run", check)]


def generator(net):
    """토큰이 하나뿐이므로 상태는 토큰이 있는 place 다. q[i][j] 는 i 에서 j 로 가는 율."""
    q = [[0.0] * 3 for _ in range(3)]
    for _, a, b, delay in net:
        i, j = PLACES.index(a), PLACES.index(b)
        q[i][j] += 1 / delay
        q[i][i] -= 1 / delay
    return q


def direct(q):
    """직접법: πQ = 0 의 마지막 식을 Σπ = 1 로 바꾸고 가우스 소거로 푼다."""
    n = len(q)
    a = [[q[i][j] for i in range(n)] + [0.0] for j in range(n - 1)] + [[1.0] * (n + 1)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(a[r][c]))
        a[c], a[p] = a[p], a[c]
        a[c] = [v / a[c][c] for v in a[c]]
        for r in range(n):
            if r != c:
                a[r] = [x - a[r][c] * y for x, y in zip(a[r], a[c])]
    return [a[i][n] for i in range(n)]


def step(p, q, h):
    """확률을 한 번 옮긴다: p + h·pQ. h 가 1/(가장 큰 떠나는 율) 이하면 확률이 음수가 되지 않는다."""
    return [p[j] + h * sum(p[i] * q[i][j] for i in range(len(q))) for j in range(len(q))]


def iterate(q, start, tol=1e-12):
    """반복법: 변화가 tol 보다 작아질 때까지 옮긴다. (분포, 횟수) 를 돌려준다."""
    h, p, k = 1 / max(-q[i][i] for i in range(len(q))), start, 0
    while True:
        new, k = step(p, q, h), k + 1
        if max(abs(a - b) for a, b in zip(new, p)) < tol:
            return new, k
        p = new


def simulate(net, hours, rng):
    """토큰 게임: 상태마다 머문 시간의 비율과 들른 횟수의 비율."""
    out = {s: [(b, 1 / d) for _, a, b, d in net if a == s] for s in PLACES}
    s, t, spent, visits = "Run", 0.0, dict.fromkeys(PLACES, 0.0), dict.fromkeys(PLACES, 0)
    while t < hours:
        stay = min(rng.expovariate(sum(r for _, r in out[s])), hours - t)
        spent[s] += stay
        visits[s] += 1
        t += stay
        s = rng.choices([b for b, _ in out[s]], [r for _, r in out[s]])[0]
    return [spent[s] / hours for s in PLACES], [visits[s] / sum(visits.values()) for s in PLACES]


net = model()
q = generator(net)
pi = direct(q)
print("방법                     " + "".join(f"{k:>7}" for k in KOREAN) + "     반복")
print("직접법 (소거)          " + "".join(f"{v:10.6f}" for v in pi))
found = []
for name, start in zip(KOREAN, ([1.0, 0, 0], [0, 1.0, 0], [0, 0, 1.0])):
    p, k = iterate(q, start)
    found.append(p)
    print(f"반복법 ({name}에서 출발) " + "".join(f"{v:10.6f}" for v in p) + f"   {k}번")
share, visits = simulate(net, 200_000, random.Random(SEED))
print("토큰 게임 20만 시간    " + "".join(f"{v:10.6f}" for v in share))
print("  (들른 횟수의 비율)   " + "".join(f"{v:10.6f}" for v in visits))

print("\n한 달에 일어나는 횟수 (π × 율 × 600시간)")
flow = {n: pi[PLACES.index(a)] / d * MONTH for n, a, b, d in net}
print("  " + ", ".join(f"{n} {v:.3f}" for n, v in flow.items()))
for i, name in enumerate(PLACES):
    into, away = (sum(flow[t[0]] for t in net if t[k] == name) for k in (2, 1))
    print(f"  {KOREAN[i]}: 들어옴 {into:.3f} = 나감 {away:.3f}")
    assert abs(into - away) < 1e-9

print("\n설계                      정상 비율   한 달 멈춤   고장 횟수   목표")
rows = {}
for name, change in (("지금 그대로", {}), ("수리 20→10시간", {"repair": 10.0}), ("점검 2→1시간", {"check": 1.0}),
                     ("정기 점검을 없앰", {"check_every": 1e12})):
    up = direct(generator(model(**change)))[0]
    rows[name] = up
    print(f"  {name:<18}  {up:8.4f}   {(1 - up) * MONTH:7.2f}h   {up / FAIL_EVERY * MONTH:7.3f}   {'충족' if up >= GOAL else '미달'}")

broken = REPAIR / FAIL_EVERY                                # 닫힌 식: 1 : 점검 비 : 수리 비
ratio = [1, CHECK * (1 / CHECK_EVERY + 1 / FAIL_EVERY), broken]
assert all(abs(p - r / sum(ratio)) < 1e-12 for p, r in zip(pi, ratio))
assert all(abs(a - b) < 1e-10 for p in found for a, b in zip(p, pi))
assert all(abs(a - b) < 0.006 for a, b in zip(share, pi))
print("PASS 직접법·반복법·토큰 게임·닫힌 식이 모두 일치하고 흐름이 균형을 이룬다")
