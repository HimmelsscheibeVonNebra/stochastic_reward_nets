#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""9회차 샘플 패키지 실행기 — 정상상태 보상으로 설계 비교.
수리 인력 1명과 2명 모델의 가용도·평균 작동 대수를 실행해
0.983607→0.991736, 1.803279→1.818182 개선을 자동 대조한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["shared2_r1", "shared2_r2"]
CHECKS = [
 dict(model="shared2_r1", time=0.0, col=0, ref=0.983606550, tol=5e-7, desc="인력 1 — 한 대 이상 작동"),
 dict(model="shared2_r1", time=0.0, col=1, ref=1.803278674, tol=5e-7, desc="인력 1 — 평균 작동 대수"),
 dict(model="shared2_r2", time=0.0, col=0, ref=0.991735533, tol=5e-7, desc="인력 2 — 한 대 이상 작동"),
 dict(model="shared2_r2", time=0.0, col=1, ref=1.818181811, tol=5e-7, desc="인력 2 — 평균 작동 대수"),
 dict(model="shared2_r2", time=0.0, col=4, ref=0.008264467, tol=5e-7, desc="인력 2 — π(전원 고장) 반감"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="9회차 — 정상상태 보상으로 설계 비교"))
