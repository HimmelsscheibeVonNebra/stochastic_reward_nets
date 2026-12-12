#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""8회차 샘플 패키지 실행기 — SRN과 보상.
2장비 1인력 모델에서 보상 지표 P{#Up>0}와 E{#Up}를 실행하고
π 표와의 곱셈 검산 값과 대조한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["rewards2"]
CHECKS = [
 dict(model="rewards2", time=0.0, col=0, ref=0.983606550, tol=5e-7, desc="P{#Up>0} = π2+π1 (보상 0,1,1)"),
 dict(model="rewards2", time=0.0, col=1, ref=1.803278674, tol=5e-7, desc="E{#Up} = 2π2+1π1 (보상 0,1,2)"),
 dict(model="rewards2", time=0.0, col=2, ref=0.819672125, tol=5e-7, desc="π(#Up=2)"),
 dict(model="rewards2", time=0.0, col=3, ref=0.163934425, tol=5e-7, desc="π(#Up=1)"),
 dict(model="rewards2", time=0.0, col=4, ref=0.016393450, tol=5e-7, desc="π(#Up=0)"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="8회차 — SRN과 보상"))
