"""2회차 실습 · 버스가 먼저냐 택시가 먼저냐 — 발화 경쟁을 4만 밤 흉내 내어 식과 견준다."""
import math
import random

# 이름, 올 때까지 평균(분), 집까지 타는 시간(분), 요금(원)
RIDES = [("Bus", 20.0, 40.0, 2000),
         ("Taxi", 30.0, 15.0, 12000)]
NIGHTS = 40_000     # 흉내 낼 밤의 수
WAITED = 10.0       # 이미 이만큼 기다린 사람의 앞날을 따로 본다
SEED = 2


def draw(name, mean, rng):
    """한 전이의 지연을 뽑는다: 평균 mean 인 지수분포."""
    return rng.expovariate(1 / mean)


def race(rng):
    """토큰은 Stop 에 하나. 전이마다 지연을 뽑고 가장 짧은 것이 토큰을 가져간다."""
    clocks = [draw(name, mean, rng) for name, mean, _, _ in RIDES]
    t = min(clocks)
    return clocks.index(t), t, clocks


def win(i):
    """승리 확률 = 자기 율 ÷ 율의 합."""
    return 1 / RIDES[i][1] / TOTAL


def at(i, t):
    """시각 t 에 이미 i 를 타고 떠났을 확률."""
    return win(i) * (1 - math.exp(-TOTAL * t))


def mean(xs):
    return sum(xs) / len(xs)


TOTAL = sum(1 / r[1] for r in RIDES)          # 율의 합
rng = random.Random(SEED)
games = [race(rng) for _ in range(NIGHTS)]
n = range(len(RIDES))

print("처음 다섯 밤")
for k, (i, t, clocks) in enumerate(games[:5], 1):
    print(f"  밤 {k}: " + ", ".join(f"{RIDES[j][0]} {c:5.1f}분" for j, c in enumerate(clocks)) + f"  → {RIDES[i][0]} 를 {t:.1f}분에 탄다")

print("\n이긴 쪽   식       흉내     이긴 밤의 평균 기다림(분)")
freq, waits = [], []
for i in n:
    mine = [t for w, t, _ in games if w == i]
    freq.append(len(mine) / NIGHTS)
    waits.append(mean(mine))
    print(f"  {RIDES[i][0]:<6}  {win(i):.4f}   {freq[i]:.4f}   {waits[i]:.2f}")
wait = mean([t for _, t, _ in games])
print(f"  전체의 평균 기다림: 식 {1 / TOTAL:.2f}분, 흉내 {wait:.2f}분")

print("\n시각(분)  아직 정류장   " + "   ".join(f"{r[0]:<13}" for r in RIDES) + " (식 / 흉내)")
rows = []
for t in (5, 10, 20, 30, 60):
    seen = [sum(w == i and s <= t for w, s, _ in games) / NIGHTS for i in n]
    print(f"  {t:3d}      {math.exp(-TOTAL * t):.4f}     " + "   ".join(f"{at(i, t):.4f}/{seen[i]:.4f}" for i in n))
    rows += [at(i, t) - seen[i] for i in n]

late = [(i, t - WAITED) for i, t, _ in games if t > WAITED]
more, bus_late = mean([t for _, t in late]), sum(i == 0 for i, _ in late) / len(late)
print(f"\n이미 {WAITED:.0f}분을 기다린 {len(late)}밤: 앞으로 더 기다릴 평균 {more:.2f}분, {RIDES[0][0]} 가 이길 몫 {bus_late:.4f}")

print("\n방침                 집까지 평균(분)   평균 요금(원)")
first = (1 / TOTAL + sum(win(i) * RIDES[i][2] for i in n), sum(win(i) * RIDES[i][3] for i in n))
print(f"  먼저 오는 것          {first[0]:6.1f}         {first[1]:7.0f}")
for name, m, ride, fare in RIDES:
    print(f"  {name:<5} 만 기다림       {m + ride:6.1f}         {fare:7.0f}")
seen = mean([t + RIDES[i][2] for i, t, _ in games])
print(f"  (먼저 오는 것을 탄 {NIGHTS}밤의 평균 {seen:.1f}분)")

assert abs(sum(win(i) for i in n) - 1) < 1e-12
assert all(abs(d) < 0.012 for d in rows + [win(i) - freq[i] for i in n])     # 시각별 확률, 승리 확률
assert abs(wait * TOTAL - 1) < 0.025 and all(abs(w * TOTAL - 1) < 0.05 for w in waits)    # 누가 이기든 같은 평균
assert abs(more * TOTAL - 1) < 0.05 and abs(bus_late - win(0)) < 0.02        # 무기억성
assert abs(seen - first[0]) < 0.6
print("PASS 승리 확률·평균 기다림·시각별 확률·무기억성이 모두 식과 일치")
