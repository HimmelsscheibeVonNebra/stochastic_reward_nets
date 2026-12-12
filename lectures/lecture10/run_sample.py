#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""10회차 샘플 패키지 실행기 — 과도해석과 누적 보상.
고장 시작 모델의 시점 확률(t=10h 0.606481)과 곡선의 수치 적분
(첫 10h 기대 가동시간 3.577447h)을 자동 대조한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["points_down", "curve_down", "grid_fine"]
CHECKS = [
 dict(model="points_down", time=5.0, col=0, ref=0.384591053, desc="t=5h  작동 확률"),
 dict(model="points_down", time=10.0, col=0, ref=0.606480812, desc="t=10h 작동 확률 (기준값 0.606481)"),
 dict(model="points_down", time=20.0, col=0, ref=0.808360788, desc="t=20h 작동 확률"),
 dict(model="curve_down", time=10.0, col=0, ref=0.606480812, desc="곡선 파일 t=10h 일치"),
]

def simpson(pts):
    """pts: [(t,v)] 등간격 가정."""
    n = len(pts) - 1
    h = (pts[-1][0] - pts[0][0]) / n
    s = pts[0][1] + pts[-1][1] + 4*sum(v for _, v in pts[1:-1:2]) \
        + 2*sum(v for _, v in pts[2:-1:2])
    return s * h / 3

def extra(rows):
    out = []
    for model, upto, tol, label in [
        ("curve_down", 10.0, 5e-3, "적분(1h 격자, 11점)"),
        ("grid_fine", 10.0, 5e-5, "적분(0.1h 격자, 101점)"),
    ]:
        pts = [(t, v[0]) for _, t, v in rows[model] if t <= upto + 1e-9]
        val = simpson(pts)
        out.append((f"첫 10h 기대 가동시간 {label}", f"{val:.6f}h / 기준 3.577447h",
                    abs(val - 3.577447) < tol))
    return out

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="10회차 — 과도해석과 누적 보상", extra_check=extra))
