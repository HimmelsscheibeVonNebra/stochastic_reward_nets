#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""4회차 샘플 패키지 실행기 — 공유 자원과 동시성.
장비 2대·수리 인력 1명 모델(InfiniteServer)의 정상상태와 과도 곡선,
inhibitor arc 예제 2종을 자동 대조한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["shared2", "shared2_curve", "inhibit_ok", "inhibit_blocked"]
CHECKS = [
 dict(model="shared2", time=0.0, col=0, ref=0.983606550, tol=5e-7, desc="한 대 이상 작동 P{#Up>0}"),
 dict(model="shared2", time=0.0, col=1, ref=1.803278674, tol=5e-7, desc="평균 작동 대수 E{#Up}"),
 dict(model="shared2", time=0.0, col=2, ref=0.819672125, tol=5e-7, desc="π(#Up=2)"),
 dict(model="shared2", time=0.0, col=3, ref=0.163934425, tol=5e-7, desc="π(#Up=1)"),
 dict(model="shared2", time=0.0, col=4, ref=0.016393450, tol=5e-7, desc="π(#Up=0)"),
 dict(model="shared2_curve", time=60.0, col=0, ref=0.983862457, desc="과도 t=60h 가용도"),
 dict(model="inhibit_ok", time=5.0, col=0, ref=0.496631029, desc="inhibitor 해제 — 갈림길 50/50 P(A)"),
 dict(model="inhibit_ok", time=5.0, col=1, ref=0.496631029, desc="inhibitor 해제 — P(B)"),
 dict(model="inhibit_blocked", time=5.0, col=0, ref=0.0, desc="inhibitor 작동 — GoA 차단 P(A)=0"),
 dict(model="inhibit_blocked", time=5.0, col=1, ref=0.993262058, desc="inhibitor 작동 — P(B) 독식"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="4회차 — 공유 자원과 동시성"))
