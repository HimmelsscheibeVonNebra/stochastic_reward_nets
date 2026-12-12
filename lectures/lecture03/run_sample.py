#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""3회차 샘플 패키지 실행기 — 즉시 전이의 가중치와 우선순위.
같은 우선순위에서 가중치 1:1 / 1:3, 우선순위를 높인 변형을 실행해
분기 확률 1/2·1/2, 1/4·3/4, 우선순위 독식을 자동 대조한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["branch_weight", "branch_equal", "branch_priority"]
CHECKS = [
 dict(model="branch_weight", time=5.0, col=0, ref=0.248315485, desc="가중치 1:3, t=5  P(A)"),
 dict(model="branch_weight", time=5.0, col=1, ref=0.744946573, desc="가중치 1:3, t=5  P(B)"),
 dict(model="branch_weight", time=20.0, col=0, ref=0.249999875, desc="가중치 1:3, t=20 P(A)→1/4"),
 dict(model="branch_weight", time=20.0, col=1, ref=0.750000124, desc="가중치 1:3, t=20 P(B)→3/4"),
 dict(model="branch_equal", time=20.0, col=0, ref=0.499999999, desc="가중치 1:1, t=20 P(A)→1/2"),
 dict(model="branch_equal", time=20.0, col=1, ref=0.499999999, desc="가중치 1:1, t=20 P(B)→1/2"),
 dict(model="branch_priority", time=5.0, col=0, ref=0.0, desc="priority 2, t=5  P(A)=0"),
 dict(model="branch_priority", time=5.0, col=1, ref=0.993262058, desc="priority 2, t=5  P(B) 독식"),
 dict(model="branch_priority", time=20.0, col=1, ref=0.999999999, desc="priority 2, t=20 P(B)→1"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="3회차 — 즉시 전이의 가중치와 우선순위"))
