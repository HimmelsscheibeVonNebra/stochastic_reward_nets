"""16회차 실습 · 약국의 조제 로봇 — 정상분포를 미분해 민감도를 구하고, 일부러 넣은 오류를 증상으로 찾는다."""

BASE = {"arrive": 3.0, "dispense": 2.0, "jam": 240.0, "fix": 40.0}      # 평균 시간 (분)
SLOTS = 4                                                               # 로봇이 받아 둘 수 있는 처방 수
NAMES = {"arrive": "처방 간격", "dispense": "조제 시간", "jam": "걸림 간격", "fix": "수리 시간"}
PLACES = ("Rx", "Slot", "Tray", "Ready", "Stuck")

# 전이: 이름, 입력, 출력, 억제, 지연의 이름 (None 이면 즉시)
NET = [("Arrive", (), ("Rx",), (), "arrive"),
       ("Accept", ("Rx", "Slot"), ("Tray",), (), None),
       ("Manual", ("Rx",), (), ("Slot",), None),
       ("Dispense", ("Tray", "Ready"), ("Slot", "Ready"), (), "dispense"),
       ("Jam", ("Tray", "Ready"), ("Tray", "Stuck"), (), "jam"),        # 조제하는 동안에만 걸린다
       ("Fix", ("Stuck",), ("Ready",), (), "fix")]


def fire(m, net, timed):
    """활성인 시간 전이(또는 즉시 전이)와 다음 marking."""
    c = dict(zip(PLACES, m))
    for name, ins, outs, stop, key in net:
        if (key is not None) == timed and all(c[p] for p in ins) and not any(c[p] for p in stop):
            yield name, key, tuple(c[p] - ins.count(p) + outs.count(p) for p in PLACES)


def settle(m, net):
    """즉시 전이를 끝까지 발화한 결과 {marking: 확률}. 여럿이 열리면 같은 확률로 나눈다."""
    nxt = [n for _, _, n in fire(m, net, False)]
    out = {m: 1.0} if not nxt else {}
    for n in nxt:
        for k, p in settle(n, net).items():
            out[k] = out.get(k, 0) + p / len(nxt)
    return out


def explore(net, start):
    """상태와 전이 목록 (출발, 도착, 지연의 이름, 갈림 확률)."""
    states, arcs = [start], []
    for m in states:
        for _, key, mid in fire(m, net, True):
            for n, p in settle(mid, net).items():
                states += [n] if n not in states else []
                arcs.append((states.index(m), states.index(n), key, p))
    return states, arcs


def linear(arcs, rhs):
    """x·Q = rhs, Σx = 마지막 값. arcs = (i, j, 율). 가우스–조르당 소거."""
    n = len(rhs)
    a = [[0.0] * n + [rhs[j]] for j in range(n)]
    for i, j, r in arcs:
        a[j][i] += r
        a[i][i] -= r
    a[-1] = [1.0] * n + [rhs[-1]]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(a[r][c]))
        a[c], a[p] = a[p], a[c]
        for r in range(n):
            f = a[r][c] / a[c][c]
            if r != c and f:
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return [a[i][n] / a[i][i] for i in range(n)]


def solve(par=BASE, slots=SLOTS, net=NET):
    """상태, 정상분포 π, 전이 목록."""
    states, arcs = explore(net, (0, slots, 0, 1, 0))
    return states, linear([(i, j, p / par[k]) for i, j, k, p in arcs], [0.0] * (len(states) - 1) + [1.0]), arcs


def slope(key, pi, arcs, par=BASE):
    """π′·Q = −π·Q′, Σπ′ = 0 을 풀어 dπ/d(평균 시간 key) 를 구한다. 율이 1/T 이므로 율의 미분은 −1/T² 이다."""
    rhs = [0.0] * len(pi)
    for i, j, k, p in arcs:
        if k == key:
            change = -p / par[k] ** 2
            rhs[j] -= pi[i] * change
            rhs[i] += pi[i] * change
    return linear([(i, j, p / par[k]) for i, j, k, p in arcs], rhs[:-1] + [0.0])


def manual(par=BASE, slots=SLOTS):
    """손으로 넘어가는 비율 = 칸이 가득 찬 시간의 비율 (처방은 아무 때나 온다)."""
    states, pi, _ = solve(par, slots)
    return sum(p for p, m in zip(pi, states) if m[1] == 0)


