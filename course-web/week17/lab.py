"""17회차 실습 · 섬마을 발전소의 정비 인력 — 인력 수별 정전 시간과 비용을 구해 권고안을 쓴다."""
import random

GENERATORS = 4      # 발전기 수
UNIT = 300          # 발전기 한 대의 출력 (kW)
MTTF = 500.0        # 한 대가 고장 나기까지 평균 시간
MTTR = 50.0         # 정비 한 건의 평균 시간 (정비사 한 명)
DEMAND = [("밤", 8.0, 1), ("낮", 12.0, 2), ("저녁", 4.0, 3)]      # 이름, 길이(h), 필요한 발전기 수
WAGE = 6000         # 정비사 한 명의 1년 인건비 (만 원)
LOSS = 3000         # 공급하지 못한 전력 1 kWh 의 손실 (원)
STORM = 0.0         # 모든 발전기를 한꺼번에 세우는 폭풍의 1년 평균 횟수
YEAR = 8760
SEED = 17

# 전이: 이름, 입력 {place: 다중도}, 출력, 평균 지연, 무한 서버인가
PLACES = ("Up", "Down", "Crew") + tuple(d[0] for d in DEMAND)
NET = [("Fail", {"Up": 1}, {"Down": 1}, MTTF, True),
       ("Repair", {"Down": 1, "Crew": 1}, {"Up": 1, "Crew": 1}, MTTR, True)]
NET += [(f"{a[0]}→{b[0]}", {a[0]: 1}, {b[0]: 1}, a[1], False) for a, b in zip(DEMAND, DEMAND[1:] + DEMAND[:1])]


