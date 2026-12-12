#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""11회차 샘플 패키지 실행기 — 흡수와 최초 도달.
수리 없는 모델의 생존확률 exp(-λt)과 수리 있는 모델의 시점 가용도를
나란히 실행·대조한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["norep_up", "norep_curve", "rep_up"]
CHECKS = [
 dict(model="norep_up", time=100.0, col=0, ref=0.367879572, desc="생존 e^(-0.01·100) = e^(-1)"),
 dict(model="norep_up", time=200.0, col=0, ref=0.135335027, desc="생존 e^(-2)"),
 dict(model="norep_up", time=400.0, col=0, ref=0.018315149, desc="생존 e^(-4)"),
 dict(model="norep_curve", time=300.0, col=0, ref=0.049786652, desc="곡선 t=300h e^(-3)"),
 dict(model="rep_up", time=400.0, col=0, ref=0.909091003, desc="수리 있음 — 10/11 수렴 (대조)"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="11회차 — 흡수와 최초 도달"))
