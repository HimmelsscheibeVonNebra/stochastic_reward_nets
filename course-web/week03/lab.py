"""3회차 실습 · 택배 분류장의 갈림길 — 즉시 전이의 가중치·우선순위·억제 arc 로 갈림 비율과 넘친 상자를 구한다."""
import random

WEIGHTS = {"North": 5, "South": 3, "East": 2}    # 가는 곳마다의 가중치
SCAN = 4.0          # 상자가 갈림길에 오는 평균 간격 (초)
EMPTY = 10.0        # 작업자가 남부 함에서 한 상자를 치우는 평균 시간 (초)
SLOTS = 3           # 남부 함의 칸 수
TARGET = 0.05       # 남부 상자 가운데 수작업대로 넘쳐도 되는 비율
NORMALS = 3         # 긴급 상자 하나와 함께 줄 선 보통 상자의 수
BOXES = 40_000
SEED = 3


def fork_net(slots, two_steps=True):
    """즉시 전이: 이름, 입력, 출력, 억제 {place: 개수 이상이면 막힘}, 우선순위, 가중치."""
    south = [("GoS", {"Fork": 1}, {"WantS": 1}, {}, 1, WEIGHTS["South"]),
             ("Drop", {"WantS": 1}, {"Bin": 1}, {"Bin": slots}, 2, 1),
             ("Hand", {"WantS": 1}, {"Manual": 1}, {}, 1, 1)]
    if not two_steps:                            # 잘못된 모델: 함이 차면 GoS 자체를 막는다
        south = [("GoS", {"Fork": 1}, {"Bin": 1}, {"Bin": slots}, 1, WEIGHTS["South"])]
    return south + [("GoN", {"Fork": 1}, {"North": 1}, {}, 1, WEIGHTS["North"]),
                    ("GoE", {"Fork": 1}, {"East": 1}, {}, 1, WEIGHTS["East"])]


def settle(m, net):
    """즉시 전이가 없어질 때까지 발화시켜 {시간이 흐르는 marking: 확률} 을 돌려준다. m 은 (place, 개수) 의 집합."""
    now = dict(m)
    ready = [t for t in net if all(now.get(p, 0) >= k for p, k in t[1].items())
             and all(now.get(p, 0) < k for p, k in t[3].items())]
    if not ready:
        return {m: 1.0}
    top = max(t[4] for t in ready)                                # 1단계: 우선순위가 가장 높은 것만 남긴다
    ready = [t for t in ready if t[4] == top]
    total, out = sum(t[5] for t in ready), {}
    for _, ins, outs, _, _, weight in ready:                      # 2단계: 가중치에 비례해 고른다
        nxt = dict(now)
        for p, k in ins.items():
            nxt[p] -= k
        for p, k in outs.items():
            nxt[p] = nxt.get(p, 0) + k
        for end, prob in settle(marking(**nxt), net).items():
            out[end] = out.get(end, 0) + prob * weight / total
    return out


def marking(**tokens):
    return frozenset((p, k) for p, k in tokens.items() if k)


def split(in_bin, net):
    """함에 in_bin 개가 있을 때 갈림길에 온 상자 하나의 행선지 {place: 확률}."""
    res = {}
    for end, prob in settle(marking(Fork=1, Bin=in_bin), net).items():
        e = dict(end)
        place = "Bin" if e.get("Bin", 0) > in_bin else next(p for p in e if p != "Bin")
        res[place] = res.get(place, 0) + prob
    return res


def before_urgent(normals, prio, weight):
    """긴급 상자보다 먼저 뽑히는 보통 상자의 평균 개수. weight 는 보통 상자 1 에 견준 긴급의 가중치."""
    if not normals:
        return 0.0
    net = [("TakeU", {"Urgent": 1, "Gate": 1}, {"ScanU": 1}, {}, prio, weight),
           ("TakeN", {"Normal": 1, "Gate": 1}, {"ScanN": 1}, {}, 1, 1)]
    p = sum(q for m, q in settle(marking(Urgent=1, Normal=normals, Gate=1), net).items() if dict(m).get("ScanN"))
    return p * (1 + before_urgent(normals - 1, prio, weight))


