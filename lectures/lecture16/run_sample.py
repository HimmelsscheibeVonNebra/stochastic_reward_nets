#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""16회차 샘플 패키지 실행기 — 민감도와 오류 진단.
용량 k=1/2/3, 서비스 지연 1→0.5, 그리고 free=0 오류 모델을 비교한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["mm11", "mm12", "mm13", "mm12_s05", "mm12_broken"]
CHECKS = [
 dict(model="mm12", time=0.0, col=0, ref=0.262295064, tol=5e-8, desc="기준 k=2 만원"),
 dict(model="mm13", time=0.0, col=0, ref=0.173441697, tol=5e-8, desc="k=3 만원 — 개선"),
 dict(model="mm12_s05", time=0.0, col=0, ref=0.102564094, tol=5e-8, desc="서비스 2배 빠름 — 개선"),
 dict(model="mm12_broken", time=0.0, col=2, ref=0.0, desc="free=0 오류 — 처리율 0 (전부 차단)"),
 dict(model="mm13", time=0.0, col=2, ref=0.661246589, tol=5e-8, desc="k=3 처리율"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="16회차 — 민감도와 오류 진단"))
