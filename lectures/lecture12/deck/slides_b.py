# -*- coding: utf-8 -*-
"""12회차 슬라이드 26–50번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXACT = 0.367880
MC = [(100, 0.4300, 0.3373, 0.5278, 0.1905),
      (1000, 0.3610, 0.3318, 0.3912, 0.0594),
      (10000, 0.3673, 0.3579, 0.3768, 0.0189)]

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "참값 화면 — Transient Analysis", "Mercury 수치해석 쪽만 재방문합니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 0.7, 2.05, 6.6, 4.5)
    tx(s, 0.7, 6.6, 6.6, 0.3, "Transient Analysis 창 (매뉴얼 Figure 94) — Uniformization 수치해석",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.6, 2.15, 5.25, 3.4, [
        ("오늘 이 창의 역할", "참값 0.367880을 주는 계산 — 11회차와 같은 Uniformization"),
        ("쓰지 않는 이웃", "GUI의 Transient Simulator는 이 패키지에서 사용 안 함(7장) — 검증 관례를 만족할 수 없음"),
        ("대신 우리는", "같은 시행을 Python으로 직접 짜서 눈으로 검증(23–24장)"),
        ("계산의 성격", "수치해석=결정론적, 시뮬레이션=통계적 — 두 계의 결과를 한 표에 놓습니다"),
    ], size=13, gap=11)
    note(s, "7장 결정의 화면 버전. '왜 안 쓰는지'를 또 한 번 말해두면 13회차 stationarySimulation 논의가 자연스러움.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "자동 대조 — 실행기의 판정", "참값 ∈ CI 를 코드가 검사합니다")
    code_block(s, 0.55, 2.05, 7.3, 3.2, [
        [("def extra(rows):", "E8EDF2")],
        [("    exact = ...  # Mercury 수치해석 t=100h 값", "8FA8BC")],
        [("    for n in (100, 1000, 10000):", "E8EDF2")],
        [("        k = sum(1 for _ in range(n)", "E8EDF2")],
        [("                if rng.expovariate(LAM) > T)", "E8EDF2")],
        [("        lo, hi = wilson(k, n)", "E8EDF2")],
        [("        ok = lo <= exact <= hi", "7FD1A8")],
        [("        # ok=True → PASS, False → FAIL", "8FA8BC")],
    ], size=11.5, title="run_sample.py 발췌 ③ — 포함 판정")
    bullets(s, 8.15, 2.2, 4.7, 3.3, [
        ("판정 한 줄", "lo ≤ exact ≤ hi — 기준값 대조의 시뮬레이션 버전"),
        ("FAIL의 의미", "틀렸다는 뜻이 아님 — 95% 방법의 5% 실패일 수 있음(9장)"),
        ("오늘 결과", "3개 구간 모두 PASS — 30장에서 확인"),
        ("누가 판단하나", "사람이 맥락을, 코드는 산수를 — 역할 분담"),
    ], size=12.5, gap=10)
    tx(s, 0.55, 5.5, 12.2, 0.8,
       "'기준값과 대조한다'는 검증 관례가 시뮬레이션에도 그대로 적용됩니다 — 기준이 참값으로 바뀌었을 뿐입니다.",
       size=13, color=MUTED)
    note(s, "PASS/FAIL 문구의 해석 오조심: FAIL이 곧 버그는 아님. 반복 관점은 42–44장.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "관찰 계획", "실행하면서 볼 네 가지")
    rows = [
        ["#", "관찰", "어디서", "예상(18장)"],
        ["1", "참값 확인", "Mercury t=100h 행", "0.367880"],
        ["2", "N별 추정 p̂", "MC 3종", "N=100은 ±0.05 흔들림"],
        ["3", "CI 폭 감소", "폭 열", "100배마다 1/10"],
        ["4", "참값 포함", "PASS/FAIL", "3개 모두 포함 기대 — 우연일 수도"],
    ]
    tbl(s, 0.55, 2.0, 8.15, rows, col_w=[0.4,2.2,2.6,3.0], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 9.0, 2.0, 3.8, 3.4, fill=ATINT, round_=0.05)
    tx(s, 9.25, 2.25, 3.3, 0.4, "주의 — 예상 4번", size=13.5, bold=True, color=AMBER)
    tx(s, 9.25, 2.7, 3.35, 2.5,
       "'3개 모두 포함'은 95%짜리 주사위를\n3번 굴려 모두 성공하는 것과\n비슷합니다(약 86%).\n\n"
       "실행 전에는 '대부분 포함'\n수준으로만 예상합니다 —\n단정은 통계의 몫이 아닙니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.4, 8.15, 0.8,
       "0.95³ = 0.857 — '모두 포함' 확률의 대략. 이 계산이 왜 가능한지는 44장(커버리지)에서.",
       size=13, bold=True, color=INK)
    note(s, "독립 3구간의 동시 포함 확률 ≈ 0.95³=0.86 — 이미 커버리지 개념을 슬쩍 심는 장.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "실행 전 정리", "여기까지 만든 것")
    rows = [
        ["구성", "설정", "비고"],
        ["참값 모델", "surv_ref.mry (λ=0.01, t=100h)", "11회차 재사용"],
        ["시뮬레이션", "지수 표본 N개 → 생존 판정 → p̂", "시드 20261108"],
        ["CI", "Wilson 95%, z=1.96", "코드·공식·손계산 대응"],
        ["자동 대조", "참값 ∈ CI → PASS/FAIL", "실행기 내장"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.5,4.0,2.4], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.0, 7.9, 0.8,
       "이제 실행합니다 — 결과를 읽고, 예측(18장)과 겨누고, √N 법칙을 검증합니다.",
       size=14, bold=True, color=INK)
    stat(s, 8.8, 2.3, 4.0, "0.367880", "참값 — 시뮬레이션이 맞혀야 할 숫자", color=AMBER, size=30, lsize=13)
    note(s, "약 100분 경과. 실행·해석 40분 + 비교·마무리.")

# ---------- F. 실행과 결과 ----------
def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "F", "실행 출력 — 전문", "python3 run_sample.py 의 실제 결과")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.0, 8.6, 4.5, [
        [("12회차 — 과도 시뮬레이션과 신뢰구간 — 검증 결과", "7FD1A8")],
        [("  PASS  참값 P(생존, t=100h) = e^(-1):", "E8EDF2")],
        [("        실행 0.367879572 / 기준 0.367879572 (오차 5.55e-17)", "E8EDF2")],
        [("  PASS  참값(수치해석) t=100h: 0.367880", "E8EDF2")],
        [("  PASS  MC N=100: 추정 0.4300  CI[0.3373,0.5278]: 포함 (폭 0.1905)", "E8EDF2")],
        [("  PASS  MC N=1000: 추정 0.3610  CI[0.3318,0.3912]: 포함 (폭 0.0594)", "E8EDF2")],
        [("  PASS  MC N=10000: 추정 0.3673  CI[0.3579,0.3768]: 포함 (폭 0.0189)", "E8EDF2")],
        [("전체 통과 — 원본 기록: .../lectures/lecture12/results", "7FD1A8")],
    ], size=11, title="실행기 출력(시드 20261108, 2026-11-08 실행)")
    bullets(s, 9.5, 2.15, 3.3, 4.2, [
        ("첫 두 줄", "Mercury 수치해석 — e^(−1) 기준과 1e-16 수준 일치"),
        ("세 줄", "몬테카를로 N 3종 — 추정·CI·포함·폭"),
        ("전부 PASS", "세 구간 모두 참값 포함"),
        ("재현", "같은 시드면 같은 출력 — 직접 실행 확인"),
    ], size=12.5, gap=10)
    note(s, "이 출력 자체가 오늘의 '결과 파일'. 폭 소수 넷째 자리까지 원본 그대로 인용(2회차 자릿수 관례).")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "F", "결과 표 — N별 추정과 구간", "18장 예측과 겨눕니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["실행", "추정 p̂", "95% CI", "폭", "참값(0.367880) 포함"]]
    for n, p, lo, hi, wd in MC:
        rows.append([f"N={n:,}", f"{p:.4f}", f"[{lo:.4f}, {hi:.4f}]", f"{wd:.4f}", "포함"])
    rows.append(["수치해석", "0.367880", "—", "—", "참값 (기준)"])
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[1.6,1.7,3.0,1.5,4.4], size=13, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 4.85, 12.0, 1.7, [
        ("예측 회수 ①", "N 100배 → 폭 1/10 : 0.1905 → 0.0189 — 예상대로 (18장 Q1)"),
        ("예측 회수 ②", "N=100의 p̂=0.4300, 편차 +0.062 — '±2σ(±0.10) 안' 예상 적중 (18장 Q2, 34장)"),
        ("추정의 행방", "N=1000은 0.3610으로 참값보다 아래 — 그래도 CI가 덮습니다"),
    ], size=13.5, gap=8)
    footer(s, "값은 30장 출력 원본 — 시드 20261108 실행. 시드를 바꾸면 p̂·CI는 달라집니다(43장)")
    note(s, "예측→확인 사이클 완성 장. 'N=1000이 N=100보다 참값에서 멀다'는 반직관 관찰 — 오차는 확률적이라 단계별 단축이 아니라 통계적 감소임을 짚기.")

def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "F", "CI 폭 vs N — 막대로 보기", "폭이 √10씩 쪼그라듭니다")
    chip(s, 0.55, 1.62, "실행값")
    # 수동 막대: 폭 0.1905/0.0594/0.0189 → 높이 3.0/0.94/0.30
    base_y = 5.9
    for i, (n, p, lo, hi, wd) in enumerate(MC):
        x = 1.5 + i*3.9
        h = wd / 0.1905 * 3.0
        rect(s, x, base_y - h, 2.3, h, fill=PRIMARY if i == 0 else (PRIMARY if i == 1 else PRIMARY),
             line=None, round_=0.03)
        tx(s, x - 0.2, base_y - h - 0.42, 2.7, 0.35, f"{wd:.4f}", size=15, bold=True,
           color=INK, align=PP_ALIGN.CENTER)
        tx(s, x - 0.2, base_y + 0.1, 2.7, 0.3, f"N={n:,}", size=13, bold=True,
           color=MUTED, align=PP_ALIGN.CENTER)
    line(s, 1.1, base_y, 12.7, base_y, color=LINE, w=1.6)
    # √10 주석
    arrow(s, 5.05, 3.3, 4.15, 3.55, color=AMBER, w=1.8)
    tx(s, 3.7, 2.75, 3.0, 0.5, "÷ √10 ≈ ÷3.16", size=12.5, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    arrow(s, 8.95, 4.6, 8.05, 4.75, color=AMBER, w=1.8)
    tx(s, 7.6, 4.1, 3.0, 0.5, "÷ √10 ≈ ÷3.16", size=12.5, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 6.45, 12.2, 0.5,
       "0.1905 → 0.0594 → 0.0189 — 자릿수 하나(10배 정밀)에 표본 100배, 시간도 100배 듭니다.",
       size=13.5, bold=True, color=INK)
    note(s, "막대 높이=폭(같은 축). '돈으로 정밀도를 산다' 시각화 — 10장·36장과 대응.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "F", "'구간이 참값을 덮는다' — 도식", "세 구간과 참값 선을 같은 축에")
    chip(s, 0.55, 1.62, "실행값")
    x0, x1 = 1.3, 12.5
    v0, v1 = 0.30, 0.55
    def vx(v): return x0 + (v - v0) / (v1 - v0) * (x1 - x0)
    # 축과 눈금
    line(s, x0, 5.5, x1, 5.5, color=LINE, w=1.6)
    for tv in (0.30, 0.35, 0.40, 0.45, 0.50, 0.55):
        line(s, vx(tv), 5.5, vx(tv), 5.62, color=LINE, w=1.2)
        tx(s, vx(tv) - 0.35, 5.66, 0.7, 0.26, f"{tv:.2f}", size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    # 참값 선
    line(s, vx(EXACT), 2.2, vx(EXACT), 5.5, color=AMBER, w=2.6)
    tx(s, vx(EXACT) - 1.1, 5.9, 2.2, 0.3, "참값 0.367880", size=12, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    for i, (n, p, lo, hi, wd) in enumerate(MC):
        y = 2.5 + i * 0.95
        rect(s, vx(lo), y, vx(hi) - vx(lo), 0.3, fill=GTINT, line=RGBColor(0x14,0x6A,0x3A), lw=1.4, round_=0.5)
        circle(s, vx(p), y + 0.15, 0.16, fill=PRIMARY, line=None)
        tx(s, 0.4, y + 0.02, 0.9, 0.3, f"N={n:,}", size=11.5, bold=True, color=INK, align=PP_ALIGN.RIGHT)
        tx(s, vx(hi) + 0.08, y + 0.02, 1.2, 0.3, f"p̂={p:.4f}", size=10.5, color=MUTED)
    tx(s, 0.55, 6.5, 12.2, 0.5,
       "점은 추정 p̂, 막대는 95% 구간 — 세 구간 모두 참값 선(주황)을 지나갑니다. N=10000의 구간이 가장 얇습니다.",
       size=13.5, bold=True, color=INK)
    note(s, "표지 모티프의 완성형. 'p̂은 참값 오른쪽에 있어도 구간이 왼쪽으로 뻗어 덮는다' — N=100 사례로 설명.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "F", "N=100 해석 — 큰 흔들림", "0.4300은 잘못된 것이 아니라 정상입니다")
    steps_calc(s, 0.55, 2.15, 6.1, [
        ("실측", "p̂ = 0.4300 (k=43/100)"),
        ("편차", "0.4300 − 0.3679 = +0.0621"),
        ("표준편차", "σ = √(p(1−p)/N) ≈ 0.048"),
        ("위치", "+0.062 ≈ +1.3σ\n'큰 편이지만 이상치는 아님'"),
    ], gap=1.02)
    rect(s, 7.0, 2.15, 5.85, 2.4, fill=ATINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "읽는 법", size=14.5, bold=True, color=AMBER)
    tx(s, 7.3, 2.85, 5.3, 1.6,
       "N=100의 표준편차가 0.048이라는 건\np̂이 대개 [0.27, 0.47] 사이에 놓인다는 뜻.\n"
       "0.43은 그 안의 평범한 뽑기 결과입니다 —\n버그 의심보다 먼저 할 일은 σ 계산입니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 6.15, 12.2, 0.9,
       "실무 교훈 — 시뮬레이션 값이 기대와 다를 때 '코드 버그'와 '표본 잡음'을 구분하는 첫 도구가 σ=√(p(1−p)/N)입니다.\n"
       "N=100은 '느낌 보기'에만 쓰고, 숫자를 보고할 때는 최소 N=1000부터 — 오늘 실측이 그 근거입니다.",
       size=13, color=MUTED, leading=1.35)
    footer(s, "16장 손계산(±0.05 감각)과 동일한 계산 — 예측이 적중했음을 확인")
    note(s, "'버그 vs 잡음' 진단 프레임이 이 장의 실무 수확. 2σ 밖이면 코드 점검 시작이라는 가이드라인 제시.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "F", "N=1000·10000 해석 — 수렴", "추정이 참값에 다가가고 구간이 조여듭니다")
    rows = [
        ["N", "p̂", "편차", "σ=√(p(1−p)/N)", "편차/σ"],
        ["1,000", "0.3610", "−0.0069", "0.0153", "−0.45σ"],
        ["10,000", "0.3673", "−0.0006", "0.0048", "−0.12σ"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.2,1.4,1.4,2.0,1.6], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.1, 7.5, 2.0, [
        ("N=1000", "0.3610 — N=100보다 참값에 가깝지만 여전히 아래로 — 방향에는 규칙 없음"),
        ("N=10000", "0.3673 — 편차 6×10⁻⁴ — 다만 보장되는 것은 구간 ±0.009까지"),
        ("σ도 줄어듦", "σ가 0.048→0.0153→0.0048 — 편차와 σ가 같은 속도로 감소(√N)"),
    ], size=13, gap=9)
    rect(s, 8.4, 2.0, 4.4, 4.1, fill=GTINT, round_=0.05)
    tx(s, 8.65, 2.25, 3.9, 0.4, "관찰", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.65, 2.7, 3.95, 3.2,
       "편차/σ가 늘 1σ 안 —\nσ로 보면 세 실행 모두\n'평범한 뽑기'입니다.\n\n"
       "N을 늘리는 것은\np̂을 운에서 빼내는 일이\n아니라, 자(σ)를 줄이고\n뽑기 범위를 좁히는 일.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "'편차/σ' 열이 오늘의 정량 요약 — 세 실행 모두 정상 범위. σ 값들은 p=0.3679 기준 계산.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "F", "√N 법칙 검산", "폭의 비율이 1/√10 에 가깝습니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["단계", "폭 실측", "예측 (이전 폭 ÷ √10)", "오차"],
        ["N 100 → 1,000", "0.0594", "0.1905/3.162 = 0.0602", "+0.0008"],
        ["N 1,000 → 10,000", "0.0189", "0.0594/3.162 = 0.0188", "−0.0001"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.6,1.6,3.6,1.6], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 3.9, 12.2, 0.5,
       "확인 — 폭은 표본 10배마다 약 1/3.16로 줄어듭니다. 예측과 실측의 차이는 왜 0이 아닐까요?",
       size=14.5, bold=True, color=INK)
    bullets(s, 0.62, 4.6, 12.0, 1.7, [
        ("폭의 재료", "CI 폭은 p̂과 N으로 만들어짐 — p̂이 실행마다 다르므로 폭도 조금씩 다름"),
        ("√N은 경향", "정확한 법칙은 '오차의 크기 차원' — 실측 폭은 그 주위의 표본값"),
        ("결론", "√N 감소가 관찰되었다 — 자릿수당 100배 비용 구조가 오늘 데이터로 확정"),
    ], size=13, gap=8)
    note(s, "'예측≠정확히 일치'의 이유를 설명하는 것이 심화 포인트 — 폭도 통계량이다. 10장 예고의 회수.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "F", "왜 전부 포함인가", "3/3 성공은 좋은 소식이고, 우연이 섞여 있습니다")
    rect(s, 0.55, 1.9, 6.0, 2.4, fill=GTINT, round_=0.06)
    tx(s, 0.85, 2.12, 5.5, 0.4, "관찰", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 0.85, 2.6, 5.5, 1.6,
       "세 구간이 모두 참값을 덮었습니다(PASS 3개).\n"
       "각각 95%짜리 시도였으므로 '셋 다 성공'은\n"
       "약 0.95³ ≈ 86%의 사건 — 드문 일은 아닙니다.",
       size=13.5, color=TEXT, leading=1.4)
    rect(s, 6.85, 1.9, 5.95, 2.4, fill=ATINT, round_=0.06)
    tx(s, 7.15, 2.12, 5.4, 0.4, "반대 사례도 정상", size=14.5, bold=True, color=AMBER)
    tx(s, 7.15, 2.6, 5.4, 1.6,
       "시드를 바꾸면 가끔 구간이 참값을 빗나갑니다.\n"
       "그 5%의 실패는 방법의 설계 안에 있는 비용 —\n"
       "버그가 아니라 95%의 뜻 그 자체입니다(9장).",
       size=13.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.6, 12.2, 0.5,
       "'포함되었다'의 올바른 해석 — 이번 표본에서 구간이 참값을 덮었다(사실 확인).",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.25, 12.2, 1.0,
       "주의할 해석 — '참값이 구간 안에 있을 확률 95%'(✗). 참값은 상수, 구간도 이미 상수.\n"
       "95%는 방법의 장기 성적이고, 그 성적을 눈으로 보는 실험이 다음 구간(42장)입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "9장 정의의 실측 회수. 42장 반복 실험으로 '86%·95%'의 의미를 관찰로 전환.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "F", "기준값 대조표", "오늘 결과 검증 — 유도 vs 실행")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값", "실제 실행값", "절대 오차"],
        ["참값 (수치해석 t=100h)", "e^(−1) = 0.367879", "0.367880", "1.3×10⁻⁷ (정밀도)"],
        ["MC N=100 p̂", "— (통계량)", "0.4300 (+1.3σ)", "—"],
        ["MC N=1000 p̂", "—", "0.3610 (−0.45σ)", "—"],
        ["MC N=10000 p̂", "—",0.3673, "—"],
        ["폭 비 (100→10000)", "예상 1/10", "0.0189/0.1905 = 1/10.1", "—"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[3.2,2.8,3.4,1.8], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.4, 12.2, 0.9,
       "MC의 p̂은 기준값이 없는 값입니다 — 기준은 'σ 안'이라는 관찰과 '구간 포함'이라는 판정으로 대체합니다.\n"
       "이 구분(결정론 값 vs 통계량)을 표에 명시하는 것이 시뮬레이션 보고서의 형식입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'기준값 대조표' 양식의 시뮬레이션 버전 — 통계량 행의 '기준' 칸이 비는 이유를 설명.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "F", "시뮬레이션의 문법 — 정리", "질문 → 시행 → 비율 → 구간")
    steps = [("질문", "P(생존>100h)?\n참값 e^(−1)"),
             ("시행", "지수 표본 > 100h ?\n0/1 판정 (12장)"),
             ("비율", "p̂ = k/N\n± σ=√(p(1−p)/N)"),
             ("구간", "Wilson 95%\n포함 판정(27장)")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.75, 12.2, 0.5, "이 문법은 모델 바뀌어도 그대로 — 13회차(정상상태)·46장(일반화)에서 재등장합니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "오늘 추가된 검산 도구 — σ 계산으로 '버그 vs 잡음' 구분, √N으로 비용-정밀도 설계,\n"
       "포함 판정으로 방법 검증. 보고서에는 이 셋을 모두 남깁니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "4단계 카드=12회차의 골격. 13회차 시작 때 이 네 칸을 다시 그리며 들어감.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "F", "파일 위치와 기록", "오늘 남긴 기록의 목록")
    rows = [
        ["기록", "위치", "내용"],
        ["참값 모델", "models/surv_ref.mry", "11회차 구조 재사용"],
        ["실행기", "run_sample.py", "MC 3종 + 자동 대조"],
        ["Mercury 원본", "results/surv_ref_stdout.txt", "참값 6행(자릿수 보존)"],
        ["실행 로그", "results/execution.json", "명령·JAR 해시"],
        ["출력", "run_sample.py stdout", "PASS 5줄 — 30장 인용분"],
    ]
    tbl(s, 0.55, 1.95, 8.15, rows, col_w=[1.6,3.4,3.2], size=12, row_h=0.52, bold_col0=True)
    rect(s, 9.0, 1.95, 3.8, 2.5, fill=ATINT, round_=0.05)
    tx(s, 9.25, 2.2, 3.3, 0.4, "재현 열쇠", size=13.5, bold=True, color=AMBER)
    tx(s, 9.25, 2.65, 3.35, 1.6,
       "시드 20261108\nN = 100/1000/10000\nz = 1.96 (95%)\nλ = 0.01, T = 100h",
       size=12.5, color=TEXT, font=FM, leading=1.5)
    tx(s, 0.55, 5.4, 8.15, 0.9,
       "남은 질문 — '95%'를 눈으로 볼 수는 없을까? N=100짜리 실험을 100번 반복하면\n몇 개가 참값을 덮을까? 비교 구간에서 상상 실험으로 다룹니다.",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "재현 열쇠 네 가지=17장 관례의 구체화. 다음 구간은 개념 장(실제 100회 실행은 과제).")

# ---------- G. 비교·확장 ----------
def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "G", "95%를 눈으로 보려면", "N=100 실험을 100번 반복하면")
    tx(s, 0.55, 1.85, 12.2, 0.8,
       "생각 실험 — 시드를 100개 바꿔 N=100 실험을 100번 하면, 참값을 덮는 구간은\n몇 개일까? (정답은 '대략 95개' — 9장 정의의 실험 버전)",
       size=16, bold=True, color=INK, leading=1.35)
    # 개념 도식: 20개 짧은 구간 — 참값 선을 가로지르는(포함) 구간이 대부분
    # 값→x 단일 매핑: v∈[0.15,0.55] → x∈[1.2,12.3]. 참값 선과 구간이 같은 축 위에 놓여
    # lo ≤ 참값 ≤ hi 인 구간은 화면에서도 선을 실제로 가로지른다.
    def vx(v): return 1.2 + (v - 0.15) * 22.2
    ref_x = vx(0.3679)
    line(s, 0.9, 5.15, 12.6, 5.15, color=LINE, w=1.2)
    line(s, ref_x, 2.9, ref_x, 5.15, color=AMBER, w=2.4)
    tx(s, ref_x - 0.8, 5.2, 1.6, 0.3, "참값", size=11.5, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    import random as _r
    rng = _r.Random(7)
    cover = 0
    for i in range(20):
        p = 0.3679 + rng.gauss(0, 0.048)
        lo, hi = p - 0.095, p + 0.095
        ok = lo <= 0.3679 <= hi
        cover += ok
        y = 3.0 + i*0.105
        rect(s, vx(lo), y, vx(hi) - vx(lo), 0.07,
             fill=ACCENT if ok else RGBColor(0x9F,0xB4,0xC6), line=None)
    tx(s, 0.55, 5.6, 12.2, 0.8,
       f"도식은 개념 설명용 가상 20구간(포함 {cover}/20) — 실제 데이터가 아닙니다. 실제 확인은 시드 변형 코드(43장)로,\n"
       "수업에서는 실행 없이 구조 이해로 마무리합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "'개념 도식임'을 반드시 구두로 못박기(실행값 아님). 95/100의 의미가 20칸 스케치로 시각화.")

def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "G", "시드 변형 — 반복 실험 코드", "실행은 생략, 구조만 봅니다")
    code_block(s, 0.55, 2.05, 7.3, 3.6, [
        [("# run_sample.py의 extra() 변형 — 시드 100개", "8FA8BC")],
        [("def coverage():", "E8EDF2")],
        [("    hits = 0", "E8EDF2")],
        [("    for seed in range(1, 101):", "E8EDF2")],
        [("        rng = random.Random(seed)", "E8EDF2")],
        [("        k = sum(1 for _ in range(100)", "E8EDF2")],
        [("                if rng.expovariate(LAM) > T)", "E8EDF2")],
        [("        lo, hi = wilson(k, 100)", "E8EDF2")],
        [("        if lo <= EXACT <= hi: hits += 1", "7FD1A8")],
        [("    return hits  # ≈ 95 기대", "E8EDF2")],
    ], size=11, title="반복 실험 설계(과제용 변형)")
    bullets(s, 8.15, 2.2, 4.7, 3.5, [
        ("바뀌는 것", "시드뿐 — N=100, 모델, 판정, Wilson 모두 동일"),
        ("기대", "100개 구간 중 약 95개가 참값 포함(반드시 95는 아님)"),
        ("해석", "hits가 91~98쯤 나와도 정상 — 커버리지도 통계량"),
        ("이것이", "9장 '방법의 성질'을 관찰로 바꾸는 실험"),
    ], size=12.5, gap=10)
    footer(s, "수업에서는 실행 생략 — 과제로 실행하고 hits 분포를 보고하도록 권장(49장)")
    note(s, "변형 포인트가 'for seed' 하나뿐임을 보여주는 것이 목적. 커버리지 시뮬레이션의 골격.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "G", "커버리지 해석", "95%는 공정의 양품률입니다")
    rect(s, 0.55, 1.85, 6.0, 2.3, fill=TINT, round_=0.06)
    tx(s, 0.85, 2.08, 5.5, 0.4, "공장 비유", size=14.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 5.5, 1.5,
       "구간 하나 = 출하 제품 하나.\n공정(방법)은 95% 양품률.\n어떤 제품이 불량인지는\n출하 전(계산 후)에 알 수 없습니다.",
       size=13.5, color=TEXT, leading=1.4)
    rect(s, 6.85, 1.85, 5.95, 2.3, fill=GTINT, round_=0.06)
    tx(s, 7.15, 2.08, 5.4, 0.4, "그래서 하는 일", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.15, 2.55, 5.4, 1.5,
       "제품을 하나만 믿지 않습니다 —\n중요한 결정엔 표본을 늘리거나(N),\n반복해서 경향을 보고(42장),\n수치해석 참값과 교차 확인합니다.",
       size=13.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.5, 12.2, 0.5, "오늘의 3/3 포함은 '제품 세 개가 양품이었다'는 관찰 — 공정의 95%를 검증한 것은 아닙니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.15, 12.2, 1.0,
       "문장 세 개로 정리 —\n"
       "① 이 구간은 참값을 덮었다(관찰).   ② 이 방법은 100개 중 95개를 덮는다(성질).   ③ 95%의 주인은 방법이다(해석).",
       size=13, color=MUTED, leading=1.35)
    note(s, "9장·37장·41장의 종합. 세 문장 암기 과제로 내도 좋음.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "G", "수치해석 vs 시뮬레이션 — 언제 뭘 쓰나", "오늘 구조의 일반화")
    rows = [
        ["상황", "권장", "이유"],
        ["닫힌해·작은 CTMC", "수치해석 (Mercury)", "정확·빠름 — 오늘 참값처럼"],
        ["상태폭발 (장비 N대 등)", "시뮬레이션", "서로 다른 장비면 상태가 지수적으로 늘어 수치해가 어려움"],
        ["비마르코프 (14회차 위상형 등)", "둘 다 가능·시뮬레이션 유리", "지수 단계 조합은 CTMC로도 됨"],
        ["드문 사건 확률", "대책 필요", "N을 어마어마하게 — 분산 감축 기법은 심화"],
        ["검증 목적", "수치해석 = 기준", "시뮬레이션 결과의 상대 기준값(오늘 구조)"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[3.6,3.0,5.6], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "실무의 기본 자세 — '시뮬레이션 결과'와 '수치해석 참값'이 모두 있을 때는 대조하고,\n"
       "없을 때는 시뮬레이션끼리(N·시드를 바꿔)라도 자기 검증을 합니다. 혼자만 믿는 숫자는 없습니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "13회차(정상상태 시뮬레이션)로 이어지는 선택 기준표. '상태폭발' 예는 15회차 대기열·17회차 공유수리에서 구체화.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "G", "같은 문법, 다른 질문", "판정 규칙만 바꾸면 재사용됩니다")
    cards = [
        ("SLA 복구율", "시행 = 복구시간 표본 ≤ S ?\n→ F(S) 추정 (14회차 주제와 직결)", PRIMARY, TINT),
        ("대기열 손실 확률", "시행 = 고객 1명 입장 시 손실 ?\n→ 차단 확률 추정 (15회차)", ACCENT, GTINT),
        ("가동률 장기 평균", "시행 = 시간을 흘려보내 Up 체류 비율\n→ 13회차(오늘과 다른 시뮬레이션)", AMBER, ATINT),
    ]
    for i, (t, d, c, tint) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 2.0, 3.9, 2.4, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.25, 3.4, 0.4, t, size=15, bold=True, color=c)
        tx(s, x+0.25, 2.75, 3.45, 1.5, d, size=12.5, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.75, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.95, 11.7, 1.15,
       "공통 골격 — '확률적 시행을 정의하고, N번 돌리고, 비율과 구간을 보고한다.'\n"
       "모델이 CTMC가 아니어도(SPN 직접 시뮬레이션·실측 데이터 재표본) 이 문법은 그대로 살아남습니다 —\n"
       "그래서 시뮬레이션을 '마지막 만능 도구'라고 부릅니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "12회차 문법의 수명 예고. 13회차는 '시행=시간 비율'로 바뀐 변형임을 미리 알려 두면 연속성 생김.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "오늘 결과로 돌아보는 √N", "0.1905 → 0.0594 → 0.0189의 의미")
    rows = [
        ["실행", "폭", "참값 자릿수 확보", "비용"],
        ["N=100", "0.1905", "소수 첫째 자리도 불확실", "즉시"],
        ["N=1,000", "0.0594", "소수 첫째 자리", "초 단위"],
        ["N=10,000", "0.0189", "소수 둘째 자리 (±0.009)", "이 수업에서도 감당"],
        ["N=1,000,000", "0.0019 (예상)", "소수 셋째 자리", "자릿수당 100배 — 설계 필요"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.2,1.6,3.6,4.8], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.85, 12.2, 0.5,
       "필요한 자릿수에서 실행 규모를 거꾸로 설계하는 것이 시뮬레이션 실험 설계입니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.5, 12.2, 0.9,
       "예 — '0.37±0.01로 보고하고 싶다'면 폭 0.02 → N≈10,000부터.\n"
       "'±0.001'이 필요하면 N≈1,000,000 — 이럴 때 분산 감축(중요도 표본 등)을 고민합니다(심화).",
       size=13, color=MUTED, leading=1.35)
    note(s, "마지막 행 0.0019는 √N 외삽 예상(실측 아님)임을 구두 명시. '자릿수=비용' 설계 감각이 오늘의 실무 수확.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "정리 — 오늘의 골격", "참값을 두고 시뮬레이션을 검증합니다")
    steps = [("질문·시행", "생존>100h ?\n지수 표본 0/1"),
             ("추정", "p̂=k/N ± σ\nN=100·1k·10k"),
             ("구간", "Wilson 95%\n포함 판정 PASS"),
             ("법칙", "오차 ∝ 1/√N\n자릿수=100배 비용")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.75, 12.2, 0.5, "Mercury 수치해석=참값, Python 몬테카를로=시뮬레이션 — 이 대조 구조가 13회차에도 이어집니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "보고 관례 — 추정값+CI+N+시드+신뢰수준을 한 꾸러미로. '95%의 주인은 방법'이라는 문장도 함께.",
       size=13, color=MUTED, leading=1.3)
    note(s, "골격 카드=48장 요약표와 대응. 13회차 예고 질문: '정상상태는 시행으로 어떻게 재나?'")

# ---------- H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "H", "완성 기록 요약", "다음 회차에 이어질 개념들")
    rows = [
        ["구성", "이름", "설정", "비고"],
        ["참값 모델", "surv_ref.mry", "λ=0.01, t=100h", "11회차 재사용"],
        ["시뮬레이션", "run_sample.py", "지수 표본 N개·판정·비율", "시드 20261108"],
        ["CI", "wilson(k, n)", "z=1.96, 95%", "공식·코드 대응"],
        ["핵심 결과", "0.4300/0.3610/0.3673", "CI 폭 0.1905/0.0594/0.0189", "전부 참값 포함"],
        ["법칙", "오차 ∝ 1/√N", "폭 비 1/10.1 (100→10⁴)", "36장 검산"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.7,2.3,3.0,2.2], size=11.5, row_h=0.56, bold_col0=True)
    rect(s, 8.95, 1.9, 3.9, 2.5, fill=TINT, round_=0.05)
    tx(s, 9.2, 2.12, 3.4, 0.4, "한 줄 결론", size=13.5, bold=True, color=PRIMARY)
    tx(s, 9.2, 2.55, 3.45, 1.7,
       "시뮬레이션은 참값을 모를 때의 도구이고,\n그 결과는 언제나\n'추정 ± 구간 (+N, 시드)'입니다.",
       size=12.5, color=TEXT, leading=1.4)
    rect(s, 8.95, 4.6, 3.9, 1.9, fill=ATINT, round_=0.05)
    tx(s, 9.2, 4.8, 3.4, 0.4, "파일 위치", size=13, bold=True, color=AMBER)
    tx(s, 9.2, 5.22, 3.45, 1.2,
       "models/surv_ref.mry\nrun_sample.py\nresults/ *_stdout.txt · execution.json",
       size=10.5, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 5.85, 8.15, 0.8,
       "다음 13회차 예고 — 정상상태를 시뮬레이션으로 잽니다. 긴 시간을 돌리고, 초반(워밍업)은 버리고,\n"
       "시작 상태의 흔적이 사라진 뒤의 시간 비율을 봅니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표=과제 '실행 기록' 양식. 12·13회차가 '시뮬레이션 2부작'임을 강조.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "12회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "N을 100에서 10,000으로 늘리면\n95% CI의 폭은 대략 얼마 되는가?",
         "약 1/10. 오차 ∝ 1/√N — 표본 100배에\n폭 1/10 (실측 0.1905→0.0189, 36장)."),
        ("Q2", "“이 구간이 참값을 덮을 확률은 95%”\n이 문장의 오류는?",
         "95%는 구간이 아니라 '구간을 만드는 방법'의\n성질. 정해진 구간은 덮거나 안 덮거나 (9장)."),
        ("Q3", "시드를 바꾸면 무엇이 변하고\n무엇이 그대로인가?",
         "변함 — 표본열, p̂, CI. 그대로 — 참값(수치해석),\n모델, 방법의 95% 성질 (17·43장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "과제 — ① 시드 3개로 N=100 반복, 포함 여부 기록  ② coverage() 변형 실행(42장)해 hits 보고  ③ N=10⁵ 한 돌기 추가 후 폭 예측·실측 비교",
       size=11.5, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q2가 오늘의 개념 핵심(빈도론 해석). 과제 ②가 커버리지 관찰, ③은 √N 외삽 설계 연습.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 13회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 11.2, 1.0, "다음 주제 — 정상상태 시뮬레이션과 워밍업",
       size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.8, 0.9,
       "시간을 길게 흘려보내 상태별 체류 비율로 장기 평균을 잽니다.\n"
       "시작 상태의 흔적은 워밍업으로 버리고 — 실행할 때마다 값이 조금씩 달라지는 것도 관찰합니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "준비물: 오늘 run_sample.py 직접 실행해 보기. 13회차는 Mercury stationarySimulation .mry 문법을 다루고 '재실행하면 달라진다'를 직접 봄.")