def moves(m, storm=STORM):
    """marking m 에서 가능한 (전이 이름, 율, 다음 marking)."""
    for name, ins, outs, delay, infinite in NET:
        d = min(m[PLACES.index(p)] // k for p, k in ins.items())
        if d:
            nxt = tuple(m[i] - ins.get(p, 0) + outs.get(p, 0) for i, p in enumerate(PLACES))
            yield name, (d if infinite else 1) / delay, nxt
    if storm and m[0]:
        yield "Storm", storm / YEAR, (0, m[0] + m[1]) + m[2:]


def steady(crews, storm=STORM):
    """marking 을 모두 찾고 πQ = 0, Σπ = 1 을 가우스 소거로 푼다. {marking: 확률} 을 돌려준다."""
    states = [(GENERATORS, 0, crews, 1, 0, 0)]
    for m in states:
        states += [x for _, _, x in moves(m, storm) if x not in states]
    n = len(states)
    a = [[0.0] * (n + 1) for _ in range(n)]
    for i, m in enumerate(states):
        for _, rate, nxt in moves(m, storm):
            a[states.index(nxt)][i] += rate
            a[i][i] -= rate
    a[-1] = [1.0] * (n + 1)
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(a[r][c]))
        a[c], a[p] = a[p], a[c]
        for r in range(n):
            if r != c and a[r][c]:
                f = a[r][c] / a[c][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return {m: a[i][n] / a[i][i] for i, m in enumerate(states)}


def short(m):
    """보상: 이 marking 에서 모자라는 전력 (kW)."""
    need = sum(d[2] * tok for d, tok in zip(DEMAND, m[3:]))
    return max(need - m[0], 0) * UNIT


def report(crews, storm=STORM):
    """인력 수 하나의 지표: 평균 작동, 정비 대기, 1년 정전 시간, 1년 부족 전력량, 손실, 총비용(만 원)."""
    pi = steady(crews, storm)
    up = sum(p * m[0] for m, p in pi.items())
    wait = sum(p * max(m[1] - m[2], 0) for m, p in pi.items())
    hours = YEAR * sum(p for m, p in pi.items() if short(m))
    kwh = YEAR * sum(p * short(m) for m, p in pi.items())
    loss = kwh * LOSS / 10000
    return dict(pi=pi, up=up, wait=wait, hours=hours, kwh=kwh, loss=loss, total=loss + crews * WAGE)


def closed(crews):
    """독립 검산 ①: 고장 대수의 이웃 비를 곱하고, 하루 중 각 수요의 비율을 따로 곱한다. 1년 부족 전력량."""
    w = [1.0]
    for d in range(GENERATORS):
        w.append(w[-1] * (GENERATORS - d) * MTTR / MTTF / min(d + 1, crews))
    day = sum(d[1] for d in DEMAND)
    return YEAR * UNIT * sum(x / sum(w) * h / day * max(need - (GENERATORS - k), 0)
                             for k, x in enumerate(w) for _, h, need in DEMAND)


def simulate(crews, hours, rng):
    """독립 검산 ②: 정확히 24시간마다 되풀이되는 수요 아래에서 고장과 정비를 흉내 낸다. 1년 부족 전력량."""
    def used(u, t):                                  # 0시부터 t 까지 u 대만 돌 때 모자라는 양 (대·h)
        days, rest = divmod(t, 24)
        total = 0.0
        for _, h, need in DEMAND:
            total += max(need - u, 0) * (days * h + min(max(rest, 0), h))
            rest -= h
        return total
    t, u, area = 0.0, GENERATORS, 0.0
    while t < hours:
        fail, fix = u / MTTF, min(GENERATORS - u, crews) / MTTR
        nxt = t + rng.expovariate(fail + fix)
        area += used(u, nxt) - used(u, t)
        t, u = nxt, u - 1 if rng.random() * (fail + fix) < fail else u + 1
    return area / t * UNIT * YEAR


rows = {c: report(c) for c in range(1, GENERATORS + 1)}
print(f"상태 {len(rows[1]['pi'])}개 (작동 대수 {GENERATORS + 1} × 수요 {len(DEMAND)})")
print("인력  평균작동  정비대기  정전(h/년)  부족(kWh/년)  손실(만원)  총비용(만원)")
for c, r in rows.items():
    print(f" {c}    {r['up']:.4f}    {r['wait']:.4f}    {r['hours']:7.2f}     {r['kwh']:8.0f}     {r['loss']:7.0f}     {r['total']:7.0f}")
best = min(rows, key=lambda c: rows[c]["total"])
print(f"총비용이 가장 작은 인력: {best}명")

print("\n한 명 더    줄어드는 부족(kWh/년)   인건비와 같아지는 1 kWh 의 손실(원)")
for c in range(1, GENERATORS):
    gain = rows[c]["kwh"] - rows[c + 1]["kwh"]
    print(f" {c} → {c + 1}      {gain:9.1f}              {WAGE * 10000 / gain:12.0f}")

for r in rows.values():
    assert abs(sum(r["pi"].values()) - 1) < 1e-12
if STORM:
    print(f"\n폭풍이 1년에 {STORM}번 온다고 두었다. 이웃 비를 곱하는 닫힌 식은 쓸 수 없어 확률의 합만 검사한다.")
    print(f"PASS 확률의 합 1, 총비용이 가장 작은 인력 {best}명")
else:
    sim = simulate(1, 4_000_000, random.Random(SEED))
    print(f"\n검산 (1명, kWh/년): 상태방정식 {rows[1]['kwh']:.0f}, 닫힌 식 {closed(1):.0f}, 흉내 내기 {sim:.0f}")
    for c, r in rows.items():
        busy = sum(p * min(m[1], m[2]) for m, p in r["pi"].items())
        assert abs(r["up"] / MTTF - busy / MTTR) < 1e-12         # 고장 건수 = 정비 완료 건수
        assert abs(r["kwh"] / closed(c) - 1) < 1e-9
    assert abs(sim / closed(1) - 1) < 0.15
    print(f"PASS 닫힌 식·건수 균형·흉내 내기가 일치, 총비용이 가장 작은 인력 {best}명")
