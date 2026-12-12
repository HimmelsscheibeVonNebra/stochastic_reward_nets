#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12회차 샘플 패키지 실행기 — 과도 시뮬레이션과 신뢰구간.
Mercury 수치해석을 참값으로 두고, 같은 모델을 몬테카를로(지수 표본)로
시뮬레이션해 추정값·95% Wilson 신뢰구간·실행 규모 효과를 대조한다."""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["surv_ref"]
T, LAM, SEED = 100.0, 0.01, 20261108

def wilson(k, n, z=1.96):
    p = k/n
    d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return c-h, c+h

def extra(rows):
    exact = next(v[0] for _, t, v in rows["surv_ref"] if abs(t-T) < 1e-9)
    out = [(f"참값(수치해석) t={T:g}h", f"{exact:.6f}", True)]
    for n in (100, 1000, 10000):
        rng = random.Random(SEED)
        k = sum(1 for _ in range(n) if rng.expovariate(LAM) > T)
        lo, hi = wilson(k, n)
        ok = lo <= exact <= hi
        out.append((f"MC N={n}: 추정 {k/n:.4f}  CI[{lo:.4f},{hi:.4f}]",
                    f"{'포함' if ok else '미포함'} (폭 {hi-lo:.4f})", ok))
    return out

CHECKS = [
 dict(model="surv_ref", time=100.0, col=0, ref=0.367879572, desc="참값 P(생존, t=100h) = e^(-1)"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="12회차 — 과도 시뮬레이션과 신뢰구간", extra_check=extra))
