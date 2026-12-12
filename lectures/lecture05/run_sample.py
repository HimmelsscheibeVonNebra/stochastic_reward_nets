#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""5회차 샘플 패키지 실행기 — 도달 가능 marking과 불변량.
정상 모델과 '인력 미반환' 오류 모델의 정상상태·과도를 비교한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["shared2", "shared2_broken", "broken_curve"]
CHECKS = [
 dict(model="shared2", time=0.0, col=0, ref=0.983606550, tol=5e-7, desc="정상 모델 P{#Up>0}"),
 dict(model="shared2", time=0.0, col=1, ref=1.803278674, tol=5e-7, desc="정상 모델 E{#Up}"),
 dict(model="shared2_broken", time=0.0, col=0, ref=0.0, desc="오류 모델 최종 P{#Up>0}=0 (흡수)"),
 dict(model="shared2_broken", time=0.0, col=1, ref=0.0, desc="오류 모델 최종 E{#Up}=0"),
 dict(model="broken_curve", time=100.0, col=0, ref=0.812275583, desc="오류 모델 t=100h"),
 dict(model="broken_curve", time=1000.0, col=0, ref=0.000190586, tol=5e-8, desc="오류 모델 t=1000h → 0"),
 dict(model="broken_curve", time=2000.0, col=0, ref=0.0, desc="오류 모델 t=2000h = 0"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="5회차 — 도달 가능 marking과 불변량"))
