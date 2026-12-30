"""5회차 실습 · 사라진 공유 자전거 — 모든 marking 을 열거하고 불변량으로 빠진 화살표를 찾는다."""
import math
import random
from fractions import Fraction

BIKES = 3                                   # 손으로 따라갈 작은 모형의 자전거 수
WAIT, RIDE, LIFE, FIX = 9.0, 1.0, 10.0, 5.0  # 평균 시간(영업 h): 다음 대여, 반납, 고장(탄 시간), 정비
LOG = {"Rent": 96, "Return": 87, "Break": 9, "Fix": 7}      # 진짜 대여소(12대)의 한 주 기록
SEED = 5
PLACES = ("Rack", "Ride", "Shop", "Bench")
NET = [("Rent", {"Rack": 1}, {"Ride": 1}, WAIT), ("Return", {"Ride": 1}, {"Rack": 1}, RIDE),
       ("Break", {"Ride": 1}, {"Shop": 1}, LIFE), ("Fix", {"Shop": 1, "Bench": 1}, {"Rack": 1, "Bench": 1}, FIX)]

def drop(name, side, place, net=NET):
    """전이 name 의 화살표 하나를 지운 모델. side 는 "in" 또는 "out"."""
    cut = lambda d, s: {p: k for p, k in d.items() if (s, p) != (side, place)}
    return [(n, cut(i, "in"), cut(o, "out"), d) if n == name else (n, i, o, d) for n, i, o, d in net]

def moves(m, net):
    """활성인 전이마다 (이름, 율, 다음 marking). 율은 활성도 ÷ 평균 시간이다."""
    for name, ins, outs, delay in net:
        degree = min((m[PLACES.index(p)] // k for p, k in ins.items()), default=1)
        if degree:
            yield name, degree / delay, tuple(v - ins.get(p, 0) + outs.get(p, 0) for p, v in zip(PLACES, m))

def explore(start, net):
    """도달 가능한 marking 목록. 지나온 marking 보다 모든 칸이 크거나 같은 새 marking 이 나오면 무한하므로 None."""
    seen, parent = [start], {start: None}
    for m in seen:
        for _, _, nxt in moves(m, net):
            if nxt in parent:
                continue
            a = m
            while a is not None:
                if all(x >= y for x, y in zip(nxt, a)):
                    return None
                a = parent[a]
            parent[nxt] = m
            seen.append(nxt)
    return seen

def incidence(net):
    """발생 행렬 C = 출력 − 입력. 행은 place, 열은 전이."""
    return [[o.get(p, 0) - i.get(p, 0) for _, i, o, _ in net] for p in PLACES]

def invariants(net):
    """xC = 0 인 가중치 x 의 기저를 분수 소거로 구한다."""
    rows = [[Fraction(v) for v in col] for col in zip(*incidence(net))]
    pivots = []
    for c in range(len(PLACES)):
        r = next((r for r in range(len(pivots), len(rows)) if rows[r][c]), None)
        if r is None:
            continue
        k = len(pivots)
        rows[r], rows[k] = rows[k], [v / rows[r][c] for v in rows[r]]
        rows = [q if i == k else [a - q[c] * b for a, b in zip(q, rows[k])] for i, q in enumerate(rows)]
        pivots.append(c)
    free = [c for c in range(len(PLACES)) if c not in pivots]
    return [tuple(int(j == f) if j not in pivots else int(-rows[pivots.index(j)][f]) for j in range(len(PLACES)))
            for f in free]

def after(start, counts, net):
    """상태방정식 M = M0 + Cσ."""
    return tuple(v + sum(c * counts[t[0]] for c, t in zip(row, net)) for v, row in zip(start, incidence(net)))

def transient(start, net, hours):
    """균등화로 hours 뒤의 {marking: 확률} 을 구한다."""
    out = {m: list(moves(m, net)) for m in explore(start, net)}
    top = max(sum(r for _, r, _ in out[m]) for m in out)
    parts = math.ceil(top * hours / 50) or 1
    p, a = {m: float(m == start) for m in out}, top * hours / parts
    for _ in range(parts):
        term, w, total = p, math.exp(-a), {m: math.exp(-a) * v for m, v in p.items()}
        for k in range(1, int(a + 9 * math.sqrt(a) + 15)):
            nxt = dict.fromkeys(out, 0.0)
            for m, v in term.items():
                for _, r, n in out[m]:
                    nxt[n] += v * r / top
                    nxt[m] -= v * r / top
                nxt[m] += v
            term, w = nxt, w * a / k
            total = {m: v + w * term[m] for m, v in total.items()}
        p = total
    return p

def total(p):
    return sum(v * sum(m[:3]) for m, v in p.items())
START, BROKEN = (BIKES, 0, 0, 1), drop("Fix", "out", "Rack")
good, bad = explore(START, NET), explore(START, BROKEN)
dead = [m for m in bad if not list(moves(m, BROKEN))]
print(f"정상 모델: marking {len(good)}개, 불변량 {invariants(NET)}")
print(f"장부 모델: marking {len(bad)}개, 불변량 {invariants(BROKEN)}, 멈추는 marking {dead}")

print("\n지운 화살표          marking   멈춤   xC (x = 자전거)   남은 불변량")
table = []
for name, ins, outs, _ in NET:
    for side, places in (("in", ins), ("out", outs)):
        for p in places:
            net = drop(name, side, p)
            ms = explore(START, net)
            stop = ms and sum(not list(moves(m, net)) for m in ms)
            leak = [sum(col[:3]) for col in zip(*incidence(net))]
            table.append((name, side, p, ms and len(ms), stop, leak, invariants(net)))
            print(f"  {p + '→' + name if side == 'in' else name + '→' + p:<14}  {len(ms) if ms else '무한':>5}  "
                  f"{stop if ms else '-':>4}   {str(leak):<16}  {table[-1][6]}")

book, real = after((12, 0, 0, 1), LOG, BROKEN), after((12, 0, 0, 1), LOG, NET)
print(f"\n한 주 뒤 장부 {book[:3]} 합 {sum(book[:3])}대, 실제 {real[:3]} 합 {sum(real[:3])}대, 정비 완료 {LOG['Fix']}건")
week = [total(transient(START, BROKEN, h)) for h in (84, 168)]
print(f"작은 모형의 장부에 남는 평균 대수: 1주(84h) 뒤 {week[0]:.4f}, 2주 뒤 {week[1]:.4f}")
rng, m, fixes = random.Random(SEED), START, 0
while options := list(moves(m, BROKEN)):                     # 멈출 때까지 토큰 게임
    name, _, m = rng.choices(options, [o[1] for o in options])[0]
    fixes += name == "Fix"
    assert sum(m[:3]) == BIKES - fixes                      # 장부에서 줄어든 대수 = 정비 완료 횟수
assert len(good) == math.comb(BIKES + 2, 2) and len(bad) == math.comb(BIKES + 3, 3) and m == dead[0]
assert invariants(NET) == [(1, 1, 1, 0), (0, 0, 0, 1)] and invariants(BROKEN) == [(0, 0, 0, 1)]
assert sum(real[:3]) == 12 and sum(real[:3]) - sum(book[:3]) == LOG["Fix"]
assert abs(sum(transient(START, NET, 84).values()) - 1) < 1e-9 and abs(total(transient(START, NET, 84)) - BIKES) < 1e-9
print("PASS 열거한 개수·불변량·상태방정식·토큰 게임이 모두 일치")
