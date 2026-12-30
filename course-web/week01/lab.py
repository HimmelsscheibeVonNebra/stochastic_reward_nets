"""1회차 실습 · 기숙사의 세탁기 한 대 — 토큰 게임을 하고, 월요일 아침에 돌고 있을 확률을 세 방법으로 구한다."""
import math
import random

WORK = 120.0        # 고장 나기까지 평균 시간 (h)
REPAIR = 24.0       # 수리에 걸리는 평균 시간 (h)
MONDAY = 62.0       # 금요일 18시부터 월요일 8시까지 (h)
RUNS = 4000         # 되풀이할 주말의 수
SEED = 1

PLACES = ("Up", "Down")
# 전이: 이름, 입력 {place: 개수}, 출력 {place: 개수}, 평균 지연
NET = [("Fail", {"Up": 1}, {"Down": 1}, WORK),
       ("Repair", {"Down": 1}, {"Up": 1}, REPAIR)]


def enabled(m):
    """활성 전이: 입력 place 마다 필요한 만큼 토큰이 있는 것."""
    return [t for t in NET if all(m[PLACES.index(p)] >= k for p, k in t[1].items())]


def fire(m, t):
    """발화: 입력에서 토큰을 빼고 출력에 더한 새 marking."""
    return tuple(m[i] - t[1].get(p, 0) + t[2].get(p, 0) for i, p in enumerate(PLACES))


def play(m, hours, rng, log=None):
    """hours 시간까지 토큰 게임을 하고 그 순간의 marking 을 돌려준다."""
    now = 0.0
    while True:
        waits = [(rng.expovariate(1 / t[3]), t) for t in enabled(m)]     # 전이마다 지연을 뽑는다
        delay, t = min(waits, key=lambda w: w[0])                        # 가장 짧은 것이 발화한다
        if now + delay > hours:
            return m
        now += delay
        m = fire(m, t)
        if log is not None:
            log.append((now, t[0], m))


def formula(p0, t, work=WORK, repair=REPAIR):
    """닫힌 식: 장기 값 + (처음 - 장기 값)·e^(-(λ+μ)t)."""
    lam, mu = 1 / work, 1 / repair
    a = mu / (lam + mu)
    return a + (p0 - a) * math.exp(-(lam + mu) * t)


def small_steps(p0, t, dt=0.01):
    """0.01시간씩 나아가며 확률을 옮긴다: 고장으로 나간 몫을 빼고 수리로 들어온 몫을 더한다."""
    p = p0
    for _ in range(round(t / dt)):
        p += (1 - p) * dt / REPAIR - p * dt / WORK
    return p


UP, DOWN = (1, 0), (0, 1)
log = []
play(DOWN, 600, random.Random(SEED), log)
print("고장에서 시작한 토큰 게임 (처음 6번)")
print("  시각(h)   발화      새 marking (Up, Down)")
for now, name, m in log[:6]:
    print(f"  {now:7.1f}   {name:<7}   {m}")

print("\n시각(h)   고장에서 시작   작동에서 시작   차이")
for t in (0, 6, 12, 24, 48, MONDAY, 120, 240):
    d, u = formula(0, t), formula(1, t)
    print(f"{t:6.0f}      {d:.4f}          {u:.4f}       {u - d:.4f}")

rng = random.Random(SEED)
ends = {m0: [play(m0, MONDAY, rng) for _ in range(RUNS)] for m0 in (DOWN, UP)}
freq = {m0: sum(m[0] for m in ends[m0]) / RUNS for m0 in ends}
print(f"\n월요일 8시({MONDAY:.0f}h)에 돌고 있을 확률   닫힌 식   작은 걸음   토큰 게임 {RUNS}번")
for m0, name in ((DOWN, "금요일에 고장"), (UP, "금요일에 작동")):
    f, s = formula(m0[0], MONDAY), small_steps(m0[0], MONDAY)
    print(f"  {name:<22}      {f:.4f}     {s:.4f}      {freq[m0]:.4f}")
    assert abs(f - s) < 1e-3 and abs(f - freq[m0]) < 0.03

A = WORK / (WORK + REPAIR)
print(f"  장기 값 {WORK:.0f}/({WORK:.0f}+{REPAIR:.0f}) = {A:.4f}")
assert all(sum(m) == 1 for _, _, m in log)                               # 토큰은 언제나 한 개
assert abs(formula(0, 5000) - A) < 1e-12 and abs(formula(1, 5000) - A) < 1e-12
gap = formula(1, MONDAY) - formula(0, MONDAY)
assert abs(gap - math.exp(-(1 / WORK + 1 / REPAIR) * MONDAY)) < 1e-12
print("PASS 토큰 수 1개 유지, 닫힌 식·작은 걸음·토큰 게임이 모두 일치")