def checkup(par=BASE, slots=SLOTS, net=NET):
    """진단표 한 줄: 가득 참 지표, 시간당 완료, 실제로 손으로 간 비율, 처방당 조제 시간(분), 토큰 합이 어긋난 확률."""
    states, pi, _ = solve(par, slots, net)
    busy = sum(p for p, m in zip(pi, states) if m[2] and m[3])
    done = 60 * busy / par["dispense"]
    leak = sum(p for p, m in zip(pi, states) if m[1] + m[2] != SLOTS or m[3] + m[4] != 1)
    return (sum(p for p, m in zip(pi, states) if m[2] == SLOTS), done, 1 - done * par["arrive"] / 60,
            60 * busy / done if done > 1e-9 else 0.0, leak)


states, PI, arcs = solve()
full = [m[1] == 0 for m in states]
now = manual()
stuck = sum(p for p, m in zip(PI, states) if m[4])
print(f"상태 {len(states)}개. 손으로 넘어가는 처방 {now:.4f}, 로봇이 걸려 있는 시간 {stuck:.4f}")

print("\n바꾸는 것     지금(분)   기울기(/분)   탄력성    차분으로 검산")
elastic = {}
for key, name in NAMES.items():
    d = sum(x for x, f in zip(slope(key, PI, arcs), full) if f)
    h = BASE[key] * 1e-4
    diff = (manual(BASE | {key: BASE[key] + h}) - manual(BASE | {key: BASE[key] - h})) / (2 * h)
    elastic[key] = d * BASE[key] / now
    print(f"  {name}   {BASE[key]:6.1f}   {d:+.6f}   {elastic[key]:+.4f}   {diff:+.6f}")
    assert abs(d - diff) < 1e-6
print(f"  네 탄력성의 합 {sum(elastic.values()):+.1e}  (모든 시간을 함께 늘리면 비율은 그대로다)")

PLANS = {"조제 5% 빠르게": ({"dispense": 1.9}, SLOTS), "수리 40분 → 20분": ({"fix": 20.0}, SLOTS),
         "걸림 간격 두 배": ({"jam": 480.0}, SLOTS), "칸 하나 더": ({}, SLOTS + 1)}
print("\n개선안               손 조제 비율   변화")
plans = {}
for name, (change, k) in PLANS.items():
    v = plans[name] = manual(BASE | change, k)
    print(f"  {v:.4f}   {v - now:+.4f}   {name}")

swap = lambda name, new: [new if t[0] == name else t for t in NET]
FAULTS = {"정상": (BASE, SLOTS, NET),
          "가: 조제 지연에 율을 넣음": (BASE | {"dispense": 0.5}, SLOTS, NET),
          "나: 걸린 처방을 돌려놓지 않음": (BASE, SLOTS, swap("Jam", ("Jam", ("Tray", "Ready"), ("Stuck",), (), "jam"))),
          "다: 빈칸 토큰이 0": (BASE, 0, NET),
          "라: Manual 의 억제 arc 빠짐": (BASE, SLOTS, swap("Manual", ("Manual", ("Rx",), (), (), None)))}
print("\n칸이 찬 비율 완료/h   손 비율   분/건   합 어긋남")
found = {}
for name, f in FAULTS.items():
    v = found[name] = checkup(*f)
    print("  {:.4f}   {:7.4f}   {:.4f}   {:.2f}   {:.4f}   ".format(*(abs(x) for x in v)) + name)

ok = found["정상"]
assert abs(ok[0] - ok[2]) < 1e-12 and abs(ok[3] - BASE["dispense"]) < 1e-9 and ok[4] == 0
assert abs(sum(elastic.values())) < 1e-9
assert all(abs(v[0] - v[2]) > 1e-3 or abs(v[3] - 2) > 1e-3 or v[4] > 1e-3 for n, v in found.items() if n != "정상")
r = BASE["dispense"] / BASE["arrive"]            # 거의 걸리지 않는 로봇은 M/M/1/K 와 같다
assert abs(manual(BASE | {"jam": 1e12}) - r**SLOTS / sum(r**n for n in range(SLOTS + 1))) < 1e-9
print("PASS 미분과 차분이 같고, 탄력성의 합은 0, 네 오류가 모두 검사에 걸린다")
