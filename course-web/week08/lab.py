"""8회차 실습 · 서버실의 전기요금과 위약금 — 상태 확률은 한 번만 구하고 보상만 바꿔 여러 질문에 답한다."""
import random

SERVERS = 4             # 대형 서버 수
MTTF = 480.0            # 한 대가 고장 나기까지 평균 시간
MTTR = 48.0             # 부품을 받아 고치는 평균 시간 (기사 한 명)
DEMAND = 900            # 들어오는 요청 (건/초)
CAPACITY = 300          # 서버 한 대가 처리하는 요청 (건/초)
PRICE = 150             # 전기 1 kWh 의 값 (원)
VISIT = 50_000          # 수리 한 건의 출장비 (원)
HOURLY = 20_000         # 계약 가: 처리량이 모자란 동안 시간당 위약금 (원)
PER_EVENT = 1_000_000   # 계약 나: 모자라게 될 때마다 한 번 내는 위약금 (원)
MONTH = 720             # 한 달 = 30일
SEED = 8

def steady(states, moves):
    """πQ = 0, Σπ = 1 을 가우스 소거로 푼다. moves(m) 은 (전이 이름, 율, 다음 상태)를 낸다."""
    n = len(states)
    a = [[0.0] * (n + 1) for _ in range(n)]
    for i, m in enumerate(states):
        for _, rate, nxt in moves(m):
            a[states.index(nxt)][i] += rate
            a[i][i] -= rate
    a[-1] = [1.0] * (n + 1)
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(a[r][c]))
        a[c], a[p] = a[p], a[c]
        for r in range(n):
            if r != c:
                f = a[r][c] / a[c][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return [a[i][n] / a[i][i] for i in range(n)]

def model(mttr=MTTR, servers=SERVERS):
    """상태는 도는 서버 수. Fail 은 무한 서버, Repair 는 기사가 한 명이라 늘 1/mttr."""
    def moves(up):
        if up:
            yield "Fail", up / MTTF, up - 1
        if up < servers:
            yield "Repair", 1 / mttr, up + 1
    states = list(range(servers, -1, -1))
    return states, moves, steady(states, moves)

# --- 비율 보상: 그 상태에 머무는 동안 시간당 쌓이는 값
def work(up):
    return min(DEMAND, CAPACITY * up)                      # 처리량 (건/초)
def power(up):
    return 1.4 * (2 * up + 3 * work(up) / CAPACITY)        # 켜 두면 2 kW, 꽉 차면 5 kW, 냉방이 40% 더
def short(up):
    return 1 if work(up) < DEMAND else 0                   # 처리량이 모자라면 1

# --- 충격 보상: 전이가 일어나는 순간 한 번 쌓이는 값
def visit(name, up, nxt):
    return VISIT if name == "Repair" else 0
def drop(name, up, nxt):
    return 1 if not short(up) and short(nxt) else 0        # 넉넉하다가 모자라게 되는 고장

def rate_reward(mdl, r):
    return sum(p * r(m) for m, p in zip(mdl[0], mdl[2]))
def impulse_reward(mdl, c):
    states, moves, pi = mdl
    return sum(p * q * c(name, m, nxt) for m, p in zip(states, pi) for name, q, nxt in moves(m))

def penalties(mttr):
    """한 달 위약금 (계약 가, 계약 나) 과 모자란 구간 한 번의 평균 길이."""
    mdl = model(mttr)
    s, d = rate_reward(mdl, short), impulse_reward(mdl, drop)
    return s * HOURLY * MONTH, d * PER_EVENT * MONTH, s / d

def simulate(months, rng):
    """토큰 게임을 한 달씩 끊어 (모자란 시간, 모자라게 된 횟수) 를 적는다."""
    _, moves, _ = base
    up, out = SERVERS, []
    for _ in range(months):
        t, hours, events = 0.0, 0.0, 0
        while True:
            opts = list(moves(up))
            total = sum(q for _, q, _ in opts)
            dt = rng.expovariate(total)
            hours += short(up) * min(dt, MONTH - t)
            t += dt
            if t >= MONTH:                                 # 지수분포는 무기억이라 다음 달에 새로 뽑아도 된다
                break
            name, _, nxt = rng.choices(opts, [q for _, q, _ in opts])[0]
            events += drop(name, up, nxt)
            up = nxt
        out.append((hours, events))
    return out

base = model()
print("도는 서버   확률       처리량(건/초)  전력(kW)  모자람")
for m, p in zip(base[0], base[2]):
    print(f"   {m}      {p:.6f}      {work(m):4d}        {power(m):5.1f}      {short(m)}")

mean_up, mean_work, mean_power = (rate_reward(base, f) for f in (float, work, power))
p_short, f_drop, f_visit = rate_reward(base, short), impulse_reward(base, drop), impulse_reward(base, visit) / VISIT
print(f"\n평균 도는 서버 {mean_up:.4f}대, 처리량 {mean_work:.2f}건/초, 전력 {mean_power:.4f} kW")
print(f"모자란 시간의 비율 {p_short:.6f}, 모자라게 되는 횟수 한 달 {f_drop * MONTH:.4f}번, 수리 한 달 {f_visit * MONTH:.4f}건")
print(f"평균 대수를 먼저 넣은 전력 {power(mean_up):.4f} kW, 처리량 {work(mean_up):.1f}건/초 (틀린 순서)")

bill = {"전기요금": mean_power * PRICE * MONTH, "출장비": f_visit * VISIT * MONTH,
        "위약금 가": p_short * HOURLY * MONTH, "위약금 나": f_drop * PER_EVENT * MONTH}
print("\n한 달 비용(원)   " + "   ".join(f"{k} {v:,.0f}" for k, v in bill.items()))

print("\n수리 평균(h)   계약 가(원/월)   계약 나(원/월)   한 번의 길이(h)")
for h in (24, 36, 48, 60, 72):
    a, b, d = penalties(h)
    print(f"   {h:3d}        {a:10,.0f}      {b:10,.0f}         {d:6.2f}     {'가' if a < b else '나'}가 싸다")

sim = simulate(3000, random.Random(SEED))
sim_h, sim_n = (sum(x[k] for x in sim) / len(sim) for k in (0, 1))
print(f"\n토큰 게임 3000달: 모자란 시간 {sim_h:.2f} h/월 (식 {p_short * MONTH:.2f}), 횟수 {sim_n:.3f}번/월 (식 {f_drop * MONTH:.3f})")

r = MTTR / MTTF                                            # 닫힌 식 1 : 4r : 12r² : 24r³ : 24r⁴
w = [1, 4 * r, 12 * r**2, 24 * r**3, 24 * r**4]
assert all(abs(p - x / sum(w)) < 1e-12 for p, x in zip(base[2], w))
assert abs(mean_up / MTTF - f_visit) < 1e-12               # 고장 건수 = 수리 완료 건수
assert abs(p_short / f_drop - MTTR * (1 + 2 * r + 2 * r * r)) < 1e-9
assert abs(sim_h / (p_short * MONTH) - 1) < 0.1 and abs(sim_n / (f_drop * MONTH) - 1) < 0.1
print("PASS 닫힌 식·건수 균형·토큰 게임이 모두 일치")
