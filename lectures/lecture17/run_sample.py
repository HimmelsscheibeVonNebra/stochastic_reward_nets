#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""17회차 샘플 패키지 실행기 — 종합 예제 ① 공유 수리.
수리 인력 1/2/3명의 가용도·평균 작동 대수를 실행해 한계 효과를 실증한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["shared2_r1", "shared2_r2", "shared2_r3"]

def extra(rows):
    r2 = rows["shared2_r2"][0][2]
    r3 = rows["shared2_r3"][0][2]
    same = all(abs(a-b) < 1e-12 for a, b in zip(r2, r3))
    return [("인력 3명 vs 2명 — 모든 지표 동일(3번째는 유휴)",
             f"r2 {r2[0]:.9f} / r3 {r3[0]:.9f}", same)]

CHECKS = [
 dict(model="shared2_r1", time=0.0, col=0, ref=0.983606550, tol=5e-7, desc="인력 1 — 가용도"),
 dict(model="shared2_r2", time=0.0, col=0, ref=0.991735533, tol=5e-7, desc="인력 2 — 가용도"),
 dict(model="shared2_r3", time=0.0, col=0, ref=0.991735533, tol=5e-7, desc="인력 3 — 가용도(2와 동일)"),
 dict(model="shared2_r3", time=0.0, col=1, ref=1.818181811, tol=5e-7, desc="인력 3 — 평균 작동 대수(2와 동일)"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="17회차 — 종합 예제 ① 공유 수리", extra_check=extra))
