#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14회차 샘플 패키지 실행기 — 평균이 같은 지수·Erlang 수리.
평균 10h 지수 1단계 vs 평균 5h 지수 2단계(Erlang-2)의 완료확률 CDF를
같은 시점에서 비교한다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import run_mercury as RM

MODELS = ["exp_repair", "erlang2_repair"]
CHECKS = [
 dict(model="exp_repair", time=5.0,  col=0, ref=0.393469307, desc="지수 t=5h"),
 dict(model="erlang2_repair", time=5.0,  col=0, ref=0.264241094, desc="Erlang2 t=5h (역전: 지수가 빠름)"),
 dict(model="exp_repair", time=10.0, col=0, ref=0.632120531, desc="지수 t=10h"),
 dict(model="erlang2_repair", time=10.0, col=0, ref=0.593994153, desc="Erlang2 t=10h"),
 dict(model="exp_repair", time=20.0, col=0, ref=0.864664732, desc="지수 t=20h"),
 dict(model="erlang2_repair", time=20.0, col=0, ref=0.908421866, desc="Erlang2 t=20h (역전: Erlang이 빠름)"),
 dict(model="exp_repair", time=40.0, col=0, ref=0.981684404, desc="지수 t=40h 수렴"),
 dict(model="erlang2_repair", time=40.0, col=0, ref=0.996980915, desc="Erlang2 t=40h 수렴"),
]

if __name__ == "__main__":
    sys.exit(RM.main(os.path.dirname(os.path.abspath(__file__)), MODELS, CHECKS,
                     title="14회차 — 평균이 같은 지수·Erlang 수리"))
