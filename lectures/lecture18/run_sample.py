#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""18회차 샘플 패키지 실행기 — 종합 예제 ② 대기열 용량 선택.
차단 확률 목표 0.20 이하를 만족하는 최소 용량 k를 k=1..4 실행값으로 고른다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["mm11", "mm12", "mm13", "mm14"]
TARGET = 0.20

def extra(rows):
    block = {m: rows[m][0][2][0] for m in MODELS}
    best = min(k for k, m in zip((1,2,3,4), MODELS) if block[m] <= TARGET)
    ok = best == 3 and block["mm12"] > TARGET
    return [(f"목표 차단≤{TARGET} — k별 차단 " +
             ", ".join(f"k={k}:{block[m]:.4f}" for k, m in zip((1,2,3,4), MODELS)),
             f"최소 충족 k={best}", ok)]

CHECKS = [
 dict(model="mm12", time=0.0, col=0, ref=0.262295064, tol=5e-8, desc="k=2 차단 0.2623 > 0.20"),
 dict(model="mm13", time=0.0, col=0, ref=0.173441697, tol=5e-8, desc="k=3 차단 0.1734 ≤ 0.20"),
 dict(model="mm14", time=0.0, col=0, ref=0.121846676, tol=5e-8, desc="k=4 차단 — 여유"),
 dict(model="mm13", time=0.0, col=1, ref=1.224932145, tol=5e-8, desc="k=3 평균 고객"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="18회차 — 종합 예제 ② 대기열 용량 선택", extra_check=extra))
