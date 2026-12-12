#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""15회차 샘플 패키지 실행기 — 유한 용량 대기열 M/M/1/1과 M/M/1/2.
도착률 0.8/h, 서비스율 1/h. 만원 확률·평균 고객 수·처리율(=P{#buffer>0}·μ)을 실행한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["mm11", "mm12"]
CHECKS = [
 dict(model="mm11", time=0.0, col=0, ref=0.444444444, tol=5e-8, desc="M/M/1/1 차단확률 ρ/(1+ρ)"),
 dict(model="mm11", time=0.0, col=1, ref=0.444444444, tol=5e-8, desc="M/M/1/1 평균 고객"),
 dict(model="mm12", time=0.0, col=0, ref=0.262295064, tol=5e-8, desc="M/M/1/2 만원 확률 0.262295"),
 dict(model="mm12", time=0.0, col=1, ref=0.852458988, tol=5e-8, desc="M/M/1/2 평균 고객 0.852459"),
 dict(model="mm12", time=0.0, col=2, ref=0.590163924, tol=5e-8, desc="M/M/1/2 가동률 → 처리율 0.590164"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="15회차 — 유한 용량 대기열"))
