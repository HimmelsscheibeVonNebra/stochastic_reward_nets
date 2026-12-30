"""6회차 실습 · 카페의 주문서 — 즉시 분기를 없애고 생성행렬 Q 를 자동으로 만든다."""
import math
import random

CLIPS = 2                            # 주문서 집게 수 (동시에 받아 둘 수 있는 주문)
PAY, BREW, PLATE = 3.0, 2.0, 4.0     # 평균 시간(분): 다음 결제, 음료 한 잔, 디저트 한 접시
W_DRINK, W_DESSERT = 3, 1            # 결제한 주문이 음료·디저트일 가중치
SEED = 6
PLACES = ("Clip", "Slip", "Drink", "Dessert", "Check")
# 전이: 이름, 입력, 출력, 종류("T" 시간 전이는 평균 지연, "I" 즉시 전이는 가중치), 값. 시간 전이는 모두 단일 서버다.
TIMED = [("Pay", {"Clip": 1}, {"Slip": 1}, "T", PAY), ("Brew", {"Drink": 1}, {"Clip": 1}, "T", BREW),
         ("Plate", {"Dessert": 1}, {"Clip": 1}, "T", PLATE)]
NET = TIMED + [("ToDrink", {"Slip": 1}, {"Drink": 1}, "I", W_DRINK),
               ("ToDessert", {"Slip": 1}, {"Dessert": 1}, "I", W_DESSERT)]
# 애매한 주문서를 되묻는 카페: Slip 에서 Check 로 갔다가 되돌아오거나 디저트로 간다
LOOP = TIMED + [("ToDrink", {"Slip": 1}, {"Drink": 1}, "I", 3), ("ToDessert", {"Slip": 1}, {"Dessert": 1}, "I", 1),
                ("Ask", {"Slip": 1}, {"Check": 1}, "I", 2), ("Again", {"Check": 1}, {"Slip": 1}, "I", 1),
                ("Change", {"Check": 1}, {"Dessert": 1}, "I", 1)]
START, PAID = (CLIPS, 0, 0, 0, 0), (CLIPS - 1, 1, 0, 0, 0)       # 빈 카페, 방금 결제한 순간

def moves(m, net):
    """(vanishing 인가, [(이름, 율 또는 확률, 다음 marking)]). 즉시 전이가 하나라도 활성이면 시간 전이는 빠진다."""
    on = [t for t in net if all(m[PLACES.index(p)] >= k for p, k in t[1].items())]
    now = [t for t in on if t[3] == "I"]
    total = sum(t[4] for t in now)
    return bool(now), [(n, v / total if now else 1 / v,
                        tuple(x - i.get(p, 0) + o.get(p, 0) for p, x in zip(PLACES, m))) for n, i, o, _, v in now or on]

def explore(net, start=START):
    """도달 가능한 marking 을 (tangible 목록, vanishing 목록) 으로 나눈다."""
    seen = [start]
    for m in seen:
        seen += [n for _, _, n in moves(m, net)[1] if n not in seen]
    return [m for m in seen if not moves(m, net)[0]], [m for m in seen if moves(m, net)[0]]

def solve(a, b):
    """aX = b 를 가우스 소거로 푼다 (b 는 여러 열)."""
    n, a = len(a), [list(r) + list(s) for r, s in zip(a, b)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(a[r][c]))
        a[c], a[p] = a[p], a[c]
        a[c] = [v / a[c][c] for v in a[c]]
        for r in range(n):
            if r != c and a[r][c]:
                a[r] = [x - a[r][c] * y for x, y in zip(a[r], a[c])]
    return [r[n:] for r in a]

def generator(net):
    """Q = Q_TT + Q_TV (I − P_VV)⁻¹ P_VT. 돌려주는 값: tangible 목록, Q, vanishing 에서 tangible 로 가는 확률."""
    tan, van = explore(net)
    row = lambda m, where: [sum(v for _, v, n in moves(m, net)[1] if n == w) for w in where]
    end = solve([[(m == w) - v for w, v in zip(van, row(m, van))] for m in van], [row(m, tan) for m in van])
    q = []
    for i, m in enumerate(tan):
        r = [x + sum(v * e[j] for v, e in zip(row(m, van), end)) for j, x in enumerate(row(m, tan))]
        r[i] -= sum(r)
        q.append(r)
    return tan, q, dict(zip(van, end))

