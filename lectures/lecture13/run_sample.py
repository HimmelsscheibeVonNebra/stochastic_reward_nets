#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""13회차 샘플 패키지 실행기 — 정상상태 시뮬레이션과 워밍업.
같은 모델에서 정확해(stationaryAnalysis)와 시뮬레이션 추정값을 함께 출력하고,
워밍업 길이(0/50/5000)에 따른 차이를 관찰한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["stsim_w0", "stsim_w50", "stsim_w5000"]

def near(v, ref=0.909091, tol=0.02):
    return abs(v - ref) <= tol

def extra(rows):
    out = []
    for m in MODELS:
        vals = rows[m][0][2]
        exact, sim = vals[0], vals[1]
        ok = near(sim)
        out.append((f"{m} — 정확해 {exact:.6f} / 시뮬 {sim:.6f}",
                    f"차이 {abs(sim-exact):.4f} (±0.02 이내)", ok))
    return out

CHECKS = [
 dict(model="stsim_w5000", time=0.0, col=0, ref=0.909090914, tol=5e-8, desc="정확해 direct 10/11"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="13회차 — 정상상태 시뮬레이션과 워밍업", extra_check=extra))
