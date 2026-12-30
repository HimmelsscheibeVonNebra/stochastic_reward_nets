"""12회차 실습 · 백신 냉장고의 하룻밤 — 밤을 여러 번 흉내 내고, 신뢰구간이 약속을 지키는지 잰다."""
import math
import random

NIGHT = 600.0       # 밤의 길이 (분)
POWER_ON = 300.0    # 정전이 올 때까지 평균 (분)
OUTAGE = 20.0       # 정전이 이어지는 평균 (분)
WARM = 40.0         # 정전 중에 온도가 한 칸(2도) 오르는 평균 (분)
COOL = 20.0         # 전기가 있을 때 한 칸 내려가는 평균 (분)
LIMIT = 3           # 2도에서 세 칸 오르면 8도: 백신을 버린다
SHIFT = 0.05        # 이 확률을 넘으면 야간 당직을 세운다
N, REPEAT = 100, 200    # 한 실험의 밤 수, 실험을 되풀이하는 횟수
SEED = 12
Z = 1.96
NEVER = float("inf")


def outage(rng):
    return rng.expovariate(1 / OUTAGE)


def night(rng, log=None):
    """하룻밤을 사건 순서대로 흉내 낸다. 8도에 닿으면 True. log 를 주면 (시각, 전기, 온도 칸)을 적는다."""
    on, heat = True, 0
    flip, step = rng.expovariate(1 / POWER_ON), NEVER       # 다음 정전·복구 시각, 다음 온도 변화 시각
    while True:
        t = min(flip, step)
        if t >= NIGHT:
            return False
        if flip <= step:
            on = not on
            flip = t + (rng.expovariate(1 / POWER_ON) if on else outage(rng))
        else:
            heat += -1 if on else 1
        if log is not None:
            log.append((t, on, heat))
        if heat >= LIMIT:
            return True
        if on:
            step = t + rng.expovariate(1 / COOL) if heat else NEVER
        else:
            step = t + rng.expovariate(1 / WARM)


def exact(t=NIGHT):
    """같은 모델의 참값: 상태 (전기, 온도 칸)의 과도확률을 균등화로 구한다."""
    lam = 1 / POWER_ON + 1 / OUTAGE + 1 / WARM + 1 / COOL
    v = {(True, 0): 1.0}
    total, n = 0.0, 0
    while n < lam * t + 10 * math.sqrt(lam * t) + 20:
        total += v.get("넘음", 0.0) * math.exp(n * math.log(lam * t) - lam * t - math.lgamma(n + 1))
        nxt = {}
        for s, p in v.items():
            out = []
            if s != "넘음":
                on, h = s
                out.append((1 / (POWER_ON if on else OUTAGE), (not on, h)))
                if on and h:
                    out.append((1 / COOL, (on, h - 1)))
                if not on:
                    out.append((1 / WARM, (on, h + 1) if h + 1 < LIMIT else "넘음"))
            for rate, to in out:
                nxt[to] = nxt.get(to, 0.0) + p * rate / lam
            nxt[s] = nxt.get(s, 0.0) + p * (1 - sum(r for r, _ in out) / lam)
        v, n = nxt, n + 1
    return total


def wald(k, n):
    p = k / n
    h = Z * math.sqrt(p * (1 - p) / n)
    return p - h, p + h


def wilson(k, n):
    p, d = k / n, 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return c - h, c + h


def coverage(interval, p, n):
    """구간이 p 를 덮는 k 의 이항확률만 더한 정확한 포함률."""
    total = 0.0
    for k in range(n + 1):
        lo, hi = interval(k, n)
        if lo <= p <= hi:
            total += math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
                              + k * math.log(p) + (n - k) * math.log(1 - p))
    return total


rng = random.Random(SEED)
bad = [night(rng) for _ in range(N * REPEAT)]               # 밤 2만 번을 한 번만 만들어 두 가지로 쓴다
truth = exact()
print(f"참값(균등화): 하룻밤에 8도를 넘을 확률 {truth:.6f}\n")
print("밤 수     넘은 밤   추정값    Wilson 95% 구간      폭      당직 판단")
for n in (100, 400, 1600, 6400, N * REPEAT):
    k = sum(bad[:n])
    lo, hi = wilson(k, n)
    verdict = "세운다" if lo > SHIFT else "안 세운다" if hi < SHIFT else "아직 모른다"
    print(f"{n:6d}  {k:6d}    {k / n:.4f}    [{lo:.4f}, {hi:.4f}]   {hi - lo:.4f}   {verdict}")

counts = [sum(bad[i * N:(i + 1) * N]) for i in range(REPEAT)]
print(f"\n밤 {N}번짜리 실험을 {REPEAT}번 되풀이: 넘은 밤 수 {min(counts)}~{max(counts)}")
print("구간      덮은 비율   이항분포로 구한 포함률")
hit, cover = {}, {}
for name, f in (("Wald", wald), ("Wilson", wilson)):
    hit[name] = sum(f(k, N)[0] <= truth <= f(k, N)[1] for k in counts) / REPEAT
    cover[name] = coverage(f, truth, N)
    print(f"{name:<8}  {hit[name]:.3f}       {cover[name]:.4f}")

need = math.ceil(Z * Z * truth * (1 - truth) / (truth - SHIFT)**2)
print(f"\n참값과 기준의 차이 {truth - SHIFT:.4f} 만큼 반폭을 줄이려면 밤이 약 {need}번 필요하다")

se = math.sqrt(truth * (1 - truth) / len(bad))
assert abs(sum(bad) / len(bad) - truth) < 4 * se                                    # 시뮬레이션과 균등화
for name in cover:
    assert abs(hit[name] - cover[name]) < 4 * math.sqrt(cover[name] * (1 - cover[name]) / REPEAT) + 1e-9
assert abs(coverage(lambda k, n: (0, 1), truth, N) - 1) < 1e-9                      # 확률의 합은 1
print("PASS 시뮬레이션이 참값과 맞고, 덮은 비율이 이항분포의 포함률과 맞는다")