def steady(q):
    """πQ = 0 의 마지막 식을 Σπ = 1 로 바꾸어 푼다."""
    n = len(q)
    a = [[q[i][j] for i in range(n)] for j in range(n - 1)] + [[1.0] * n]
    return [r[0] for r in solve(a, [[0.0]] * (n - 1) + [[1.0]])]

def transient(q, t):
    """첫 상태에서 시작해 t 분 뒤의 확률 (균등화)."""
    n, top = len(q), max(-q[i][i] for i in range(len(q)))
    term = [1.0] + [0.0] * (n - 1)
    w = math.exp(-top * t)
    out = [w * v for v in term]
    for k in range(1, int(top * t + 9 * math.sqrt(top * t) + 15)):
        term = [term[j] + sum(term[i] * q[i][j] for i in range(n)) / top for j in range(n)]
        w *= top * t / k
        out = [a + w * b for a, b in zip(out, term)]
    return out

def full(net):
    """집게가 하나도 남지 않아 결제하려는 손님이 돌아가는 비율."""
    tan, q, _ = generator(net)
    return sum(p for m, p in zip(tan, steady(q)) if m[0] == 0)

def change(net, **new):
    """전이의 값(평균 지연이나 가중치)을 바꾼 모델."""
    return [(n, i, o, k, new.get(n, v)) for n, i, o, k, v in net]

tan, q, end = generator(NET)
pi = steady(q)
print(f"tangible {len(tan)}개, vanishing {len(end)}개\n상태 (집게,음료,디저트)   Q 의 행 × 12" + " " * 27 + "장기 확률")
for m, r, p in zip(tan, q, pi):
    print(f"  ({m[0]},{m[2]},{m[3]})     " + " ".join(f"{12 * v:6.2f}" for v in r) + f"      {p:.6f}")
print(f"\n돌아가는 손님의 비율 {full(NET):.4f},  5분 뒤 그럴 확률 {sum(p for m, p in zip(tan, transient(q, 5)) if m[0] == 0):.4f}")
share = W_DRINK / (W_DRINK + W_DESSERT)             # 음료로 가는 몫
direct = [("PayDrink", {"Clip": 1}, {"Drink": 1}, "T", PAY / share),
          ("PayDessert", {"Clip": 1}, {"Dessert": 1}, "T", PAY / (1 - share))] + TIMED[1:]
for d in (1.0, 0.1, 0.01):           # 즉시 전이를 평균 d 분짜리 시간 전이로 흉내 낸 모델
    slow = TIMED + [("ToDrink", {"Slip": 1}, {"Drink": 1}, "T", d / share),
                    ("ToDessert", {"Slip": 1}, {"Dessert": 1}, "T", d / (1 - share))]
    print(f"분류에 평균 {d}분이 걸린다고 하면 상태 {len(explore(slow)[0])}개, 돌아가는 비율 {full(slow):.4f}")
drink, dessert = generator(LOOP)[2][PAID][1:3]
print(f"\n되묻는 카페에서 주문서의 끝: 음료 {drink:.4f}, 디저트 {dessert:.4f}")
print("\n돌아가는 비율      그대로   음료 2→1분   디저트 4→2분")
for name, net in (("되묻지 않음", NET), ("되물음", LOOP)):
    print(f"  {name:<8}  {full(net):8.4f}  {full(change(net, Brew=1.0)):8.4f}  {full(change(net, Plate=2.0)):10.4f}")

rng, hit = random.Random(SEED), 0    # 되묻는 주문서 2만 장을 하나씩 굴려 본다
table = {m: moves(m, LOOP)[1] for m in explore(LOOP)[1]}      # vanishing marking 에서 갈 수 있는 곳
for _ in range(20_000):
    m = PAID
    while m in table:
        m = rng.choices([s[2] for s in table[m]], [s[1] for s in table[m]])[0]
    hit += m[2]
weights = [(share * BREW / PAY) ** m[2] * ((1 - share) * PLATE / PAY) ** m[3] for m in tan]      # 닫힌 식
assert all(abs(p - w / sum(weights)) < 1e-12 for p, w in zip(pi, weights)) and all(abs(sum(r)) < 1e-12 for r in q)
assert explore(direct)[0] == tan and all(abs(a - b) < 1e-12 for r, s in zip(q, generator(direct)[1]) for a, b in zip(r, s))
assert abs(hit / 20_000 - drink) < 0.015
print("PASS Q 의 행 합 0, 닫힌 식, 경쟁 모델의 Q, 주문서 굴리기가 모두 일치")
