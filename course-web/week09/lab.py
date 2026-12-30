"""9회차 실습 · 양식장의 산소 펌프 — 같은 보상으로 설계를 견주고 비용이 뒤집히는 점을 찾는다."""
import random

NEED = 2                # 동시에 돌아야 하는 펌프 수
MTTF = 1000.0           # 도는 펌프 한 대가 고장 나기까지 평균 시간
SLOW, FAST = 30.0, 10.0  # 수리 평균 시간: 지금 계약, 빠른 계약
LOW = 1                 # 한 대만 돌 때 시간당 손해 (만 원)
DEAD = 350              # 한 대도 안 돌 때 시간당 손해 (만 원)
MONTH = 720             # 한 달 = 30일
SEED = 9

# 설계: 이름 → (예비 펌프 수, 수리 평균, 한 달 고정비(만 원))
DESIGNS = {"지금 그대로": (0, SLOW, 0), "예비 펌프": (1, SLOW, 60), "빠른 수리": (0, FAST, 30), "둘 다": (1, FAST, 90)}


def settle(m):
    """즉시 전이 Start: 예비 펌프와 빈 자리가 있으면 곧바로 켠다."""
    run, spare, broken, slot = m
    k = min(spare, slot)
    return run + k, spare - k, broken, slot - k


def moves(m, repair, mttf=MTTF):
    """marking (Run, Spare, Broken, Slot) 에서 가능한 (이름, 율, 다음 marking)."""
    run, spare, broken, slot = m
    if run:
        yield "Fail", run / mttf, settle((run - 1, spare, broken + 1, slot + 1))
    if broken:                                              # 수리 기사는 한 명
        yield "Repair", 1 / repair, settle((run, spare + 1, broken - 1, slot))


def solve(spares, repair, mttf=MTTF):
    """상태를 찾고 πQ = 0, Σπ = 1 을 가우스 소거로 푼다."""
    states = [(NEED, spares, 0, 0)]
    for m in states:
        states += [n for _, _, n in moves(m, repair, mttf) if n not in states]
    n = len(states)
    a = [[0.0] * (n + 1) for _ in range(n)]
    for i, m in enumerate(states):
        for _, rate, nxt in moves(m, repair, mttf):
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
    return states, [a[i][n] / a[i][i] for i in range(n)]


def metrics(spares, repair, mttf=MTTF):
    """(한 대만 도는 비율, 한 대도 안 도는 비율, 전면 정지가 시작되는 빈도 /h)"""
    states, pi = solve(spares, repair, mttf)
    one = sum(p for m, p in zip(states, pi) if m[0] == 1)
    none = sum(p for m, p in zip(states, pi) if m[0] == 0)
    return one, none, one / mttf


def cost(name, dead=DEAD, mttf=MTTF):
    """한 달 평균 비용(만 원): 고정비 + 비율 보상 두 개."""
    spares, repair, fee = DESIGNS[name]
    one, none, _ = metrics(spares, repair, mttf)
    return fee + MONTH * (LOW * one + dead * none)


def cross(a, b):
    """두 설계의 비용이 같아지는 DEAD. 비용이 DEAD 의 일차식이라 나눗셈 한 번이면 된다."""
    na, nb = (metrics(*DESIGNS[x][:2])[1] * MONTH for x in (a, b))
    return (cost(a, 0) - cost(b, 0)) / (nb - na)


def simulate(spares, repair, hours, rng):
    m, t, one = (NEED, spares, 0, 0), 0.0, 0.0
    while t < hours:
        opts = list(moves(m, repair))
        dt = rng.expovariate(sum(q for _, q, _ in opts))
        one += dt * (m[0] == 1)
        t += dt
        m = rng.choices([o[2] for o in opts], [o[1] for o in opts])[0]
    return one / t


print("예비 펌프 설계의 상태 (Run, Spare, Broken, Slot)")
for m, p in zip(*solve(1, SLOW)):
    print(f"  {m}   {p:.7f}   " + ", ".join(f"{n} {q:.4f} → {x}" for n, q, x in moves(m, SLOW)))

print("\n설계          한 대만(h/년)  0대(h/년)  0대(번/년)  한 번(h)   비용(만 원/월)")
for name, (s, rep, fee) in DESIGNS.items():
    one, none, freq = metrics(s, rep)
    print(f"{name:7s}      {one * 8760:8.2f}    {none * 8760:7.4f}    {freq * 8760:6.4f}     {none / freq:5.1f}     {cost(name):8.2f}")

print("\n전면 정지 손해(만 원/h)에 따른 한 달 비용")
print("   손해   " + "  ".join(f"{n:>6s}" for n in DESIGNS))
for d in (100, 200, 300, 350, 400, 500):
    row = {n: cost(n, d) for n in DESIGNS}
    print(f"   {d:4d}  " + "  ".join(f"{v:8.2f}" for v in row.values()) + f"   → {min(row, key=row.get)}")
x1, x2 = cross("예비 펌프", "빠른 수리"), cross("둘 다", "예비 펌프")
print(f"갈림점: 빠른 수리 ↔ 예비 펌프 {x1:.1f}, 예비 펌프 ↔ 둘 다 {x2:.1f} 만 원/h")

r, f = SLOW / MTTF, FAST / MTTF                             # 닫힌 식
za, zb = 1 + 2 * r + 4 * r**2 + 4 * r**3, 1 + 2 * f + 2 * f**2
assert abs(metrics(1, SLOW)[1] - 4 * r**3 / za) < 1e-12 and abs(metrics(1, SLOW)[0] - 4 * r**2 / za) < 1e-12
assert abs(metrics(0, FAST)[1] - 2 * f**2 / zb) < 1e-12 and abs(metrics(0, FAST)[0] - 2 * f / zb) < 1e-12
assert abs(cost("예비 펌프", x1) - cost("빠른 수리", x1)) < 1e-6 and abs(cost("둘 다", x2) - cost("예비 펌프", x2)) < 1e-6
sim, one = simulate(0, SLOW, 5_000_000, random.Random(SEED)), metrics(0, SLOW)[0]
print(f"토큰 게임 500만 시간(지금 그대로): 한 대만 도는 비율 {sim:.5f}, 식 {one:.5f}")
assert abs(sim / one - 1) < 0.06
print("PASS 닫힌 식·갈림점·토큰 게임이 모두 일치")
