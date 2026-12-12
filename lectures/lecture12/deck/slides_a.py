# -*- coding: utf-8 -*-
"""12회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 실측값 — python3 run_sample.py 실행 출력(시드 20261108, 2026-11-08 실행)
# 참값(수치해석) 0.367880 / MC N=100 0.4300 CI[0.3373,0.5278] 폭 0.1905
#              N=1000 0.3610 CI[0.3318,0.3912] 폭 0.0594
#              N=10000 0.3673 CI[0.3579,0.3768] 폭 0.0189 — 전부 참값 포함
EXACT = 0.367880
MC = [(100, 0.4300, 0.3373, 0.5278, 0.1905),
      (1000, 0.3610, 0.3318, 0.3912, 0.0594),
      (10000, 0.3673, 0.3579, 0.3768, 0.0189)]
SEED = 20261108

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    # 모티프: 참값 선과 세 개의 신뢰구간 — N이 커질수록 좁아진다
    ax0, ax1, ay = 7.7, 12.5, 4.6
    line(s, ax0, ay, ax1, ay, color=RGBColor(0x9F, 0xB4, 0xC6), w=1.4)
    vx = ax0 + (EXACT - 0.30) / 0.25 * (ax1 - ax0)
    line(s, vx, 2.3, vx, 5.0, color=RGBColor(0xE8, 0xC4, 0x8A), w=2.2)
    tx(s, vx - 0.9, 4.95, 1.8, 0.3, "참값 0.367880", size=11, bold=True,
       color=RGBColor(0xE8, 0xC4, 0x8A), align=PP_ALIGN.CENTER)
    for i, (n, lo, hi) in enumerate([(100, 0.3373, 0.5278), (1000, 0.3318, 0.3912), (10000, 0.3579, 0.3768)]):
        x1 = ax0 + (lo - 0.30) / 0.25 * (ax1 - ax0)
        x2 = ax0 + (hi - 0.30) / 0.25 * (ax1 - ax0)
        y = 2.55 + i*0.85
        rect(s, x1, y, x2 - x1, 0.24, fill=RGBColor(0x2E, 0x5E, 0x4A) if i < 2 else RGBColor(0x2E, 0x5E, 0x4A),
             line=LGREEN, lw=1.2, round_=0.5)
        tx(s, ax0 - 1.15, y - 0.03, 1.0, 0.3, f"N={n:,}", size=11, bold=True,
           color=RGBColor(0xC7, 0xD3, 0xDE), align=PP_ALIGN.RIGHT)
    tx(s, 7.7, 5.55, 4.8, 0.3, "실행 규모 N이 커질수록 구간이 좁아집니다",
       size=11.5, color=RGBColor(0x9F, 0xB4, 0xC6), align=PP_ALIGN.CENTER)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 12회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "과도 시뮬레이션과\n신뢰구간", size=40, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.3, 6.3, 0.9,
       "Mercury 수치해석을 '참값'으로 두고, 무작위 표본 N개로 같은 확률을 다시 잽니다.\n"
       "추정값은 흔들리고, 신뢰구간이 그 흔들림의 크기를 말해 줍니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "표지 그림=오늘 결과 미리보기(33장 도식과 같은 모티프). '정확한 값이 이미 있는데 왜 시뮬레이션?'이 오늘의 출발 질문.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.4, 1.5,
       "“Mercury가 준 정확한 값 0.367880 —\n주사위를 굴려 얻은 표본만으로\n얼마나 가까이 갈 수 있을까?”",
       size=24, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.9, 6.9, 2.4, [
        ("오늘의 산출물 ①", "몬테카를로 추정기 — 지수 표본 N개로 생존여부 시행"),
        ("오늘의 산출물 ②", "95% Wilson 신뢰구간 — 추정값에 딸린 불확실성 표현"),
        ("오늘의 산출물 ③", "N–오차 법칙 — 실행 규모를 100배로 늘리면 오차는 1/10"),
    ], size=15, gap=12)
    rect(s, 7.9, 2.1, 5.1, 3.6, fill=TINT, round_=0.06)
    tx(s, 8.15, 2.35, 4.6, 0.4, "오늘의 구조 (중요)", size=14.5, bold=True, color=PRIMARY)
    tx(s, 8.15, 2.85, 4.6, 2.7,
       "Mercury 수치해석 = 참값\n"
       "    ↓ 같은 모델\n"
       "Python 몬테카를로 = 시뮬레이션\n\n"
       "이 패키지에서 Mercury CLI의\ntransientSimulation은 신뢰할 수 없어\n사용하지 않습니다(7장).\n"
       "대조 구조로 시뮬레이션을 가르칩니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "'시뮬레이션 배우기'와 'Mercury 시뮬레이터 쓰기'를 분리한 이유를 2장에서 먼저 못박기 — 뒤에서 다시 설명(7장·26장).")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("시뮬레이션의 정의", "같은 실험을 무작위로 반복해 비율로 답을 얻는다"),
        ("시행의 설계", "지수 표본 → 생존 판정 → 표본비율의 절차를 만든다"),
        ("신뢰구간의 해석", "95%의 빈도론적 의미를 문장으로 정확히 말한다"),
        ("N과 오차의 관계", "오차가 1/√N으로 줄어듦을 실측 폭으로 검증한다"),
        ("수치해석 vs 시뮬레이션", "두 계산 방식의 역할과 선택 기준을 구분한다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 '추정값±구간 보고'와 '실행 규모 근거 서술'은 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 3(빈도론 해석)이 개념적 핵심, 목표 4(√N)가 정량적 핵심. 13회차 정상상태 시뮬레이션의 기초.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "11회차에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("가져올 것", PRIMARY, TINT, [
            ("11회차 생존확률", "무수리 모델 S(t)=e^(−λt), S(100)=0.367880"),
            ("11회차 유도", "λt=1 → e^(−1) — 오늘 '참값'의 정체"),
            ("2회차 무기억", "지수 시계는 기다린 시간을 잊는다"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("몬테카를로", "무작위 표본으로 확률·기댓값을 추정"),
            ("표본비율 p̂", "k/N — 시행마다 흔들리는 추정값"),
            ("신뢰구간(CI)", "p̂에 딸린 불확실성의 표준 표기"),
            ("√N 법칙", "정밀도 한 자릿수에 표본 100배"),
        ]),
        ("오늘 쓰지 않는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("Mercury transientSimulation", "이 패키지에서 신뢰 불가 — 7장에서 이유"),
            ("CTMC 새 유도", "11회차 모델을 그대로 재사용"),
            ("베이즈 갱신", "빈도론 관점만 사용"),
        ]),
    ]
    xw = [(0.55, 4.0), (4.8, 4.5), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=12.5, gap=9, dot=c)
    note(s, "'참값이 이미 있는데 왜?' — 답: 시뮬레이션은 참값을 모르는(못 구하는) 모델의 마지막 수단이고, 오늘은 검증 가능한 작은 예로 배운다.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 파이프라인 미리 보기", "하나의 모델, 두 가지 계산 방식")
    chip(s, 0.55, 1.62, "모식도")
    # 왼쪽 기둥: Mercury 수치해석
    rect(s, 0.8, 2.1, 5.4, 1.9, fill=TINT, round_=0.06)
    tx(s, 1.05, 2.3, 4.9, 0.4, "① Mercury 수치해석", size=15, bold=True, color=PRIMARY)
    tx(s, 1.05, 2.78, 4.9, 1.1,
       "models/surv_ref.mry\ntransientAnalysis — Uniformization\n→ 참값 0.367880 (결정론적)",
       size=12.5, color=TEXT, leading=1.35)
    # 오른쪽 기둥: Python 몬테카를로
    rect(s, 7.2, 2.1, 5.4, 1.9, fill=GTINT, round_=0.06)
    tx(s, 7.45, 2.3, 4.9, 0.4, "② Python 몬테카를로", size=15, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.45, 2.78, 4.9, 1.1,
       "run_sample.py — 지수 표본 N개\n생존 판정 → 비율 p̂ + 95% CI\n→ 추정값 (무작위, 실행마다 변동)",
       size=12.5, color=TEXT, leading=1.35)
    # 대조 화살표
    arrow(s, 6.25, 3.05, 7.15, 3.05, color=AMBER, w=2.4)
    arrow(s, 7.15, 3.05, 6.25, 3.05, color=AMBER, w=2.4)
    rows = [
        ["구분", "수치해석", "몬테카를로"],
        ["입력", "같은 모델(surv_ref)", "같은 모델의 시행 규칙"],
        ["출력", "참값 하나", "추정값 + 신뢰구간"],
        ["재실행", "같은 값", "매번 다른 값(시드로 재현)"],
        ["오차", "수치 정밀도 10⁻⁷", "표본 오차 ∝ 1/√N"],
    ]
    tbl(s, 0.8, 4.35, 11.8, rows, col_w=[1.3,4.6,5.0], size=12.5, row_h=0.46, bold_col0=True)
    note(s, "'같은 질문, 두 계산' 다이어그램이 오늘 전체의 지도. 30장 실행 출력에서 두 기둥이 한 화면에 나온다.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "시뮬레이션이란", "같은 실험을 무작위로 반복해 비율로 답합니다")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "몬테카를로 시뮬레이션",
             "확률 실험을 무작위로 많이 반복하고, 관심 사건의 비율로 확률을 추정하는 방법입니다.\n"
             "동전 1000회 던져 앞면 512번 → 앞면 확률 추정 0.512 — 오늘은 이것을 장비 생존에 적용합니다.",
             formula="P(사건) ≈ (사건 발생 수) / (시행 수 N)")
    bullets(s, 6.9, 1.95, 6.0, 3.5, [
        ("오늘의 실험", "'이 장비가 첫 고장 없이 100h를 넘기는가?' — 시행 1회 = 가상 장비 1대"),
        ("표본이 곧 장비", "지수(λ=0.01) 표본 하나 = 무고장 시간 한 번의 관측"),
        ("비율의 수렴", "N이 커지면 비율이 참 확률에 가까워짐 — 큰수의 법칙"),
        ("왜 쓰나", "닫힌해가 없는 큰 모델에서도 시행 규칙만 있으면 계산 가능"),
    ], size=13.5, gap=11)
    footer(s, "'시뮬레이션'이라는 말은 넓습니다 — 오늘은 가장 단순한 형태(독립 반복 시행)부터 시작합니다")
    note(s, "13회차(시간을 흘려보내는 시뮬레이션)와 구분: 오늘은 상태 궤적 없이 시행 판정만. 문법은 같고 재료가 다름.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "이 패키지의 구조 선택", "Mercury CLI transientSimulation을 쓰지 않는 이유")
    rect(s, 0.55, 1.8, 12.25, 1.5, fill=ATINT, round_=0.05)
    tx(s, 0.85, 2.02, 11.7, 1.1,
       "결정 — 이 수업 패키지에서 Mercury CLI의 transientSimulation은 사용하지 않습니다.\n"
       "이 패키지 환경에서 초기 marking이 결과에 어떻게 반영되는지 확인할 수 없어, 검증 관례('기준값과 대조')를 만족할 수 없기 때문입니다.",
       size=13.5, color=TEXT, leading=1.35)
    rows = [
        ["역할", "도구", "성격"],
        ["참값", "Mercury transientAnalysis (수치해석)", "결정론적 — 재실행해도 같은 값"],
        ["시뮬레이션", "Python 몬테카를로 (run_sample.py)", "무작위 — 시드로 재현, 통계로 해석"],
        ["검증", "두 결과의 대조 (참값 ∈ CI ?)", "오늘의 자동 검증 — 30장"],
    ]
    tbl(s, 0.55, 3.55, 12.25, rows, col_w=[1.4,5.2,4.6], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.95, 12.25, 0.9,
       "이 구조의 이점 — 시뮬레이션의 모든 부분(표본·판정·구간)이 우리 눈앞의 코드로 공개됩니다.\n"
       "상자 속 시뮬레이터를 믿는 대신, 시뮬레이션의 문법을 직접 다루는 것이 오늘의 학습 목표입니다.",
       size=13, color=MUTED, leading=1.35)
    footer(s, "GUI Transient Simulator 창은 매뉴얼에 있지만 이 회차에서는 사용하지 않습니다 — 26장에서 참값 창만 재방문")
    note(s, "'도구를 안 쓰는 이유를 말할 수 있음'도 모델링 교육의 일부. 13회차 stationarySimulation은 .mry 문법 수준에서 다룬다고 예고.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "표본비율의 불확실성", "p̂ = k/N 은 시행마다 흔들립니다")
    def_card(s, 0.55, 1.75, 6.3, 2.1, "표본비율 p̂ (추정값)",
             "N회 시행 중 관심 사건이 k번 일어나면 p̂ = k/N.\n"
             "N이 작으면 p̂이 참값 p에서 멀어지기 쉽고, N이 크면 가까워집니다 — 그 거리 자체가 확률변수입니다.",
             formula="p̂ = k / N   (k ~ Binomial(N, p))")
    rows = [
        ["상황", "동전 100회 던지기", "장비 100대 생존 시행"],
        ["참값", "0.5 (앞면)", "0.367880"],
        ["가능한 결과", "43회, 55회, 49회…", "생존 40대, 45대, 36대…"],
        ["p̂", "0.43, 0.55, 0.49…", "0.40, 0.45, 0.36…"],
        ["결론", "p̂ ≠ p 가 정상", "오늘 N=100의 p̂=0.4300도 정상"],
    ]
    tbl(s, 7.0, 1.95, 5.85, rows, col_w=[1.3,2.3,2.4], size=11.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.15, 6.3, 1.9,
       "흔들림의 크기(표준편차) — 이항의 표준편차는\n"
       "√(p(1−p)/N). p=0.368, N=100이면 ≈ 0.048.\n"
       "즉 N=100의 p̂은 대개 참값 ±0.05 안에 놓입니다.\n"
       "이 '대개'를 구간으로 만든 것이 신뢰구간입니다(9장).",
       size=13.5, color=TEXT, leading=1.45)
    footer(s, "0.048 계산: √(0.3679×0.6321/100) — N=1000이면 0.015, N=10000이면 0.0048")
    note(s, "'왜 정확히 안 나오는가'에 대한 수학적 답의 첫 단계. 오늘 실측 N=100의 0.4300이 1.3σ 위라는 해석은 34장.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "신뢰구간의 뜻 — 95%", "오늘 가장 조심스러운 문장이 들어 있는 장입니다")
    def_card(s, 0.55, 1.75, 6.3, 2.7, "95% 신뢰구간",
             "같은 방법으로 구간을 만들면 100개 중 약 95개가 참값을 덮는다는 뜻입니다.\n"
             "확률 95%는 '구간'이 아니라 '구간을 만드는 방법'의 성질입니다.",
             formula="P(방법이 참값을 덮음) = 0.95")
    rect(s, 7.0, 1.95, 5.85, 2.0, fill=WHITE, line=RGBColor(0xC0,0x5A,0x3A), lw=1.6, round_=0.05)
    tx(s, 7.25, 2.15, 5.35, 0.4, "틀린 문장 ✗", size=14, bold=True, color=RGBColor(0xC0,0x5A,0x3A))
    tx(s, 7.25, 2.6, 5.35, 1.2,
       "“이 구간 [0.3373, 0.5278]이 참값을\n덮을 확률은 95%다.”\n\n"
       "→ 일단 구간이 정해지면 덮거나 안 덮거나 둘 중 하나입니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 7.0, 4.15, 5.85, 2.0, fill=GTINT, round_=0.05)
    tx(s, 7.25, 4.35, 5.35, 0.4, "맞는 문장 ✓", size=14, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.25, 4.8, 5.35, 1.2,
       "“이 방법으로 만든 구간 100개 중\n약 95개가 참값을 덮는다.”\n\n"
       "→ 95%는 공정(방법)의 불량률이 아니라 양품률입니다.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 4.7, 6.3, 1.8,
       "실용적 요약 —\n"
       "•  하나의 구간: '참값이 이 근처에 있다'는 근거\n"
       "•  여러 번의 구간: 약 95%가 덮는다는 보험(42장)\n"
       "•  덮지 않은 5%의 실패도 이 방법의 정상 동작입니다.",
       size=13.5, color=TEXT, leading=1.45)
    footer(s, "빈도론(frequentist) 관점 — 사전 분포를 쓰는 베이즈 구간은 이 수업 범위 밖")
    note(s, "이 장의 문장 두 개를 그대로 외우게 하는 것이 오늘의 개념 목표. 44장(커버리지)에서 반복 회수.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "실행 규모 N과 오차", "정밀도 한 자릿수에 표본 100배")
    rows = [
        ["N", "오차 척도 1/√N", "오늘 실측 CI 폭", "느낌"],
        ["100", "1/10", "0.1905", "참값의 절반만큼 벌어짐"],
        ["1,000", "1/31.6", "0.0594", "대략 참값의 ±8%"],
        ["10,000", "1/100", "0.0189", "소수 둘째 자리 신뢰"],
    ]
    tbl(s, 0.55, 2.0, 7.4, rows, col_w=[1.0,1.7,1.7,2.8], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.3, 2.0, 4.5, 3.6, fill=ATINT, round_=0.05)
    tx(s, 8.55, 2.25, 4.0, 0.4, "√N 법칙의 실무 의미", size=13.5, bold=True, color=AMBER)
    tx(s, 8.55, 2.7, 4.05, 2.7,
       "오차 ∝ 1/√N 이라는 뜻은 —\n\n"
       "•  자릿수 하나 줄이려면\n    표본 100배 (100 → 10,000)\n"
       "•  두 자릿수면 10,000배\n\n"
       "시뮬레이션의 정밀도는\n돈(시행 횟수)으로 삽니다.\n값싼 정확성이 필요하면\n수치해석(31장)이 답.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.0, 7.4, 1.0,
       "검산 예고 — 폭의 비를 보면 0.1905 → 0.0594 → 0.0189,\n"
       "매 단계 약 1/√10 ≈ 1/3.16로 줄어듭니다. 정확한 검산은 36장.",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "'비용-정밀도 트레이드오프' 프레임 도입. 폭 값은 오늘 실행 출력 원본(30장)에서.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실험 설계", "질문 하나, 시행 하나, 규모 세 가지")
    rect(s, 0.55, 1.8, 4.3, 3.5, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "실험 설계", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 3.75, 2.6,
       "질문 — 이 장비가 첫 고장 없이\n100h를 넘길 확률은?\n\n"
       "모델 — 11회차 무수리 모델\n(λ=0.01 h⁻¹) 그대로\n\n"
       "규모 — N=100, 1,000, 10,000\n세 단계로 비교",
       size=13, color=TEXT, leading=1.4)
    rows = [
        ["재료", "값", "출처"],
        ["고장율 λ", "0.01 h⁻¹", "delay=100h의 역수"],
        ["관찰 시각 t", "100 h", "λt=1 — 깨끗한 기준"],
        ["참값", "e^(−1)=0.367879", "11회차 유도·실측"],
        ["시행", "표본 > 100 ? 생존 : 고장", "12장에서 정의"],
        ["시드", "20261108 (고정)", "재현성 — 17장"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[1.5,2.9,2.6], size=12.5, row_h=0.5, bold_col0=True)
    tx(s, 5.3, 5.05, 7.4, 0.8,
       "관찰 시각을 100h로 정한 이유 — 참값이 e^(−1)로 깨끗하고, 11회차 결과 표와\n바로 겹쳐 비교할 수 있기 때문입니다. 실험 설계도 모델링의 일부입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "'통제된 비교' 언어 재사용 — 바꾸는 것은 N뿐, 모델·t·시드 규칙은 고정.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "시행(trial)의 정의", "표본 하나가 곧 장비 한 대의 일생입니다")
    chip(s, 0.55, 1.62, "모식도")
    # 타임라인 도식: 표본 6개, 100h 기준선, 생존/고장 판정
    # 축 스케일 0–170h: 오른쪽 표와 일치 — X₁=62·X₆=72·X₃=83·X₅=95h는 고장(≤100h, 기준선 왼쪽·빨강),
    # X₂·X₄(>100h)는 생존(기준선 오른쪽·초록)
    x0, x1 = 1.0, 7.6
    TMAX = 170.0
    def mx(t): return x0 + (t / TMAX) * (x1 - x0)
    line(s, x0, 4.15, x1, 4.15, color=MUTED, w=1.4)
    for name, t, alive in [("X₁", 62, False), ("X₂", 120, True), ("X₃", 83, False),
                           ("X₄", 150, True), ("X₅", 95, False), ("X₆", 72, False)]:
        circle(s, mx(t), 4.15, 0.16, fill=(ACCENT if alive else RGBColor(0xC0,0x5A,0x3A)), line=None)
        tx(s, mx(t)-0.3, 4.38, 0.7, 0.26, name, size=11, bold=True, color=INK, align=PP_ALIGN.CENTER)
    cx100 = mx(100)
    line(s, cx100, 2.5, cx100, 5.0, color=AMBER, w=2.2)
    tx(s, cx100-0.7, 5.05, 1.6, 0.3, "t = 100h", size=12, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    tx(s, x0, 2.6, 3.4, 0.6, "무고장 시간 표본 X ~ Exp(0.01)\n여섯 개를 뽑아 표시했습니다", size=12.5, color=TEXT, leading=1.3)
    rows = [
        ["시행", "판정", "기록"],
        ["X₁ = 62h", "62 ≤ 100 → 고장", "0"],
        ["X₃ = 83h", "83 ≤ 100 → 고장", "0"],
        ["X₅ = 95h", "95 ≤ 100 → 고장", "0"],
        ["X₆ = 72h", "72 ≤ 100 → 고장", "0"],
        ["X > 100h", "생존", "1"],
    ]
    tbl(s, 8.15, 2.1, 4.7, rows, col_w=[1.3,2.2,0.9], size=12, row_h=0.44, bold_col0=True)
    tx(s, 0.55, 5.5, 7.3, 0.8,
       "시행 하나 = 지수 표본 하나를 뽑아 '100h 초과'인지 판정하는 것 — 0/1 기록(베르누이).\n"
       "N개를 모으면 생존 대수 k, 표본비율 p̂=k/N이 나옵니다.",
       size=13, color=TEXT, leading=1.3)
    footer(s, "그림의 표본 위치는 설명용 가짜 값 — 실제 표본은 시드가 결정합니다(17장)")
    note(s, "'표본=가상 장비의 일생' 비유가 핵심. 0/1 기록이므로 이항분포 — 8장 p̂의 흔들림으로 연결.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "몬테카를로 절차", "네 단계 — 이 순서가 오늘의 전부입니다")
    chip(s, 0.55, 1.7, "기준값")
    steps_calc(s, 0.55, 2.3, 6.1, [
        ("표본 추출", "지수분포 Exp(λ=0.01)에서\n무고장 시간 X를 N개 추출"),
        ("생존 판정", "각 X에 대해 X > 100h ?\n생존(1) : 고장(0)"),
        ("비율 계산", "p̂ = k/N\n(k = 생존 시행 수)"),
        ("구간 계산", "Wilson 95% 신뢰구간\n[p̂₋, p̂₊] 계산(14장)"),
    ], gap=1.02)
    rect(s, 7.1, 2.15, 5.75, 2.3, fill=GTINT, round_=0.06)
    tx(s, 7.4, 2.4, 5.2, 0.4, "의사코드", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.4, 2.9, 5.25, 1.4,
       "k = 0\nfor i in 1..N:\n    X = 지수표본(0.01)\n    if X > 100: k += 1\np̂ = k/N;  CI = wilson(k, N)",
       size=12.5, color=TEXT, font=FM, leading=1.3)
    rect(s, 7.1, 4.75, 5.75, 1.35, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.4, 4.95, 5.2, 1.0,
       "이 절차는 모델이 무엇이든 같습니다 —\n판정 규칙만 바꾸면 SLA 복구율·대기열 손실\n등 어떤 확률에도 적용됩니다(46장).",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "steps 4단계=오늘의 뼈대. 실제 run_sample.py 코드는 23–24장에서 이 절차 그대로.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "Wilson 신뢰구간 — 공식", "소개 수준: 쓸 줄 알면 됩니다")
    rect(s, 0.55, 1.85, 7.6, 2.4, fill=TINT, round_=0.06)
    tx(s, 0.85, 2.08, 7.0, 0.4, "Wilson 구간 (95%, z=1.96)", size=14.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.6, 7.05, 1.5,
       "중심  c = (p̂ + z²/2N) / (1 + z²/N)\n"
       "폭    h = z·√(p̂(1−p̂)/N + z²/4N²) / (1 + z²/N)\n"
       "구간  [c − h, c + h]",
       size=14, color=INK, font=FM, leading=1.5)
    tx(s, 0.85, 4.05, 7.0, 0.3, "z=1.96는 표준정규의 97.5% 분위수 — 95% 양쪽 꼬리 2.5%씩",
       size=11.5, color=MUTED)
    rows = [
        ["재료", "오늘 값", "역할"],
        ["p̂", "k/N (실행에서 결정)", "추정의 중심"],
        ["N", "100 / 1,000 / 10,000", "시행 수 — 폭을 결정"],
        ["z", "1.96", "신뢰수준 95%의 번역"],
    ]
    tbl(s, 8.4, 1.95, 4.4, rows, col_w=[0.8,2.0,1.6], size=11.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.55, 7.5, 1.8, [
        ("유도는 생략", "이차방정식을 푸는 정규근사의 개선 — 통계 과목으로 넘깁니다"),
        ("왜 Wilson", "N이 작고 p가 0·1 근처일 때도 말랑하게 유지(15장 비교)"),
        ("기억할 것", "p̂이 중심, N이 폭, z가 신뢰수준 — 역할 셋만 구분하세요"),
    ], size=13, gap=9)
    footer(s, "run_sample.py의 wilson() 함수가 이 식 그대로 — 24장에서 코드로 확인")
    note(s, "공식 암기 금지, 역할 구분 요구. h 안의 두 항(표본항+보정항)이 만든 비대칭은 15장에서.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "정규근사와의 비교", "익숙한 p̂ ± 1.96·SE 와 어디가 다른가")
    rows = [
        ["구간", "공식", "N=100, p̂=0.43 결과"],
        ["정규근사(Wald)", "p̂ ± z·√(p̂(1−p̂)/N)", "[0.3330, 0.5270]"],
        ["Wilson", "14장 공식", "[0.3373, 0.5278]"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.7,3.0,2.6], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 3.85, 7.5, 2.2, [
        ("계산해 보면", "Wald: 0.43 ± 1.96×0.0495 = ±0.097 — 거의 비슷한 구간"),
        ("차이의 정체", "Wilson은 중심을 약간 0.5 쪽으로 당기고(0.4325) 끝단을 안전하게"),
        ("N이 작을 때", "Wald는 p̂가 0이나 1에 붙으면 구간이 [0,0]처럼 무너짐 — Wilson은 안전"),
        ("오늘의 선택", "N=100~10000 어디서도 견고한 Wilson을 기본값으로 씁니다"),
    ], size=13, gap=9)
    rect(s, 8.4, 2.0, 4.4, 3.9, fill=ATINT, round_=0.05)
    tx(s, 8.65, 2.25, 3.9, 0.4, "한 줄 요약", size=13.5, bold=True, color=AMBER)
    tx(s, 8.65, 2.7, 3.95, 3.0,
       "둘 다 'p̂ 주변 ± 불확실성'.\n\n"
       "차이는 극단(작은 N·p 근처)에서\n폭이 무너지느냐 아니냐.\n\n"
       "이 수업은 Wilson —\n도구의 기본값도 근거를\n적어두는 관례(2회차~).",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "N=100 p̂=0.43 Wald 계산은 16장 손계산과 같은 재료 — 두 장을 붙여 진행하면 좋음.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "손계산 — 실행 전에 해 보기", "N=100, k=43이라면(실제와 같은 상황)")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.2, 6.1, [
        ("가정", "N=100 시행 중 생존 k=43\n(실제 실행에서 정확히 이 값이 나옵니다)"),
        ("표본비율", "p̂ = 43/100 = 0.43"),
        ("SE 계산", "√(0.43×0.57/100) = 0.0495"),
        ("Wald 근사", "0.43 ± 1.96×0.0495\n= [0.333, 0.527]"),
    ], gap=1.02)
    rect(s, 7.0, 2.15, 5.85, 2.2, fill=GTINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "손계산 vs 실측 예고", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.3, 2.85, 5.3, 1.4,
       "실제 실행의 Wilson 구간은 [0.3373, 0.5278] (30장).\n"
       "손계산 Wald [0.333, 0.527]와 거의 같고, 참값 0.367880은\n둘 다 안에 들어갑니다.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 6.2, 12.2, 0.9,
       "이 손계산의 의미 — 실행 결과가 나오기 전에 '어느 정도 폭이면 자연스러운가'를 알고 있으면,\n"
       "결과가 이상할 때(버그)와 정상일 때(통계적 흔들림)를 구분할 수 있습니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'실행 전 숫자 감각 갖추기'가 이 장의 목적 — 정확한 Wilson 손계산은 요구하지 않음.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "시드와 재현성", "같은 시드 = 같은 표본열 = 같은 결과")
    rect(s, 0.55, 1.85, 7.6, 1.5, fill=TINT, round_=0.06)
    tx(s, 0.85, 2.08, 7.05, 1.1,
       "run_sample.py는 시드를 20261108로 고정합니다(random.Random(20261108)).\n"
       "그래서 오늘의 모든 숫자는 여러분의 컴퓨터에서도 정확히 재현됩니다.",
       size=13.5, color=TEXT, leading=1.4)
    rows = [
        ["항목", "고정?", "재실행 시"],
        ["시드", "20261108 고정", "같은 표본열 → 같은 p̂·CI"],
        ["시드 변경", "—", "다른 표본열 → 다른 p̂·CI"],
        ["참값(수치해석)", "모델이 결정", "언제나 0.367880"],
    ]
    tbl(s, 0.55, 3.6, 7.6, rows, col_w=[2.0,2.0,3.6], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 8.4, 1.85, 4.4, 4.0, fill=ATINT, round_=0.05)
    tx(s, 8.65, 2.1, 3.9, 0.4, "기록 관례", size=13.5, bold=True, color=AMBER)
    tx(s, 8.65, 2.55, 3.95, 3.1,
       "시뮬레이션 결과를 보고할 때 —\n\n"
       "•  시드 번호\n•  시행 수 N\n•  신뢰수준(95%)\n•  실행 시각\n\n"
       "이 네 가지가 없으면\n'재현 가능한 기록'이 아닙니다.\n"
       "13회차에서도 같은 관례가\n계속됩니다.",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "random.Random(seed).expovariate(λ) — 지수 표본 생성의 표준 관용구(23장 코드)")
    note(s, "시드 고정의 딜레마(재현성 vs 다양성)는 43장 시드 변형 실험으로 회수 — '시드도 실험 조건'이라는 관점.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "예측 문제", "실행 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 1.1,
       "Q1. N을 100에서 10,000으로 늘리면(100배) CI 폭은 대략 얼마가 될까?\n"
       "Q2. N=100의 추정값 p̂은 참값 0.367880에서 얼마나 벗어날 수 있을까?",
       size=19, bold=True, color=INK, leading=1.35)
    rect(s, 0.55, 4.0, 12.2, 1.3, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.22, 11.6, 0.95,
       "힌트 — Q1: 오차는 1/√N. 100배 표본이면 폭은 ?배.   Q2: 표준편차 √(p(1−p)/N)≈0.048 —\n"
       "'대개 ±2σ(≈±0.10) 안'이라는 감각으로 적어 보세요.",
       size=14, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.7, 12.2, 0.8,
       "정답은 31장(실측 표)·34장(N=100 해석)에서 확인합니다. 지금 예측을 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답: Q1 폭 1/10 (0.19 → 0.019 예상, 실측 0.0189). Q2 실측 편차 +0.062 (=1.3σ) — '2σ 안' 예측 적중.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "실행 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["재료", "값", "확인"],
        ["참값", "0.367880", "11회차와 동일 — 대조의 기준"],
        ["시행 규칙", "Exp(0.01) 표본 > 100h ?", "12장 정의"],
        ["CI 공식", "Wilson, z=1.96", "14장 — 코드 확인 예정"],
        ["시드", "20261108", "재현성"],
        ["N", "100 / 1,000 / 10,000", "√N 비교용 세 단계"],
    ]
    tbl(s, 0.55, 2.0, 6.9, rows, col_w=[1.4,2.6,2.9], size=12, row_h=0.48, bold_col0=True)
    bullets(s, 0.62, 5.05, 6.8, 1.7, [
        ("예측 확보", "18장 두 질문에 답 적어둠"),
        ("감각 확보", "N=100이면 ±0.05 흔들림이 정상(16장)"),
        ("준비 완료", "이제 실행기로 넘어갑니다(20장~)"),
    ], size=13, gap=9)
    rect(s, 7.8, 2.0, 5.0, 3.9, fill=GTINT, round_=0.05)
    tx(s, 8.05, 2.25, 4.5, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.05, 2.7, 4.55, 3.0,
       "[v] 질문·시행·판정 문장화\n"
       "[v] 참값 확보(수치해석)\n"
       "[v] 손계산 감각(±0.05)\n"
       "[v] CI 공식·시드·N 확정\n"
       "[v] 예측 기록(18장)\n\n"
       "→ 실행은 이제 '확인' 절차입니다.",
       size=12.5, color=TEXT, font=F, leading=1.5)
    note(s, "'실행=확인' 구조가 이 수업의 예측 문화. 여기까지 약 55분.")

# ---------- D. 설계·실행 준비 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "실행 파이프라인 로드맵", "부품 두 개 — 참값 모델과 시뮬레이션 스크립트")
    steps = [("Mercury 모델", "surv_ref.mry\n참값 0.367880", 21),
             ("Python 시뮬레이션", "run_sample.py\nMC + Wilson CI", 23),
             ("자동 대조", "참값 ∈ CI 판정\nPASS/FAIL 출력", 27),
             ("관찰", "N별 폭·√N 법칙", 29)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.75, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.1, 2.7, 0.35, t, size=13, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.6, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.15)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.55, 12.2, 0.4,
       "Mercury 조작은 11회차에서 끝났습니다 — 오늘의 '모델 만들기'는 Python 절차를 짜는 일입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 0.9,
       "surv_ref.mry는 11회차 norep_up.mry와 같은 구조(시점만 100h 중심으로 정리).\n"
       "시뮬레이션 코드는 표준 라이브러리(random·math)만으로 20줄입니다 — 특별한 도구가 필요하지 않습니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "이 회차부터 '모델=Mercury, 실험=코드' 분업이 본격화. 13회차도 같은 패턴(모델 3개 diff + 실행기).")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "참값 모델 — surv_ref.mry", "11회차 무수리 모델의 재사용")
    code_block(s, 0.55, 2.05, 7.3, 3.4, [
        [("SPN NoRep {", "E8EDF2")],
        [(" place Up(tokens=1);", "E8EDF2")],
        [(" place Down(tokens=0);", "E8EDF2")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);", "E8EDF2")],
        [(" metric surv = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Up=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("main {", "8FA8BC")],
        [(" for evalTime in [50.0,100.0,150.0,200.0,300.0,400.0] {", "E8EDF2")],
        [("  s = solve(NoRep,surv);", "E8EDF2")],
        [("  println(\"RESULT,norep,\"..evalTime..\",\"..s);", "E8EDF2")],
        [(" }", "8FA8BC")],
        [("}", "8FA8BC")],
    ], size=10.5, title="surv_ref.mry (실제 파일 전문)")
    tx(s, 8.15, 2.2, 4.7, 3.4,
       "왜 모델이 여러 개인가 —\n\n"
       "•  참값 계산: Mercury 수치해석\n"
       "    (이 파일 — t=100행이 참값)\n"
       "•  시뮬레이션: Python이 같은 확률을\n"
       "    시행으로 재현(23장)\n\n"
       "모델은 하나, 계산 길이가 둘입니다.\n"
       "t=50~400h 6행도 함께 출력해\n11회차 표와 대조합니다.",
       size=13, color=TEXT, leading=1.45)
    note(s, "'같은 모델 파일을 두 계산이 공유' — 이것이 '같은 질문, 두 방법' 대조의 전제라는 점.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "실행 방법", "한 줄이면 참값과 시뮬레이션이 함께 나옵니다")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.3, 3.0, [
        [("$ cd lectures/lecture12", "8FA8BC")],
        [("$ python3 run_sample.py", "8FA8BC")],
        [("", "E8EDF2")],
        [("12회차 — 과도 시뮬레이션과 신뢰구간 — 검증 결과", "7FD1A8")],
        [("  PASS  참값 P(생존, t=100h) = e^(-1):", "E8EDF2")],
        [("        실행 0.367879572 / 기준 0.367879572", "E8EDF2")],
        [("  PASS  MC N=100: 추정 0.4300  CI[0.3373,0.5278]", "E8EDF2")],
        [("  ...  (N=1000, N=10000 — 30장)", "8FA8BC")],
    ], size=10.5, title="실행 명령과 출력 시작(실제 출력)")
    tx(s, 8.15, 2.2, 4.7, 3.4,
       "실행기가 하는 일 —\n\n"
       "①  Mercury CLI로 surv_ref.mry 실행\n"
       "    (참값 — 결과는 results/에 보존)\n"
       "②  시드 고정 몬테카를로 3종 실행\n"
       "③  참값 ∈ CI 자동 판정 → PASS/FAIL\n\n"
       "한 화면에서 '참값 vs 추정' 대조가\n끝납니다.",
       size=13, color=TEXT, leading=1.45)
    tx(s, 0.55, 5.3, 7.3, 0.9,
       "Mercury 단독 실행도 가능 — java -jar Mercury6.2.jar -cli models/surv_ref.mry.\n"
       "결과 행 형식은 RESULT,norep,시각,값 (11회차와 동일).",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "실제 출력 전문은 30장. PASS 옆의 폭·포함 정보까지 전부 실행기가 계산.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "시뮬레이션 코드 ① — 표본과 비율", "13장 절차의 앞부분이 그대로입니다")
    code_block(s, 0.55, 2.05, 7.3, 2.9, [
        [("T, LAM, SEED = 100.0, 0.01, 20261108", "E8EDF2")],
        [("", "E8EDF2")],
        [("for n in (100, 1000, 10000):", "E8EDF2")],
        [("    rng = random.Random(SEED)", "E8EDF2")],
        [("    k = sum(1 for _ in range(n)", "7FD1A8")],
        [("            if rng.expovariate(LAM) > T)", "7FD1A8")],
        [("    p = k/n", "E8EDF2")],
        [("    lo, hi = wilson(k, n)", "E8EDF2")],
    ], size=11.5, title="run_sample.py 발췌 ① — 시행·판정·비율")
    bullets(s, 8.15, 2.2, 4.7, 3.3, [
        ("expovariate(0.01)", "지수(λ=0.01) 표본 하나 — 무고장 시간 X"),
        ("> 100.0", "생존 판정 — 12장의 시행 그대로"),
        ("sum(1 for …)", "True인 시행 수 k — 이것이 전부"),
        ("rng = Random(SEED)", "N마다 시드 초기화 — 세 N이 같은 표본열 시작점에서 출발"),
    ], size=12.5, gap=10)
    tx(s, 0.55, 5.15, 12.2, 0.9,
       "읽어 보면 시뮬레이션의 '마법'이 없습니다 — 표본 뽑고, 조건 비교하고, 세는 것뿐.\n"
       "이 투명함이 이 패키지가 상자 밖 시뮬레이션을 택한 이유입니다(7장).",
       size=13, color=MUTED, leading=1.3)
    note(s, "제너레이터 표현식 문법이 낯선 학생에게는 'for반복+카운터'로 읽어주기. N마다 시드를 리셋하는 이유 질문 예상 — 비교 공정성.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "시뮬레이션 코드 ② — Wilson 구간", "14장 공식과 한 줄씩 대응합니다")
    code_block(s, 0.55, 2.05, 7.3, 3.4, [
        [("def wilson(k, n, z=1.96):", "E8EDF2")],
        [("    p = k/n", "E8EDF2")],
        [("    d = 1 + z*z/n", "7FD1A8")],
        [("    c = (p + z*z/(2*n)) / d", "7FD1A8")],
        [("    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d", "7FD1A8")],
        [("    return c-h, c+h", "E8EDF2")],
    ], size=12, title="run_sample.py 발췌 ② — wilson() 전문")
    rows = [
        ["코드", "공식(14장)"],
        ["d = 1 + z²/n", "분모 1+z²/N"],
        ["c = (p + z²/2n)/d", "중심"],
        ["h = z·√(…)/d", "반폭"],
        ["return c−h, c+h", "구간 [하한, 상한]"],
    ]
    tbl(s, 8.15, 2.2, 4.7, rows, col_w=[2.3,2.4], size=12, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.7, 12.2, 0.9,
       "검증 방법 — 손계산(16장)·공식(14장)·코드(이 장)·출력(30장)이 모두 같은 구간을 말하는지\n"
       "대응시켜 보는 것. 한 곳이라도 어긋나면 어딘가 틀렸다는 신호입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "코드-공식 1:1 대응 표가 '검증의 사다리'에 코드 단을 추가함. z=1.96 기본 인자도 확인.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "출력·기록 설계", "무엇을 어디에 남길 것인가")
    rows = [
        ["기록", "위치", "내용"],
        ["Mercury 원본", "results/surv_ref_stdout.txt", "RESULT 6행 — 참값 포함"],
        ["실행 로그", "results/execution.json", "명령·JAR 해시·Java 버전"],
        ["MC 결과", "run_sample.py 출력", "추정·CI·폭·포함 여부"],
        ["재현 열쇠", "코드 상수", "SEED=20261108, N 3종, z=1.96"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.5,3.3,3.1], size=12, row_h=0.52, bold_col0=True)
    rect(s, 8.7, 1.95, 4.1, 3.5, fill=TINT, round_=0.05)
    tx(s, 8.95, 2.2, 3.6, 0.4, "보고서 습관", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.95, 2.65, 3.65, 2.6,
       "시뮬레이션 결과는\n'숫자 하나'가 아니라\n\n"
       "    추정값 + CI\n    + (N, 시드, 신뢰수준)\n\n"
       "꾸러미로 보고합니다.\n"
       "숫자만 적은 시뮬레이션\n보고는 재현 불가합니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.3, 7.9, 0.8,
       "다음 장부터 실행합니다 — 관찰 계획: ① 참값 확인 ② N별 추정·CI ③ 폭의 √N 감소 ④ 포함 여부.",
       size=13, bold=True, color=INK)
    note(s, "기록 관례가 11회차(자릿수 보존)에 이어 두 번째 — '조건 없는 숫자는 미완성'.")
