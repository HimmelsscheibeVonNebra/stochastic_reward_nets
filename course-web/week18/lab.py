"""18회차 실습 · 수강신청 서버의 대기실 — 목표를 지키는 가장 작은 자리 수와 그 여유를 구한다."""
import heapq
import random

ARRIVALS = 10.8     # 1분에 들어오는 신청 수
WORKERS = 4         # 동시에 처리하는 창구 수
SERVICE = 20.0      # 한 건을 처리하는 평균 시간 (초)
TARGET = 0.01       # 거절되는 비율의 목표 (이하)
WAIT_LIMIT = 60.0   # 받아들인 학생의 평균 대기 한도 (초)
SEED = 18
MU = 60 / SERVICE   # 창구 하나가 1분에 끝내는 건수

# 전이: 이름, 입력, 출력, inhibitor, 율 (None 이면 즉시 전이). 시간 전이의 율은 활성도에 비례한다.
PLACES = ("Click", "Room", "Free", "Worker")
NET = [("Arrive", {}, {"Click": 1}, (), ARRIVALS),
       ("Enter", {"Click": 1, "Free": 1}, {"Room": 1}, (), None),
       ("Refuse", {"Click": 1}, {}, ("Free",), None),
       ("Serve", {"Room": 1, "Worker": 1}, {"Free": 1, "Worker": 1}, (), MU)]


def fire(m, timed):
    """marking m 에서 발화할 수 있는 (이름, 율, 다음 marking). timed 가 거짓이면 즉시 전이만 본다."""
    for name, ins, outs, stop, rate in NET:
        d = min((m[PLACES.index(p)] // k for p, k in ins.items()), default=1)
        if d and (rate is not None) == timed and not any(m[PLACES.index(p)] for p in stop):
            yield name, d * (rate or 0), tuple(x - ins.get(p, 0) + outs.get(p, 0) for p, x in zip(PLACES, m))


def moves(m):
    """시간 전이 하나와 뒤따르는 즉시 전이를 묶은 이동 (이름, 율, 다음 marking)."""
    for name, rate, n in fire(m, True):
        for quick, _, after in fire(n, False):
            name, n = quick, after
        yield name, rate, n


def steady(room):
    """marking 을 열거하고 πQ = 0, Σπ = 1 을 가우스 소거로 푼다. 시스템 안의 학생 수별 확률."""
    states = [(0, 0, room, WORKERS)]
    for m in states:
        states += [n for _, _, n in moves(m) if n not in states]
    n = len(states)
    a = [[0.0] * (n + 1) for _ in range(n)]
    for i, m in enumerate(states):
        for _, rate, nxt in moves(m):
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
    pi = {m[1]: a[i][n] / a[i][i] for i, m in enumerate(states)}
    return [pi[k] for k in range(room + 1)]


def closed(room, rate=ARRIVALS):
    """닫힌 식: 이웃한 두 상태의 비 (도착률 ÷ 처리율)를 차례로 곱하고 합으로 나눈다."""
    w = [1.0]
    for n in range(1, room + 1):
        w.append(w[-1] * rate / (min(n, WORKERS) * MU))
    return [x / sum(w) for x in w]


def measures(pi, rate=ARRIVALS):
    """거절 비율, 받아들인 학생의 평균 대기(초), 창구가 일하는 비율."""
    line = sum(max(n - WORKERS, 0) * p for n, p in enumerate(pi))
    busy = sum(min(n, WORKERS) * p for n, p in enumerate(pi)) / WORKERS
    return pi[-1], 60 * line / (rate * (1 - pi[-1])), busy


def smallest(rate=ARRIVALS, target=TARGET, limit=200):
    """거절 비율이 target 이하인 가장 작은 자리 수. limit 까지 없으면 None."""
    return next((k for k in range(WORKERS, limit + 1) if closed(k, rate)[-1] <= target), None)


def margin(room, target=TARGET):
    """목표를 지키면서 견딜 수 있는 가장 큰 도착률 (이분법)."""
    lo, hi = 0.0, 100.0
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if closed(room, mid)[-1] <= target else (lo, mid)
    return lo


def simulate(room, students, rng):
    """학생 한 명씩 따라간다: 자리가 없으면 거절, 있으면 가장 먼저 비는 창구에서 처리한다."""
    t, inside, free, refused, waited = 0.0, [], [0.0] * WORKERS, 0, 0.0
    for _ in range(students):
        t += rng.expovariate(ARRIVALS)
        while inside and inside[0] <= t:
            heapq.heappop(inside)
        if len(inside) >= room:
            refused += 1
            continue
        start = max(t, free[0])
        done = start + rng.expovariate(MU)
        heapq.heapreplace(free, done)
        heapq.heappush(inside, done)
        waited += start - t
    return refused / students, 60 * waited / (students - refused)


best = smallest()
if best is None:
    raise SystemExit(f"200자리까지 늘려도 목표를 지킬 수 없다. 줄일 수 없는 거절은 {max(0, 1 - WORKERS * MU / ARRIVALS):.4f}")
print(f"도착 {ARRIVALS}건/분, 처리 능력 {WORKERS * MU:.1f}건/분, 부하 {ARRIVALS / WORKERS / MU:.3f}")
print("자리(처리 중 포함)  거절 비율   평균 대기(초)  견디는 도착률(건/분)")
for k in sorted({4, 8, 12, 16, best - 1, best, best + 4, best + 8, best + 12}):
    b, w, _ = measures(closed(k))
    ok = ("목표 충족" if b <= TARGET else "") + (", 대기 초과" if w > WAIT_LIMIT else "")
    print(f"      {k:3d}          {b:.5f}     {w:6.2f}        {margin(k):6.3f}      {ok}")
print(f"목표 {TARGET:.1%} 를 지키는 가장 작은 자리 수: {best} (처리 {WORKERS} + 대기 {best - WORKERS})")

print("\n도착이 달라지면       " + f"{best}자리의 거절   필요한 자리와 그때의 평균 대기      줄일 수 없는 거절")
for up in (0.95, 1.0, 1.05, 1.1, 1.2):
    r = ARRIVALS * up
    need, floor = smallest(r), max(0.0, 1 - WORKERS * MU / r)
    plan = f"{need:3d}자리, {measures(closed(need, r), r)[1]:6.2f}초" if need else "없음 (자리로는 안 됨)" if floor > TARGET else "200자리 넘음"
    print(f"  {up:4.0%}  {r:5.2f}건/분      {closed(best, r)[-1]:.4f}         {plan:24s}   {floor:.4f}")

pi, ref = steady(best), closed(best)
b, w, busy = measures(pi)
sb, sw = simulate(best, 200_000, random.Random(SEED))
print(f"\n검산 ({best}자리): 거절 {b:.5f} / 닫힌 식 {ref[-1]:.5f} / 흉내 내기 {sb:.5f}, 대기 {w:.2f}초 / {sw:.2f}초")
assert max(abs(x - y) for x, y in zip(pi, ref)) < 1e-10
assert abs(ARRIVALS * (1 - b) - WORKERS * MU * busy) < 1e-9          # 받아들인 건수 = 끝낸 건수
assert b <= TARGET < closed(best - 1)[-1]
assert abs(sb - b) < 0.004 and abs(sw / w - 1) < 0.15
print(f"PASS 연립방정식·닫힌 식·건수 균형·흉내 내기가 일치, 가장 작은 자리 수 {best}")
