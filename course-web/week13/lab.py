"""13회차 실습 · 새벽 공항의 보안 검색대 — 버리는 구간과 관측 길이를 바꿔 편향과 잡음을 잰다."""
import math
import random
import statistics

ARRIVE = 1.7        # 1분에 오는 승객 수 (율)
CHECK = 1.0         # 검색대 하나가 1분에 처리하는 승객 수 (율)
LANES = 2           # 열린 검색대 수
ROOM = 40           # 구역에 들어갈 수 있는 사람 수 (넘치면 다른 층으로 보낸다)
START = 0           # 문을 열 때 이미 있는 사람 수
DAY = 240           # 하루 기록의 길이 (분)
DAYS = 150          # 흉내 낼 날 수
BATCH = 200         # 긴 기록 하나를 자르는 묶음 길이 (분, BIN 의 배수)
BIN = 10            # 기록을 적는 간격 (분)
LIMIT = 5.5         # 평균 인원이 이보다 많으면 검색대를 하나 더 연다
SEED = 13


def record(rng, minutes, n=START):
    """토큰 게임을 minutes 분 동안 진행하고 BIN 분마다의 평균 인원을 적는다."""
    out, area, t, edge = [], 0.0, 0.0, BIN
    while True:
        up = ARRIVE if n < ROOM else 0.0
        total = up + CHECK * min(n, LANES)
        nxt = t + rng.expovariate(total)
        while nxt >= edge:                                  # 간격의 끝을 지나면 그때까지의 넓이를 적는다
            out.append((area + n * (edge - t)) / BIN)
            area, t, edge = 0.0, edge, edge + BIN
            if t >= minutes:
                return out
        area += n * (nxt - t)
        t = nxt
        n += 1 if rng.random() * total < up else -1


def steady():
    """이웃한 상태의 흐름이 같다는 식으로 정상분포를 구한다."""
    w = [1.0]
    for n in range(ROOM):
        w.append(w[-1] * ARRIVE / (CHECK * min(n + 1, LANES)))
    return [x / sum(w) for x in w]


def expected(minutes, n=START):
    """균등화로 구한 BIN 분마다의 평균 인원 기댓값 (시뮬레이션 없이)."""
    lam = ARRIVE + CHECK * LANES
    v, out = [float(i == n) for i in range(ROOM + 1)], []
    a = lam * BIN
    up = [ARRIVE / lam] * ROOM + [0.0]
    down = [CHECK * min(i, LANES) / lam for i in range(ROOM + 1)] + [0.0]
    step = [(1 - up[i] - down[i], up[i - 1], down[i + 1]) for i in range(ROOM + 1)]     # 머묾, 아래에서 옴, 위에서 옴
    for _ in range(minutes // BIN):
        pois, tail, end, mean = math.exp(-a), 1.0, [0.0] * (ROOM + 1), 0.0
        for k in range(int(a + 9 * math.sqrt(a)) + 10):
            tail -= pois                                    # 이 구간에 사건이 k 번보다 많을 확률
            mean += tail / a * sum(i * p for i, p in enumerate(v))
            end = [e + pois * p for e, p in zip(end, v)]
            v = [p * stay + below * u + above * d
                 for p, below, above, (stay, u, d) in zip(v, [0.0] + v, v[1:] + [0.0], step)]
            pois *= a / (k + 1)
        v = end
        out.append(mean)
    return out


pi = steady()
L = sum(n * p for n, p in enumerate(pi))
var = sum((n - L)**2 * p for n, p in enumerate(pi))
part, noise = 0.0, 0.0                                      # 긴 기록의 평균은 분산이 noise / T 에 가까워진다
for n in range(ROOM):
    part += (n - L) * pi[n]
    noise += 2 * part**2 / (ARRIVE * pi[n])
print(f"정상상태 평균 {L:.4f}명, 독립 표본 하나의 값어치를 하는 관측 시간 {noise / var:.1f}분\n")

rng = random.Random(SEED)
days = [record(rng, DAY) for _ in range(DAYS)]
exp = expected(DAY)
print(f"{DAYS}일의 기록, 시작 {START}명      기록 평균   95% 구간          기댓값    편향    판단")
result = {}
for w in (0, 60, 120):
    for end in (120, DAY):
        if w < end:
            x = [statistics.fmean(d[w // BIN:end // BIN]) for d in days]
            m, h = statistics.fmean(x), 1.96 * statistics.stdev(x) / math.sqrt(DAYS)
            e = statistics.fmean(exp[w // BIN:end // BIN])
            result[w, end] = m, h, e
            print(f"  {w:3d}분 버리고 {end}분까지     {m:6.3f}   [{m - h:.3f}, {m + h:.3f}]   {e:.3f}   {e - L:+.3f}   "
                  + ("연다" if m > LIMIT else "안 연다"))

long = record(rng, DAY * 100 + 200)[200 // BIN:]            # 긴 기록 하나, 앞의 200분은 버린다
T = len(long) * BIN
size = BATCH // BIN
batch = [statistics.fmean(long[i:i + size]) for i in range(0, len(long) - size + 1, size)]
se = {}
print(f"\n{T}분짜리 긴 기록 하나: 평균 {statistics.fmean(long):.3f}명")
for name, x in ((f"{BIN}분 값을 독립으로 봄", long), (f"{BATCH}분 묶음 평균", batch)):
    m = statistics.fmean(x)
    corr = sum((a - m) * (b - m) for a, b in zip(x, x[1:])) / sum((a - m)**2 for a in x)
    se[name] = statistics.stdev(x) / math.sqrt(len(x))
    print(f"  {name}: {len(x)}개, 이웃 상관 {corr:+.2f}, 표준오차 {se[name]:.3f}")
print(f"  이론이 말하는 표준오차 {math.sqrt(noise / T):.3f}")

for m, h, e in result.values():
    assert abs(m - e) < 2.1 * h                             # 기록 평균이 균등화의 기댓값 ±4 표준오차 안
rho = ARRIVE / (LANES * CHECK)
if LANES == 2:                                              # 방이 무한히 클 때의 닫힌 식과 견준다
    assert abs(L - 2 * rho / (1 - rho**2)) < 5 * ROOM * pi[-1] / (1 - rho)
assert abs(statistics.fmean(long) - L) < 4 * math.sqrt(noise / T)
assert abs(expected(400)[-1] - L) < 0.02                   # 오래 지나면 시작을 잊는다
print("PASS 기록 평균이 기댓값과 맞고, 편향은 시작 구간을 버려야만 사라진다")
