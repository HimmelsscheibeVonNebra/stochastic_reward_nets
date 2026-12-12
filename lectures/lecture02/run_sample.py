#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2회차 샘플 패키지 실행기 — 시간 전이와 발화 경쟁.
두 timed 전이(delay 100h/50h)가 같은 place에서 경쟁해 서로 다른 흡수 상태로 가는
모델을 실행하고, 첫 발화 확률 1/3·2/3로의 접근을 자동 대조한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["race", "race_curve", "race25"]
CHECKS = [
 dict(model="race", time=10.0,  col=0, ref=0.086393881, desc="t=10h  P(Down1)"),
 dict(model="race", time=10.0,  col=1, ref=0.172787810, desc="t=10h  P(Down2)"),
 dict(model="race", time=200.0, col=0, ref=0.332506348, desc="t=200h P(Down1)→1/3"),
 dict(model="race", time=200.0, col=1, ref=0.665015063, desc="t=200h P(Down2)→2/3"),
 dict(model="race", time=500.0, col=0, ref=0.333331098, desc="t=500h P(Down1)≈1/3"),
 dict(model="race", time=500.0, col=1, ref=0.666668738, desc="t=500h P(Down2)≈2/3"),
 dict(model="race_curve", time=50.0, col=0, ref=0.258956423, desc="곡선 t=50h P(Down1)"),
 dict(model="race25", time=200.0, col=0, ref=0.199989763, desc="delay 50→25: P(Down1)→1/5"),
 dict(model="race25", time=200.0, col=1, ref=0.799964936, desc="delay 50→25: P(Down2)→4/5"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="2회차 — 시간 전이와 발화 경쟁"))