def full_share(slots, two_steps=True):
    """남부 함이 가득 찬 시간의 비율: 이웃한 두 상태를 오가는 흐름이 같다는 조건으로 푼다."""
    net, w = fork_net(slots, two_steps), [1.0]
    for k in range(slots):
        w.append(w[-1] * split(k, net).get("Bin", 0) / SCAN * EMPTY)
    return w[-1] / sum(w)


def simulate(slots, boxes, rng):
    """상자를 하나씩 흘려보내 남부 상자가 수작업대로 간 비율을 센다 (즉시 전이 코드를 쓰지 않는 독립 확인)."""
    n, south, hand = 0, 0, 0
    for _ in range(boxes):
        gap = rng.expovariate(1 / SCAN)
        while n and (d := rng.expovariate(1 / EMPTY)) < gap:       # 다음 상자가 오기 전에 치운다
            gap, n = gap - d, n - 1
        if rng.choices(list(WEIGHTS), list(WEIGHTS.values()))[0] == "South":
            south += 1
            hand, n = (hand + 1, n) if n >= slots else (hand, n + 1)
    return hand / south


show = lambda d: ", ".join(f"{p} {q:.4f}" for p, q in sorted(d.items()))
right, wrong = fork_net(SLOTS), fork_net(SLOTS, two_steps=False)
print("상자 하나의 행선지")
print(f"  함에 자리 있음          {show(split(0, right))}")
print(f"  함이 가득 참            {show(split(SLOTS, right))}")
print(f"  가득 참, 잘못된 모델    {show(split(SLOTS, wrong))}")

print(f"\n긴급 1개, 보통 {NORMALS}개가 함께 기다릴 때   앞서 가는 보통 상자   긴급이 기다리는 평균(초)")
for name, prio, weight in (("우선순위 2", 2, 1), ("같은 우선순위, 가중치 1:1", 1, 1), ("같은 우선순위, 가중치 9:1", 1, 9)):
    b = before_urgent(NORMALS, prio, weight)
    print(f"  {name:<24}    {b:.4f}                 {b * SCAN:.2f}")
    p = 0 if prio > 1 else 1 / (1 + weight)
    assert abs(b - sum(p**k for k in range(1, NORMALS + 1))) < 1e-12

rho = WEIGHTS["South"] / sum(WEIGHTS.values()) * EMPTY / SCAN      # 남부 상자가 오는 율 ÷ 치우는 율
print(f"\n남부 함의 칸 수와 넘치는 비율 (오는 율 ÷ 치우는 율 = {rho:.4f})")
table = {k: full_share(k) for k in range(1, 13)}
for k, b in table.items():
    print(f"  {k:2d}칸   {b:.4f}   시간당 {b * WEIGHTS['South'] / sum(WEIGHTS.values()) * 3600 / SCAN:6.1f}개  {'기준 만족' if b <= TARGET else ''}")
    assert abs(b - rho**k / sum(rho**j for j in range(k + 1))) < 1e-12
best = next((k for k, b in table.items() if b <= TARGET), None)
sim = simulate(SLOTS, BOXES, random.Random(SEED))
print(f"기준 {TARGET:.0%} 를 지키는 가장 작은 함: {best}칸,  {SLOTS}칸을 상자 {BOXES}개로 흉내 낸 값 {sim:.4f}")

assert abs(sum(split(SLOTS, right).values()) - 1) < 1e-12 and split(SLOTS, right)["North"] == split(0, right)["North"]
assert "Manual" not in split(SLOTS, wrong)                         # 잘못된 모델에서는 넘친 상자가 보이지 않는다
assert abs(sim - table[SLOTS]) < 0.03
print("PASS 갈림 비율·뽑히는 순서·넘치는 비율이 닫힌 식과 흉내에 모두 일치")
