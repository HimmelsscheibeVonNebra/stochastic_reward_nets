"""14회차 실습 · 노트북 수리점의 이틀 약속 — 평균은 같고 단계 수만 다른 수리를 기한, 남은 시간, 대기로 견준다."""
import math
import random

MEAN = 24.0          # 수리 한 건의 평균 시간 (두 가게가 같다)
STAGES = (1, 3)      # 가게별 단계 수: 한솔 1 (지수), 두리 3 (진단·교체·검사)
DEADLINES = (8.0, 24.0, 48.0, 72.0)
ARRIVAL = 40.0       # 노트북이 새로 들어오는 평균 간격
ROOM = 40            # 대기 계산에서 가게에 둘 수 있는 최대 대수 (충분히 크게)
RECORDS = [6, 12, 16, 20, 24, 28, 34, 52]      # 두리 수리점의 최근 여덟 건 (시간)
SEED = 14


def closed(k, t, mean=MEAN):
    """Erlang-k 가 t 안에 끝날 확률 = 율 k/mean 인 사건이 k번 이상 일어날 확률."""
    x = k * t / mean
    return 1 - math.exp(-x) * sum(x**i / math.factorial(i) for i in range(k))


def transient(k, t, mean=MEAN):
    """균등화. 상태 = 남은 단계 수 k, …, 1, 0. 모든 단계의 율이 같아 한 걸음마다 단계가 하나 끝난다."""
    x = k * t / mean
    p = [0.0] * k + [1.0]                        # p[남은 단계]
    out, weight, n = [0.0] * (k + 1), math.exp(-x), 0
    while n < x + 12 * math.sqrt(x) + 20:
        out = [o + weight * q for o, q in zip(out, p)]
        p = [p[0] + p[1]] + p[2:] + [0.0]
        n += 1
        weight *= x / n
    return out


def quantile(k, target):
    """완료 확률이 target 이 되는 기한 (이분법)."""
    lo, hi = 0.0, 20 * MEAN
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if closed(k, mid) < target else (lo, mid)
    return hi


def remaining(k, t):
    """t 시간이 지나도 안 끝났을 때 앞으로 남은 평균 시간 = E[남은 단계 | 미완료] × 단계 평균."""
    p = transient(k, t)
    return sum(j * q for j, q in enumerate(p)) / (1 - p[0]) * MEAN / k


def backlog(k):
    """수리대 하나. 상태 = 가게에 남은 단계의 총수 s. 도착은 s 를 k 늘리고 단계 완료는 1 줄인다."""
    lam, mu, top = 1 / ARRIVAL, k / MEAN, k * ROOM
    p = [1.0]                                     # 경계 s | s+1 의 흐름: μ·p(s+1) = λ·Σ p(j), j 는 s−k+1 … s
    for s in range(top):
        p.append(lam / mu * sum(p[j] for j in range(max(0, s - k + 1), s + 1) if j <= top - k))
    total = sum(p)
    return [q / total for q in p]


def waiting(k):
    """기다리는 대수와, 리틀의 법칙으로 구한 평균 대기시간."""
    queue = sum(q * (math.ceil(s / k) - 1) for s, q in enumerate(backlog(k)) if s)
    return queue, queue * ARRIVAL


def handover(k, t):
    """맡긴 때부터 t 안에 끝날 확률: 앞에 남은 단계 s 개와 내 단계 k 개가 모두 끝나야 한다."""
    return sum(q * closed(s + k, t, (s + k) * MEAN / k) for s, q in enumerate(backlog(k)[:25 * k]))


def draw(k, rng):
    return sum(rng.expovariate(k / MEAN) for _ in range(k))


print(f"기한 안에 끝날 확률 (평균 {MEAN:g}시간)")
print("기한(h)  " + "  ".join(f"{k}단계(식)  균등화  " for k in STAGES))
for t in DEADLINES:
    print(f"  {t:4.0f}   " + "   ".join(f"{closed(k, t):.6f} {transient(k, t)[0]:.6f}" for k in STAGES))

print("\n단계 수   CV      48시간 안    95% 기한(h)")
for k in (1, 2, 3, 6, 12, 48):
    print(f"  {k:3d}   {1 / math.sqrt(k):.3f}   {closed(k, 48):.6f}    {quantile(k, .95):6.2f}")

print("\n지난 시간   남은 평균: " + "   ".join(f"{k}단계" for k in STAGES))
for t in (0, 24, 48):
    print(f"   {t:3d}h               " + "  ".join(f"{remaining(k, t):5.2f}h" for k in STAGES))

m = sum(RECORDS) / len(RECORDS)
var = sum((x - m) ** 2 for x in RECORDS) / len(RECORDS)
fit = m * m / var
print(f"\n기록 여덟 건: 평균 {m:.1f}h, 표준편차 {math.sqrt(var):.2f}h, 1/CV² = {fit:.2f} → 단계 {round(fit)}개")

waits = {k: waiting(k) for k in STAGES}
for k, (n, w) in waits.items():
    print(f"수리대 하나, {k}단계: 기다리는 노트북 {n:.4f}대, 평균 대기 {w:.2f}h, 맡긴 뒤 48시간 안 {handover(k, 48):.4f}")

rng = random.Random(SEED)
N = 20000
sims = {k: sum(draw(k, rng) <= 48 for _ in range(N)) / N for k in STAGES}
print(f"\n흉내 {N}건의 48시간 완료 비율: " + ", ".join(f"{k}단계 {v:.4f}" for k, v in sims.items()))

for k in STAGES:
    assert all(abs(closed(k, t) - transient(k, t)[0]) < 1e-10 for t in DEADLINES)
    assert abs(sims[k] - closed(k, 48)) < 0.01
    rho = MEAN / ARRIVAL                          # 폴라체크–힌친 식과 견준다
    assert abs(waits[k][1] - rho / (1 - rho) * (1 + 1 / k) / 2 * MEAN) < 1e-3
    assert abs(remaining(k, 0) - MEAN) < 1e-9
assert abs(handover(1, 48) - (1 - math.exp(-48 * (1 / MEAN - 1 / ARRIVAL)))) < 1e-4       # M/M/1 의 닫힌 식
assert closed(1, 8) > closed(3, 8) and closed(1, 48) < closed(3, 48)
print("PASS 식·균등화·흉내가 일치하고, 대기시간은 폴라체크–힌친 식과 같다")
