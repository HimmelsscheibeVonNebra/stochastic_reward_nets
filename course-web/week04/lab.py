"""4회차 실습 · 풍력 발전기 세 대와 정비팀 하나 — 상태를 열거하고 정비팀이 병목이 되는 때를 찾는다."""
import random

TURBINES = 3        # 발전기 수
CREWS = 1           # 정비팀 수
MTTF = 800.0        # 한 대가 고장 나기까지 평균 시간
MTTR = 40.0         # 정비 한 건의 평균 시간
SEED = 4

# 전이: 이름, 입력 {place: 다중도}, 출력, 평균 지연, 무한 서버인가
NET = [("Fail", {"Up": 1}, {"Down": 1}, MTTF, True),
       ("Repair", {"Down": 1, "Crew": 1}, {"Up": 1, "Crew": 1}, MTTR, True)]
PLACES = ("Up", "Down", "Crew")


def degree(m, inputs):
    """활성도: 입력 place 마다 토큰 수 ÷ 다중도의 몫을 구해 그 가운데 가장 작은 것."""
    return min(m[PLACES.index(p)] // k for p, k in inputs.items())


def moves(m, net=NET):
    """marking m 에서 가능한 (전이 이름, 율, 다음 marking)."""
    for name, ins, outs, delay, infinite in net:
        d = degree(m, ins)
        if d:
            nxt = tuple(m[i] - ins.get(p, 0) + outs.get(p, 0) for i, p in enumerate(PLACES))
            yield name, (d if infinite else 1) / delay, nxt


def explore(start, net=NET):
    """너비 우선으로 도달 가능한 marking 을 모두 찾는다."""
    seen = [start]
    for m in seen:
        seen += [n for _, _, n in moves(m, net) if n not in seen]
    return seen


def steady(states, net=NET):
    """πQ = 0, Σπ = 1 을 가우스 소거로 푼다."""
    n = len(states)
    a = [[0.0] * (n + 1) for _ in range(n)]
    for i, m in enumerate(states):
        for _, rate, nxt in moves(m, net):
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


def report(crews, net=NET):
    states = explore((TURBINES, 0, crews), net)
    pi = steady(states, net)
    up = sum(p * m[0] for p, m in zip(pi, states))
    wait = sum(p * max(m[1] - m[2], 0) for p, m in zip(pi, states))
    busy = sum(p * min(m[1], m[2]) for p, m in zip(pi, states)) / crews
    return states, pi, up, wait, busy


def simulate(crews, hours, rng):
    """토큰 게임을 시간과 함께 진행해 평균 작동 대수를 잰다."""
    m, t, area = (TURBINES, 0, crews), 0.0, 0.0
    while t < hours:
        options = list(moves(m))
        total = sum(r for _, r, _ in options)
        dt = min(rng.expovariate(total), hours - t)
        area += m[0] * dt
        t += dt
        m = rng.choices([o[2] for o in options], [o[1] for o in options])[0]
    return area / hours


states, pi, up, wait, busy = report(CREWS)
print("marking (Up,Down,Crew)   확률       나가는 전이")
for m, p in zip(states, pi):
    print(f"  {m}            {p:.6f}   " + ", ".join(f"{n} {r:.5f}" for n, r, _ in moves(m)))
print(f"\n평균 작동 {up:.4f}대, 정비를 기다리는 발전기 {wait:.4f}대, 정비팀이 일하는 비율 {busy:.4f}")

print("\n정비팀 수   평균 작동   기다림    팀당 가동률")
rows = {}
for c in (1, 2, 3):
    _, _, u, w, b = report(c)
    rows[c] = u
    print(f"   {c}        {u:.4f}     {w:.4f}    {b:.4f}")

wrong = [NET[0][:4] + (False,), NET[1]]          # Fail 을 단일 서버로 잘못 둔 모델
wrong_up = report(CREWS, wrong)[2]
print(f"\nFail 을 단일 서버로 잘못 두면 평균 작동 {wrong_up:.4f}대 (실제보다 좋아 보인다)")
sim = simulate(CREWS, 400_000, random.Random(SEED))
print(f"토큰 게임 40만 시간의 평균 작동 {sim:.4f}대")

r = MTTR / MTTF                                  # 닫힌 식: 1 : 3r : 6r² : 6r³ (정비팀 1)
weights = [1, 3 * r, 6 * r**2, 6 * r**3]
assert all(abs(p - w / sum(weights)) < 1e-12 for p, w in zip(pi, weights))
assert all(m[0] + m[1] == TURBINES for m in states)
assert abs(up / MTTF - busy * CREWS / MTTR) < 1e-12          # 고장 건수 = 정비 완료 건수
assert abs(rows[3] - TURBINES / (1 + r)) < 1e-12             # 팀이 셋이면 서로 독립
assert abs(sim - up) < 0.03 and wrong_up > up
print("PASS 상태 4개, 닫힌 식·건수 균형·토큰 게임이 모두 일치")
