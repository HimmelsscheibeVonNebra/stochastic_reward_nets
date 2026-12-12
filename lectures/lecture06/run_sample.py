#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""6회차 샘플 패키지 실행기 — SPN에서 CTMC로.
timed+즉시 분기 모델과 유효 전이율(λ/4, 3λ/4) 직결 모델의 과도가
수치적으로 같음을 자동 대조한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

TOL = 1e-9   # 두 해법은 CTMC가 같으면 이 이내로 일치
CHECKS = []
for t, v in [(1.0, 0.158030135), (2.0, 0.216166169), (5.0, 0.248315485), (10.0, 0.249988589)]:
    CHECKS += [
     dict(model="branch_vs_direct", time=t, col=0, ref=v, tol=TOL, desc=f"분기 모델   t={t:g} P(A)"),
     dict(model="branch_vs_direct", time=t, col=1, ref=v, tol=TOL, desc=f"직결 모델   t={t:g} P(A) — 일치 검증"),
    ]

MODELS = ["branch_vs_direct"]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="6회차 — SPN에서 CTMC로"))
