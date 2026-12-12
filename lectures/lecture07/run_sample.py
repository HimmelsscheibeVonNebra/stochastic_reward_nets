#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""7회차 샘플 패키지 실행기 — 정상상태 분포.
πQ=0의 수치해(direct-GTH / iterative Gauss-Seidel)로 수리 10h→0.909091,
수리 20h→0.833333을 자동 대조한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["steady_delay10", "steady_delay20", "steady_curve"]
CHECKS = [
 dict(model="steady_delay10", time=0.0, col=0, ref=0.909090909, tol=5e-9, desc="delay10 direct  10/11"),
 dict(model="steady_delay10", time=0.0, col=1, ref=0.909090909, tol=5e-9, desc="delay10 iterative 10/11"),
 dict(model="steady_delay20", time=0.0, col=0, ref=0.833333333, tol=5e-9, desc="delay20 direct  5/6"),
 dict(model="steady_delay20", time=0.0, col=1, ref=0.833333333, tol=5e-9, desc="delay20 iterative 5/6"),
 dict(model="steady_curve", time=50.0, col=0, ref=0.909462481, desc="과도 곡선 delay10 t=50h"),
 dict(model="steady_curve", time=50.0, col=1, ref=0.841631257, desc="과도 곡선 delay20 t=50h"),
 dict(model="steady_curve", time=400.0, col=0, ref=0.909091003, desc="t=400h 수렴 delay10"),
 dict(model="steady_curve", time=400.0, col=1, ref=0.833333500, desc="t=400h 수렴 delay20"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="7회차 — 정상상태 분포"))
