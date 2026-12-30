"""15회차 실습 · 휴게소의 전기차 충전기 — 자리가 다 차면 지나가는 차를 세고, 기다린 시간과 저울질한다."""
import random

ARRIVE = 40.0       # 차가 오는 평균 간격 (분)
CHARGE = 30.0       # 한 대를 충전하는 평균 시간 (분)
CHARGERS = 1        # 충전기 수
SPACES = 3          # 충전 자리까지 합친 전체 자리 수 K
OPEN = 16 * 60      # 하루 영업시간 (분)
SEED = 15

# 전이: 이름, 입력, 출력, 억제, 평균 지연(None 이면 즉시), 동시에 일할 수 있는 최대 수
PLACES = ("Gate", "Free", "Cars")
NET = [("Arrive", {}, {"Gate": 1}, (), ARRIVE, 1),
       ("Enter", {"Gate": 1, "Free": 1}, {"Cars": 1}, (), None, 1),
       ("PassBy", {"Gate": 1}, {}, ("Free",), None, 1),
       ("Charge", {"Cars": 1}, {"Free": 1}, (), CHARGE, CHARGERS)]


def moves(m, net):
    """marking m 에서 활성인 (이름, 지연, 활성도, 다음 marking). 즉시 전이가 있으면 그것만 돌려준다."""
    out = []
    for name, ins, outs, stop, delay, servers in net:
        if all(m[PLACES.index(p)] >= k for p, k in ins.items()) and not any(m[PLACES.index(p)] for p in stop):
            d = min([m[PLACES.index(p)] // k for p, k in ins.items()] + [servers])
            out.append((name, delay, d, tuple(m[i] - ins.get(p, 0) + outs.get(p, 0) for i, p in enumerate(PLACES))))
    return [o for o in out if o[1] is None] or out


def settle(m, net, fired=()):
    """즉시 전이를 모두 발화시켜 시간이 흐르는 marking 까지 간다 (여기서는 갈림이 없다)."""
    step = moves(m, net)
    if step and step[0][1] is None:
        assert len(step) == 1, "즉시 전이 둘이 동시에 활성이다"
        return settle(step[0][3], net, fired + (step[0][0],))
    return m, fired


def rates(m, net):
    """(시간 전이 이름, 율, 즉시 전이까지 끝난 다음 marking, 그때 발화한 즉시 전이)."""
    return [(name, d / delay, *settle(nxt, net)) for name, delay, d, nxt in moves(m, net)]


def solve(net, spaces):
    """상태를 열거하고 정상분포를 구한다. πQ = 0 을 가우스–자이델로 되풀이해 푼다."""
    states = [(0, spaces, 0)]
    for m in states:
        states += [n for _, _, n, _ in rates(m, net) if n not in states]
    into = {m: [] for m in states}
    out = dict.fromkeys(states, 0.0)
    for m in states:
        for _, r, n, _ in rates(m, net):
            if n != m:                           # 지나간 차는 marking 을 바꾸지 않는다
                into[n].append((m, r))
                out[m] += r
    pi = dict.fromkeys(states, 1.0)
    for _ in range(600):
        for m in states:
            pi[m] = sum(pi[a] * r for a, r in into[m]) / out[m]
    total = sum(pi.values())
    return {m: p / total for m, p in pi.items()}


def measures(pi, chargers=CHARGERS, arrive=ARRIVE, charge=CHARGE):
    lost = sum(p for m, p in pi.items() if m[1] == 0)           # PASTA: 가득 찬 시간의 비율 = 놓친 차의 비율
    cars = sum(p * m[2] for m, p in pi.items())
    done = sum(p * min(m[2], chargers) for m, p in pi.items()) / charge
    stay = cars / done                                           # 리틀의 법칙: 들어온 차가 머문 시간
    return {"lost": lost, "cars": cars, "done": done, "stay": stay, "wait": stay - charge, "miss": lost * OPEN / arrive}


def simulate(net, spaces, cars, rng):
    """토큰 게임. 온 차 가운데 지나간 비율과 가득 찬 시간의 비율을 따로 잰다."""
    m, t, full, seen, passed, memo = (0, spaces, 0), 0.0, 0.0, 0, 0, {}
    while seen < cars:
        if m not in memo:                        # 같은 marking 을 다시 계산하지 않는다
            opts = rates(m, net)
            memo[m] = opts, [o[1] for o in opts], sum(o[1] for o in opts)
        opts, w, total = memo[m]
        dt = rng.expovariate(total)
        t += dt
        full += dt if m[1] == 0 else 0
        name, _, m, fired = rng.choices(opts, w)[0]
        seen += name == "Arrive"
        passed += "PassBy" in fired
    return passed / seen, full / t


pi = solve(NET, SPACES)
print("marking (Gate,Free,Cars)   장기 확률   다음에 일어날 일")
for m, p in pi.items():
    print(f"   {m}              {p:.6f}   " + ", ".join(f"{n}{'→' + f[0] if f else ''} {60 * r:.1f}/h" for n, r, _, f in rates(m, NET)))
base = measures(pi)
print(f"\n지나가는 차 {base['lost']:.4f}, 하루 {base['miss']:.2f}대 / 충전 마친 차 시간당 {60 * base['done']:.4f}대")
print(f"휴게소에 있는 차 평균 {base['cars']:.4f}대, 머문 시간 {base['stay']:.2f}분, 그 가운데 대기 {base['wait']:.2f}분")

print("\n전체 자리   놓침 비율   하루 놓침   평균 대기(분)")
table = {}
for k in range(1, 9):
    table[k] = measures(solve(NET, k))
    print(f"    {k}        {table[k]['lost']:.4f}     {table[k]['miss']:5.2f}대     {table[k]['wait']:6.2f}")

PLANS = {"지금 그대로": (CHARGERS, CHARGE, SPACES), "대기 자리 둘 더": (CHARGERS, CHARGE, SPACES + 2),
         "20분 충전기로 교체": (CHARGERS, 20.0, SPACES), "충전기 하나 더": (CHARGERS + 1, CHARGE, SPACES)}
print("\n  하루 놓침  대기(분)  개선안")
plans = {}
for name, (c, charge, k) in PLANS.items():
    plans[name] = measures(solve(NET[:3] + [("Charge", {"Cars": 1}, {"Free": 1}, (), charge, c)], k), c, charge=charge)
    print(f"  {plans[name]['miss']:5.2f}대    {plans[name]['wait']:5.2f}   {name}")

passed, full = simulate(NET, SPACES, 20000, random.Random(SEED))
print(f"\n차 2만 대 흉내: 지나간 차의 비율 {passed:.4f}, 가득 찬 시간의 비율 {full:.4f}")

for k in range(1, 9):
    assert abs(table[k]["done"] - (1 - table[k]["lost"]) / ARRIVE) < 1e-12        # 들어온 차 = 충전 마친 차
    if CHARGERS == 1:
        rho = CHARGE / ARRIVE                     # 닫힌 식: π(n) 은 ρⁿ 에 비례한다
        assert abs(table[k]["lost"] - rho**k / sum(rho**n for n in range(k + 1))) < 1e-10
        if k > 1:                                 # 들어온 차는 자리가 하나 적은 휴게소의 정상분포를 본다
            assert abs(table[k]["stay"] - CHARGE * (1 + table[k - 1]["cars"])) < 1e-8
assert all(m[1] + m[2] == SPACES for m in pi)
assert abs(passed - base["lost"]) < 0.015 and abs(full - base["lost"]) < 0.015
print("PASS 정상분포·흐름 균형·흉내가 일치하고, 자리 하나 적은 휴게소로 대기시간을 검산했다")
