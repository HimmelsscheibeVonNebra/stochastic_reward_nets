"""10회차 실습 · 축제의 이동식 발전기 — 균등화로 시점 확률과 누적 정전 시간을 구한다."""
import math
import random

HOURS = 10.0            # 축제 길이 (정오부터 밤 10시까지)
SHOW = 8.0              # 본공연이 시작되는 시각 (밤 8시)
MTTF = 12.0             # 발전기 한 대가 고장 나기까지 평균 시간
MTTR = 2.0              # 수리 평균 시간 (기사 한 명)
CLOCK = 2 / 3           # 균등화의 시계 율 Λ: 어느 상태의 이탈률보다 작으면 안 된다
LOSS = 300              # 정전 한 시간의 손해 (만 원)
RENT = 150              # 둘째 발전기를 빌리는 값 (만 원)
EPS = 1e-12             # 급수에서 버려도 되는 꼬리 확률
SEED = 10


def rates(n):
    """발전기 n대. 상태 k = 도는 대수 n, …, 0 의 (상태 목록, 전이율 행렬 Q)."""
    states = list(range(n, -1, -1))
    q = [[0.0] * (n + 1) for _ in states]
    for i, up in enumerate(states):
        if up:
            q[i][i + 1] = up / MTTF
        if up < n:
            q[i][i - 1] = 1 / MTTR
        q[i][i] = -sum(q[i])
    return states, q


def uniform(n, t, start=0, clock=CLOCK, eps=EPS):
    """균등화: (π(t), [0, t] 에 상태마다 머문 평균 시간, 쓴 항의 수). start 는 처음 상태의 번호."""
    states, q = rates(n)
    assert clock >= max(-q[i][i] for i in range(n + 1)) - 1e-12, "Λ 가 이탈률보다 작다"
    size = range(n + 1)
    p = [[(i == j) + q[i][j] / clock for j in size] for i in size]
    v = [float(i == start) for i in size]
    w, tail = math.exp(-clock * t), 1.0                    # w = P(N = k), tail = P(N ≥ k)
    point, area, k = [0.0] * (n + 1), [0.0] * (n + 1), 0
    while tail > eps:
        tail = max(tail - w, 0.0)                          # 이제 tail = P(N > k)
        point = [a + w * x for a, x in zip(point, v)]
        area = [a + tail / clock * x for a, x in zip(area, v)]
        v = [sum(v[i] * p[i][j] for i in size) for j in size]
        k += 1
        w *= clock * t / k
    return point, area, k


def runge_kutta(n, t, steps):
    """dπ/dt = πQ 를 4차 룽게-쿠타로 푼다 (균등화의 독립 검산). 마지막 성분에는 정전 시간을 쌓는다."""
    _, q = rates(n)
    size, h = range(n + 1), t / steps
    f = lambda v: [sum(v[i] * q[i][j] for i in size) for j in size] + [v[n]]
    v = [1.0] + [0.0] * (n + 1)
    for _ in range(steps):
        a = f(v)
        b = f([x + h / 2 * y for x, y in zip(v, a)])
        c = f([x + h / 2 * y for x, y in zip(v, b)])
        d = f([x + h * y for x, y in zip(v, c)])
        v = [x + h / 6 * (y + 2 * z + 2 * u + w) for x, y, z, u, w in zip(v, a, b, c, d)]
    return v[:-1], v[-1]


def single(t):
    """발전기 한 대의 닫힌 식: (시각 t 의 정전 확률, [0, t] 의 평균 정전 시간)."""
    lam, s = 1 / MTTF, 1 / MTTF + 1 / MTTR
    return lam / s * (1 - math.exp(-s * t)), lam / s * (t - (1 - math.exp(-s * t)) / s)


def festival(n, rng):
    """축제 하루를 흉내 내어 정전 시간의 합을 돌려준다."""
    t, up, dark = 0.0, n, 0.0
    while True:
        a, b = up / MTTF, (1 / MTTR if up < n else 0.0)
        dt = rng.expovariate(a + b)
        if up == 0:
            dark += min(dt, HOURS - t)
        t += dt
        if t >= HOURS:
            return dark
        up += -1 if rng.random() * (a + b) < a else 1


print("시각(h)   한 대: 정전 확률   두 대: 2대     1대     0대(정전)")
for t in (0, 1, 2, 4, 6, SHOW, HOURS):
    one, two = uniform(1, t)[0], uniform(2, t)[0]
    print(f"  {t:4.0f}       {one[1]:.6f}          {two[0]:.6f}  {two[1]:.6f}  {two[2]:.6f}")

dark, terms = {}, {}
print(f"\n{HOURS:.0f}시간 축제   평균 정전(h)   구간 가용도   본공연 때 정전 확률   평균 비용(만 원)")
for n in (1, 2):
    _, area, terms[n] = uniform(n, HOURS)
    dark[n] = area[n]
    price = LOSS * dark[n] + RENT * (n - 1)
    print(f"  발전기 {n}대     {dark[n]:.6f}      {1 - dark[n] / HOURS:.6f}       {uniform(n, SHOW)[0][n]:.6f}            {price:7.2f}")
print(f"둘째 발전기가 본전이 되는 손해: 시간당 {RENT / (dark[1] - dark[2]):.1f}만 원")

print(f"\n급수를 K항에서 끊은 두 대의 정전 확률 (t = {HOURS:.0f})")
exact = uniform(2, HOURS)[0][2]
for eps in (0.5, 0.1, 1e-2, 1e-4, 1e-8):
    v, _, k = uniform(2, HOURS, eps=eps)
    print(f"  항 {k:2d}개  부분합 {v[2]:.9f}  실제 오차 {exact - v[2]:.2e}  한계 {1 - sum(v):.2e}")

rng = random.Random(SEED)
runs = [festival(2, rng) for _ in range(8000)]
sim, calm = sum(runs) / len(runs), sum(x == 0 for x in runs) / len(runs)
print(f"\n축제 8000번(두 대): 평균 정전 {sim:.4f}h, 정전이 한 번도 없던 축제 {calm:.4f}")

rk, rk_area = runge_kutta(2, HOURS, 200)
assert all(abs(a - b) < 1e-7 for a, b in zip(rk, uniform(2, HOURS)[0])) and abs(rk_area - dark[2]) < 1e-7
assert all(abs(uniform(1, t)[0][1] - single(t)[0]) < 1e-10 for t in (1, SHOW, HOURS)) and abs(dark[1] - single(HOURS)[1]) < 1e-9
assert abs(sum(uniform(2, HOURS)[1]) - HOURS) < 1e-9          # 머문 시간의 합은 축제 길이
assert abs(sim - dark[2]) < 0.04
print(f"PASS 균등화 {terms[2]}항이 닫힌 식·룽게-쿠타·토큰 게임과 일치")
