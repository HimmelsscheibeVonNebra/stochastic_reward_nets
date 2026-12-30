# -*- coding: utf-8 -*-
"""10회차 슬라이드 1–26번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # lecture10 루트

# 실측값 (results/points_down_stdout.txt 원본, 12개 시점)
PTD = [(1.0, 0.094696233), (2.0, 0.179528351), (3.0, 0.255523858), (4.0, 0.323603226),
       (5.0, 0.384591053), (6.0, 0.439226031), (7.0, 0.488169907), (8.0, 0.532015507),
       (9.0, 0.571293893), (10.0, 0.606480812), (15.0, 0.7345000890000001), (20.0, 0.808360788)]
# 0..10 정수 시점 (사다리꼴 도식용 — curve_down 실측과 동일값)
CVI = [(0.0, 0.0), (1.0, 0.094696233), (2.0, 0.179528351), (3.0, 0.255523858),
       (4.0, 0.323603226), (5.0, 0.384591053), (6.0, 0.439226031), (7.0, 0.488169907),
       (8.0, 0.532015507), (9.0, 0.571293893), (10.0, 0.606480812)]


def _curve_schematic(s, x0, y0, w, h, pts, bands=10, c_curve=PRIMARY, c_band=RGBColor(0xB9,0xCD,0xD6)):
    """곡선 + 사다리꼴 밴드 도식. pts=[(t,v)] (t 0..T 등간격). 축 포함."""
    T, vmax = pts[-1][0], 1.0
    def X(t): return x0 + t / T * w
    def Y(v): return y0 + h - v / vmax * h
    for i in range(0, len(pts) - 1, max(1, len(pts) // bands)):
        t1, v1 = pts[i]; t2, v2 = pts[i + 1]
        xa, xb = X(t1), X(t2)
        line(s, xa, y0 + h, xa, Y(v1), color=c_band, w=1.2)
        line(s, xa, Y(v1), xb, Y(v2), color=c_band, w=2.2)
        line(s, xb, Y(v2), xb, y0 + h, color=c_band, w=1.2)
    # 축
    line(s, x0, y0 + h, x0 + w + 0.12, y0 + h, color=INK, w=1.8)
    line(s, x0, y0 + h, x0, y0 - 0.1, color=INK, w=1.8)
    # 곡선(실측 점을 잇는 폴리라인)
    for i in range(len(pts) - 1):
        t1, v1 = pts[i]; t2, v2 = pts[i + 1]
        line(s, X(t1), Y(v1), X(t2), Y(v2), color=c_curve, w=2.6)
    return X, Y


# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    draw_pn(s, 8.6, 1.95, s=0.72, up=0, down=1,
            c_place=LIGHT, c_bar=RGBColor(0x3E,0x5A,0x72), c_hl=LGREEN,
            c_txt=WHITE, c_tok=LGREEN)
    # 오르는 곡선 모티프
    for i in range(24):
        t1, t2 = i / 24 * 4.6, (i + 1) / 24 * 4.6
        v1 = 0.909091 * (1 - math.exp(-0.11 * t1 * 6.5))
        v2 = 0.909091 * (1 - math.exp(-0.11 * t2 * 6.5))
        line(s, 7.6 + t1, 6.15 - v1 * 3.4, 7.6 + t2, 6.15 - v2 * 3.4,
             color=RGBColor(0x3E,0x5A,0x72), w=3.0)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 10회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "과도해석과\n누적 보상", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.8,
       "같은 장비 한 대 모델로 이번엔 '시간 t'의 질문을 묻고,\n곡선을 적분해 첫 10시간의 기대 가동시간을 구합니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "10회차. 1회차에 잠깐 봤던 Transient Analysis를 이번엔 Point/Curve 설정까지 제대로 다룸. 곡선=오늘의 주인공.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 둘에 52장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“장비가 방금 고장 났습니다.\n10시간 뒤 작동하고 있을 확률은?\n그리고 그 10시간 동안 평균 몇 시간이나\n작동하고 있었을까?”",
       size=23, bold=True, color=INK, leading=1.3)
    bullets(s, 0.62, 4.15, 6.9, 2.2, [
        ("오늘의 산출물 ①", "시점 확률 표 — t=1…20h 실측 12점 (t=10: 0.606480812)"),
        ("오늘의 산출물 ②", "작동 확률 곡선 — 0…60h, 51점 (Transient의 Curve 실행)"),
        ("오늘의 산출물 ③", "기대 가동시간 — 곡선 적분 ∫₀¹⁰ P dt = 3.577447h (검산까지)"),
    ], size=15, gap=12)
    stat(s, 8.15, 2.1, 4.65, "0.606481", "t=10h 작동 확률 — '한 시점'의 답", color=ACCENT, size=33, lsize=13)
    stat(s, 8.15, 3.7, 4.65, "3.577447 h", "첫 10h 기대 가동시간 — '구간 면적'의 답", color=PRIMARY, size=33, lsize=13)
    tx(s, 8.15, 5.4, 4.65, 0.8, "같은 곡선에서 나오는 성격이 다른 두 숫자입니다 —\n단위 구분이 오늘의 관전 포인트입니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "두 질문이 (확률 vs 시간)으로 갈리는 것이 오늘 덱 전체의 축. 30장 비교표에서 다시 만남.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("과도 vs 정상상태", "'시간 t의 질문'과 '장기 비율의 질문'을 구분해 도구를 고른다"),
        ("초기 marking의 영향", "같은 모델도 출발 상태에 따라 유한 t의 답이 달라짐을 해석한다"),
        ("누적 보상 정의", "∫₀ˢ P dt = 기대 가동시간임을 보상 적분 관점에서 말한다"),
        ("수치 적분 실행", "사다리꼴·Simpson으로 적분하고 격자를 줄여 수렴을 확인한다"),
        ("Mercury Point/Curve", "Transient Analysis 창의 설정을 읽고 시점·곡선 결과를 대조한다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 '적분 수렴 표'(격자·방법·값·오차)는 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 3이 과정 학습목표 3번(누적 시간 정의)의 정식 등장. 4는 수치해석 검증 습관의 확장.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "1·6·8회차에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("앞 회차에서 가져온 것", PRIMARY, TINT, [
            ("transient 실행 경험", "1회차 — P{#Up=1} 시점 값을 CLI로 읽어 봄"),
            ("2상태 CTMC", "6회차 — λ=0.01, μ=0.1, 합 0.11"),
            ("보상 관점", "8회차 — P{·}·E{·}는 marking에 점수를 매긴 것"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("과도 vs 정상상태", "같은 모델의 두 질문 — 6장에서 정의"),
            ("누적 보상", "확률을 시간으로 적분 — 8장"),
            ("수치 적분", "사다리꼴·Simpson, 격자와 오차 — 9장"),
            ("Transient 창의 Point/Curve", "22–25장에서 창을 정독"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("시뮬레이션·신뢰구간", "12–13회차"),
            ("흡수·MTTA·생존확률", "11회차 — 오늘은 수리가 있는 모델"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=13, gap=10, dot=c)
    note(s, "오늘 모델은 1회차 그대로(장비 한 대) — 새 모델이 없는 회차. '질문의 종류'가 새것.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델·결과 미리 보기", "모델은 1회차 것, 새로운 것은 '관찰'입니다")
    chip(s, 0.55, 1.62, "모식도")
    draw_pn(s, 0.85, 2.2, s=0.85, up=0, down=1, names=True,
            note_up="초기 토큰 0개", note_down="초기 토큰 1개")
    tx(s, 0.85, 5.7, 5.3, 0.55, "오늘의 시작 — 고장 상태 M1=(0,1)\n(작동 시작과의 비교는 42–44장)",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
    rows = [
        ["구성요소", "이름", "값/의미"],
        ["place", "Up / Down", "marking (0, 1) — 고장 상태에서 출발"],
        ["timed transition", "Fail / Repair", "delay 100h / 10h (1회차와 동일)"],
        ["지표", "P{#Up=1}", "transient — 시점 t마다, 곡선으로 0…60h"],
        ["파생 지표", "∫₀ˢ P dt", "기대 가동시간 — 수치 적분으로 계산"],
    ]
    tbl(s, 6.6, 1.95, 6.25, rows, col_w=[1.7,1.9,3.5], size=12, row_h=0.56, bold_col0=True)
    tx(s, 6.6, 4.95, 6.2, 0.9,
       "바꾸는 것은 초기 marking의 위치 하나뿐입니다(21장).\n"
       "나머지는 전부 1회차 설정 그대로 — 그래서 결과 비교가 깨끗합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "'완성 모델'이 곧 1회차 모델. 7장에서 왜 고장 시작인지(1회차 25장 회수)를 다룸.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "과도(transient) vs 정상상태(steady-state)", "같은 모델, 두 종류의 질문")
    def_card(s, 0.55, 1.75, 6.0, 2.25, "과도 (transient)",
             "유한 시간 t에서 묻는 질문 — “지금부터 t시간에 시스템은 어떤가?”\n"
             "출발 marking이 답에 들어갑니다. 도구: Transient Analysis(오늘).",
             formula="P(t) — 시간의 함수")
    def_card(s, 6.8, 1.75, 6.0, 2.25, "정상상태 (steady-state)",
             "t→∞의 장기 비율 질문 — “오래 쓰면 평균적으로 어떤가?”\n"
             "출발 marking을 잊습니다. 도구: Stationary Analysis(7–9회차).",
             formula="π — 시간 무관의 상수", tint=GTINT, c=RGBColor(0x14,0x6A,0x3A))
    rows = [
        ["질문", "과도 (오늘)", "정상상태 (7–9회차)"],
        ["묻는 시점", "t = 10h 처럼 유한", "t → ∞ (장기 비율)"],
        ["초기 marking", "결과에 영향 (7장)", "무관 — 어디서 시작해도 같은 π"],
        ["Mercury 창", "Transient Analysis", "Stationary Analysis"],
        ["오늘의 예", "P(10) = 0.606481", "π(Up) = 0.909091 (7회차)"],
    ]
    tbl(s, 0.55, 4.25, 12.25, rows, col_w=[2.2,4.8,4.9], size=12.5, row_h=0.47, bold_col0=True)
    footer(s, "“언제쯤 안정되나”(과도)와 “결국 얼마나 되나”(정상상태) — 질문을 먼저 정하면 도구는 저절로 정해집니다")
    note(s, "두 질문이 다르다는 것만으로 오늘 절반. 1회차 52장의 수렴 그림이 두 세계를 잇는 다리였음을 회상.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "초기 marking의 영향", "1회차 25장의 두 모델 — 유한 t에서는 답이 다릅니다")
    chip(s, 0.55, 1.62, "모식도")
    draw_pn(s, 0.9, 2.15, s=0.72, up=1, down=0, names=True)
    tx(s, 0.9, 4.85, 4.7, 0.35, "작동 시작 M0=(1,0)", size=13.5, bold=True, color=PRIMARY,
       align=PP_ALIGN.CENTER)
    draw_pn(s, 7.3, 2.15, s=0.72, up=0, down=1, names=True)
    tx(s, 7.3, 4.85, 4.7, 0.35, "고장 시작 M1=(0,1) — 오늘의 주인공", size=13.5, bold=True,
       color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 5.75, 3.1, 1.6, 0.5, "vs", size=17, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["시점 t", "작동 시작 P", "고장 시작 P", "차이"],
        ["10 h", "0.939352", "0.606481", "0.332871"],
        ["20 h", "0.919164", "0.808361", "0.110803"],
        ["∞ (정상)", "0.909091", "0.909091", "0"],
    ]
    tbl(s, 5.55, 5.3, 7.25, rows, col_w=[1.3,1.9,1.9,1.6], size=12, row_h=0.42, bold_col0=True)
    tx(s, 0.55, 5.3, 4.7, 1.4,
       "차이의 정체 — 두 곡선의 차이는 정확히 e^(−0.11t).\n"
       "0.11 = λ+μ 이므로 약 9h마다 1/e씩 줄어 출발 기억이\n사라집니다. t→∞에서 두 모델은 같아집니다(1회차 52장).\n"
       "유한 t의 질문(과도)에서는 시작이 곧 답의 일부입니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "작동 시작 값은 1회차 실측 재인용 — 오늘 43장에서 같은 축에 다시 그립니다")
    note(s, "e^{-0.11·10}=0.332871, e^{-0.11·20}=0.110803 — 차이 열과 정확히 일치함을 보여주기.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "누적 보상 — 확률을 시간으로 적분", "8회차 보상의 시간 버전입니다")
    def_card(s, 0.55, 1.75, 7.3, 2.3, "누적 보상 (cumulative reward)",
             "구간 [0, s] 동안 보상을 쌓아 적분한 값 — 오늘은 P{#Up=1}(t)를 시간으로\n"
             "적분해 “첫 s시간의 기대 가동시간”을 얻습니다. 8회차가 marking의 점수라면\n"
             "오늘은 그 점수의 시간 면적입니다.",
             formula="∫₀ˢ P{#Up=1}(t) dt  =  기대 가동시간 (단위 h)")
    rows = [
        ["관점", "8회차 (정상상태)", "오늘 (과도·누적)"],
        ["재료", "π — 시간 무관 분포", "P(t) — 시간에 따른 확률"],
        ["연산", "π에 점수 곱해 합 (E{·})", "P(t)를 구간에 걸쳐 적분"],
        ["단위", "확률·대수", "시간 (h)"],
        ["예", "E{#Up}=1.803279 (9회차)", "∫₀¹⁰ = 3.577447h"],
    ]
    tbl(s, 8.15, 1.95, 4.65, rows, col_w=[1.1,1.8,1.85], size=10.5, row_h=0.62, bold_col0=True)
    rect(s, 0.55, 4.35, 7.3, 1.1, fill=GTINT, round_=0.05)
    tx(s, 0.8, 4.55, 6.8, 0.75,
       "왜 '기대 가동시간'인가 — 아주 짧은 dt 동안 작동하고 있을 확률이 P(t)이므로,\n"
       "그 기대 가동시간 조각은 P(t)·dt. 이 조각들을 0부터 s까지 쌓은 것이 적분입니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "Mercury 지표식은 시점 값을 줍니다 — 구간 적분은 우리가 곡선 데이터로 직접 수행합니다(28–29장)")
    note(s, "'보상의 적분'이라는 이름이 붙는 이유 설명. SLA의 I-COA 같은 실무 지표도 같은 정의(연구 사례).")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "수치 적분 — 곡선의 면적을 셈하는 법", "사다리꼴과 Simpson, 그리고 격자 간격")
    chip(s, 0.55, 1.62, "모식도")
    _curve_schematic(s, 0.7, 2.25, 5.7, 3.0, CVI, bands=10)
    tx(s, 0.7, 5.5, 5.7, 0.3, "사다리꼴 근사 — 곡선(파랑)을 10개 직선 구간(연회색)으로",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
    def_card(s, 6.85, 1.95, 6.0, 1.75, "사다리꼴 (trapezoid)",
             "이웃한 두 점을 직선으로 잇고 사다리꼴 넓이를 합합니다.\n곡선이 휜 만큼 오차가 남 — 오목한 오늘 곡선에서는 과소 추정.",
             formula="면적 ≈ Σ (P(tᵢ)+P(tᵢ₊₁))/2 · Δt", size=13)
    def_card(s, 6.85, 3.9, 6.0, 1.75, "Simpson",
             "점 세 개를 지나는 포물선으로 근사합니다(홀수 개 격자점 필요).\n"
             "같은 격자에서 오차가 훨씬 작습니다 — run_sample.py도 Simpson으로 검증합니다.",
             formula="면적 ≈ (Δt/3)·[P₀+4P₁+2P₂+…+Pₙ]", tint=GTINT,
             c=RGBColor(0x14,0x6A,0x3A), size=13)
    footer(s, "공통 규칙 — 격자 간격 Δt를 줄이면 두 방법 모두 참값에 수렴합니다(38장에서 실측으로 확인)")
    note(s, "공식 유도는 필요 없음 — '직선 vs 포물선'과 '간격을 줄이면 정확' 두 가지만 오늘의 도구.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "오늘의 지표 두 개 — 단위로 구분합니다", "같은 곡선, 다른 질문")
    cards = [
        ("시점 확률", "P{#Up=1}(t=10)", "0.606481", "단위 없음 (0…1)\n한 시점의 높이", PRIMARY),
        ("기대 가동시간", "∫₀¹⁰ P{#Up=1}(t) dt", "3.577447 h", "단위 h (시간)\n구간의 면적", ACCENT),
    ]
    for i, (t, f, v, d, c) in enumerate(cards):
        x = 0.55 + i*6.3
        rect(s, x, 2.0, 5.95, 2.7, fill=WHITE, line=c, lw=1.8, round_=0.06)
        tx(s, x+0.3, 2.22, 5.3, 0.4, t, size=16, bold=True, color=c)
        tx(s, x+0.3, 2.68, 5.3, 0.35, f, size=13, color=MUTED, font=F)
        tx(s, x+0.3, 3.1, 5.35, 0.7, v, size=30, bold=True, color=c, font=F)
        tx(s, x+0.3, 3.95, 5.35, 0.6, d, size=12, color=MUTED, leading=1.25)
    rect(s, 0.55, 5.05, 12.25, 1.25, fill=ATINT, round_=0.05)
    tx(s, 0.85, 5.27, 11.7, 0.85,
       "혼동 주의 — “작동 확률 0.606”과 “가동시간 3.58h”는 서로 다른 종류의 답입니다.\n"
       "확률은 10시간 '그 시점'의 상태를, 시간은 10시간 '동안'의 총량을 말합니다(30장 비교표).",
       size=13, color=TEXT, leading=1.35)
    note(s, "'10시간 뒤'와 '10시간 동안' — 한국어 전치사 하나의 차이가 지표 전체를 바꾼다는 포인트.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 시스템 정의", "장비 한 대 — 1회차 설정 그대로, 시작만 고장 상태")
    rect(s, 0.55, 1.8, 4.3, 3.3, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "시스템", size=15, bold=True, color=PRIMARY)
    rect(s, 1.5, 2.6, 2.4, 1.1, fill=WHITE, line=PRIMARY, lw=1.5)
    tx(s, 1.5, 2.85, 2.4, 0.5, "장비 1대\n(고장 상태에서 출발)", size=12.5, bold=True, color=INK,
       align=PP_ALIGN.CENTER, leading=1.2)
    tx(s, 0.85, 3.9, 3.7, 1.1,
       "고장이 나면 평균 10시간의 수리를 거쳐 복귀하고,\n다시 평균 100시간 작동합니다.\nt=0에 관측했더니 장비는 수리 중이었습니다.",
       size=12, color=MUTED, leading=1.3)
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["전이율", "λ (고장)", "작동 중 고장률", "0.01 /h (delay 100)"],
        ["전이율", "μ (수리)", "수리 완료율", "0.1 /h (delay 10)"],
        ["초기 marking", "M1 = (0, 1)", "고장(수리 중) 상태에서 출발", "Up 0, Down 1"],
        ["지표", "P{#Up=1}", "시점 t의 작동 확률", "t = 1…20h 관찰"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[1.5,1.5,2.7,2.2], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 5.3, 4.85, 7.4, 0.9,
       "왜 고장 시작인가 — 유지보수 관점의 실제 질문은 “고장 직후, 시스템은 언제쯤 회복되어 가는가”입니다.\n"
       "작동 시작의 곡선(처음부터 높음)은 42–44장에서 비교용으로 다시 등장합니다.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "이 표가 곧 모델 명세 — 1회차 13장과 delay·전이율이 완전히 동일합니다")
    note(s, "7장 표와 대응: 시작만 바꾸면 같은 파라미터로 다른 곡선. 유지보수 창구의 질문은 대부분 고장 직후 시점부터.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "두 상태와 0.11", "6회차 CTMC의 재방문 — λ+μ = 0.11")
    chip(s, 0.55, 1.62, "모식도")
    ctmc_chain(s, 0.7, 2.2, 5.9, 2.6,
               states=[("Up", 0.12, 0.5, False, False), ("Down", 0.88, 0.5, False, True)],
               arcs=[("Up", "Down", "λ = 0.01", 0.26), ("Down", "Up", "μ = 0.1", -0.26)],
               d=0.78, size=13)
    tx(s, 0.7, 4.55, 5.9, 0.4, "출발 = Down(초기 토큰) — 두 상태를 오가며 섞여 갑니다",
       size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    rows = [
        ["식", "값", "뜻"],
        ["λ + μ", "0.01 + 0.1 = 0.11 /h", "두 상태가 섞이는 총 속도"],
        ["시정수 1/(λ+μ)", "≈ 9.09 h", "출발 기억이 1/e로 줄어드는 시간"],
        ["정상값 π(Up)", "μ/(λ+μ) = 0.909091", "t→∞의 작동 확률 (7회차)"],
        ["초기 P(0)", "0 (고장 시작)", "t=0의 작동 확률"],
    ]
    tbl(s, 7.0, 2.2, 5.85, rows, col_w=[1.7,2.1,2.4], size=12, row_h=0.56, bold_col0=True)
    tx(s, 7.0, 5.1, 5.85, 0.9,
       "0.11은 오늘 계산 전체의 상수입니다 — P(t)의 지수, 곡선의 수렴 속도,\n두 시작의 차이 e^(−0.11t)(7장)가 모두 이 숫자 하나로 설명됩니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "λ+μ 합이 지수에 들어가는 까닭(융합 전이율)은 6회차에서 배움 — 오늘은 0.11을 상수로 가져다 씀.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "손계산 ① — P(t) 검산", "기준값 0.606481을 식으로 확인합니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 6.3, [
        ("정상값", "π = μ/(λ+μ) = 0.1/0.11\n= 0.909091"),
        ("과도 식", "P(t) = 0.909091·(1 − e^(−0.11t))\n(유도는 6회차 — 오늘은 검산용)"),
        ("t = 10 대입", "e^(−1.1) = 0.332871\n1 − 0.332871 = 0.667129"),
        ("결과", "0.909091 × 0.667129\n= 0.606481"),
    ], gap=1.05)
    rect(s, 7.15, 2.15, 5.65, 2.0, fill=GTINT, round_=0.06)
    tx(s, 7.4, 2.38, 5.15, 0.4, "경계 확인", size=14, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.4, 2.85, 5.2, 1.15,
       "t = 0 → 0.909091·(1−1) = 0  (고장 시작이므로)  o\nt → ∞ → 0.909091  (7회차 정상값)  o\n양 끝이 맞으면 식을 믿을 수 있습니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 7.15, 4.35, 5.65, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.4, 4.55, 5.2, 1.15,
       "다른 시점도 같은 식 — t=5: 0.909091(1−0.576950)\n= 0.384591,  t=20: 0.909091(1−0.110803) = 0.808361.\n"
       "이 세 값(5·10·20)이 실측 대조의 기준값입니다(34장).",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "e^(−1.1)=0.332871, e^(−0.55)=0.576950, e^(−2.2)=0.110803 — 계산기로 돌린 값")
    note(s, "식 유도 없이 '검산 도구'로만 사용(1회차 53장과 같은 태도). 실측 대조는 34장.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "손계산 ② — 적분 유도", "∫₀¹⁰ P dt = 3.577447h 까지 종이 위에서")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 6.3, [
        ("적분식", "∫₀¹⁰ 0.909091(1 − e^(−0.11t)) dt\n= 0.909091·[t + (e^(−0.11t)−1)/0.11]₀¹⁰"),
        ("대입", "= 0.909091·[10 + (0.332871−1)/0.11]\n= 0.909091·[10 − 6.064809]"),
        ("계산", "= 0.909091 × 3.935191\n= 3.577447"),
        ("단위", "확률(없음) × 시간(h) = h\n→ 첫 10h의 기대 가동시간"),
    ], gap=1.05)
    rect(s, 7.15, 2.15, 5.65, 1.9, fill=ATINT, round_=0.06)
    tx(s, 7.4, 2.38, 5.15, 0.4, "적분 규칙 회수", size=14, bold=True, color=AMBER)
    tx(s, 7.4, 2.85, 5.2, 1.1,
       "∫e^(−at) dt = −e^(−at)/a + C — 지수의 적분은\n지수를 계수로 나누고 부호를 바꿉니다.\n"
       "나머지는 사칙연산입니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 7.15, 4.25, 5.65, 1.6, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.4, 4.45, 5.2, 1.25,
       "감상 — 10시간 중 기대 가동시간 3.577h는 35.8%.\n"
       "t=0에 고장이라 0에서 출발했지만 수리(평균 10h)가\n빨라 초반에 확 오르는 곡선이 만든 면적입니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "이 3.577447이 오늘의 두 번째 기준값 — 수치 적분(38장)과 대조합니다")
    note(s, "미적분을 안 떠올리는 학생을 위해 29장에서 수치 적분이 같은 답을 내는지 이중으로 확인.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "경계 검산 — 상식으로 식 확인", "숫자를 믿기 전에 네 가지 점검")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["검산", "예상", "실제", "판정"],
        ["t=0 의 P", "0 (고장 상태 출발)", "0.909091·(1−1) = 0", "o"],
        ["t→∞ 의 P", "정상값 0.909091", "0.909091·(1−0) = 0.909091", "o"],
        ["적분 상한", "≤ 10h (확률 ≤ 1)", "3.577447 < 10", "o"],
        ["적분 하한", "≥ 0", "3.577447 > 0", "o"],
    ]
    tbl(s, 0.55, 2.0, 7.5, rows, col_w=[1.7,2.3,3.0,0.7], size=12.5, row_h=0.54, bold_col0=True)
    rect(s, 8.35, 2.0, 4.45, 2.8, fill=GTINT, round_=0.05)
    tx(s, 8.6, 2.22, 3.95, 0.4, "구간을 늘리면?", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.6, 2.68, 4.0, 1.9,
       "P(t)가 0.909091로 수렴하므로 구간 [0, s]의\n평균 작동 비중은 s가 커질수록\n0.909091에 가까워집니다.\n\n→ ∫₀ˢ P dt ≈ 0.909091·s (큰 s).\n이 직관은 45장 예측의 재료입니다.",
       size=12, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.05, 7.5, 1.2,
       "검산 관례(계획서) — 유도한 식은 경계값(t=0, ∞ / 상한·하한)으로 먼저 흔들어 봅니다.\n"
       "네 가지가 전부 상식과 일치하므로 P(t) 식과 3.577447h를 기준값으로 채택합니다.\n"
       "남은 일은 Mercury 실측이 같은 값을 주는지 확인하는 것입니다(32장~).",
       size=13, color=TEXT, leading=1.4)
    note(s, "경계 검산 4종은 어느 모델에나 쓰는 만능 검사. 학생에게 하나씩 맞춰보게 하기 좋음.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "종이 연습 — 표 채우기", "실행 전에 손으로 세 시점을 예약합니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["시점 t", "e^(−0.11t)", "P = 0.909091(1−e^(−0.11t))", "기대 가동시간 ∫₀ᵗ"],
        ["5 h", "0.576950", "□", "—"],
        ["10 h", "0.332871", "0.606481", "3.577447 h"],
        ["20 h", "□", "□", "□ (45장 예측 문제)"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.1,1.6,2.9,2.0], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.5, 7.5, 0.8,
       "정답 — t=5: 0.384591.  t=20: e^(−2.2)=0.110803, P=0.808361.\n"
       "빈칸을 먼저 채우고 33장 실측 표와 한 줄씩 대조합니다.",
       size=12.5, color=MUTED, leading=1.3)
    rect(s, 8.4, 2.0, 4.4, 3.2, fill=WHITE, line=LINE, lw=1.2, round_=0.04)
    tx(s, 8.65, 2.25, 3.9, 0.4, "강의 중 발화 — 질문 2개", size=14, bold=True, color=PRIMARY)
    tx(s, 8.65, 2.75, 3.95, 2.3,
       "질문 1 — t=0 직후의 곡선 기울기는\n얼마일까? (힌트: 처음 가능한 사건은?)\n\n"
       "질문 2 — P(t)=0.5가 되는 시점은\n5h와 10h 사이 어디쯤일까?\n\n(답은 35장 곡선 해석에서)",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "답1: 기울기 0.1=μ — Down에서 벗어나는 유일한 사건이 수리. 답2: 0.5 지점은 t≈7.5h(실측 표에서 확인).")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "예측 문제 ① — 격자를 촘촘히 하면", "적분값은 어디로 갈까요")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.0,
       "Q. 사다리꼴 적분을 1h 간격(11점)에서 0.1h 간격(101점)으로 촘촘히 하면\n적분값은 어떻게 될까요?",
       size=20, bold=True, color=INK, leading=1.3)
    opts = [
        ("① 커진다", "직선 근사가 늘어나며 면적이 참값을 넘어선다"),
        ("② 작아진다", "밴드가 얇아지면서 면적이 줄어든다"),
        ("③ 참값에 모인다", "간격을 줄이면 방법과 무관하게 3.577447h로 수렴"),
    ]
    for i, (t, d) in enumerate(opts):
        x = 0.55 + i*4.15
        rect(s, x, 3.85, 3.9, 1.25, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        tx(s, x+0.22, 4.03, 3.5, 0.4, t, size=14.5, bold=True, color=PRIMARY)
        tx(s, x+0.22, 4.42, 3.55, 0.6, d, size=11.5, color=MUTED, leading=1.2)
    tx(s, 0.55, 5.45, 12.2, 0.9,
       "힌트 — 곡선은 매끈합니다(지수함수). 밴드가 얇아지면 휜 부분이 사라지는 방향으로만 오차가 줄어듭니다.\n"
       "정답과 실제 숫자(1h 사다리꼴 → 0.1h Simpson의 수렴 표)는 38장에서 확인합니다.",
       size=13.5, color=TEXT, leading=1.35)
    note(s, "정답 ③ — 방법(사다리꼴/Simpson)·간격(1h/0.1h)을 바꿔도 3.577447로 모임. 9장 개념의 실측 버전.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "종이 체크리스트", "Mercury를 켜기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "상태"],
        ["모델", "1회차 장비 한 대 (Up, Down, Fail 100h, Repair 10h) — 변경 없음"],
        ["초기 marking", "(0, 1) 고장 시작 — 21장에서 입력"],
        ["기준값 P(t)", "t=5: 0.384591 / t=10: 0.606481 / t=20: 0.808361"],
        ["기준값 ∫₀¹⁰", "3.577447 h (14장 유도, 경계 검산 완료)"],
        ["관찰 계획", "시점 12개 · 곡선 0–60h · 세밀 격자 0.1h (19장)"],
    ]
    tbl(s, 0.55, 2.0, 7.5, rows, col_w=[1.9,5.8], size=12, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 5.15, 7.4, 1.5, [
        ("예측 기록", "10장 예측(단위 구분)과 17장 예측(수렴)을 적어 두고 각각 30·38장에서 회수"),
        ("준비 완료", "모델 수정은 marking 하나 — 조작은 짧고 읽기가 깁니다(9회차와 같은 리듬)"),
    ], size=13, gap=9)
    rect(s, 8.35, 2.0, 4.45, 3.0, fill=GTINT, round_=0.05)
    tx(s, 8.6, 2.25, 3.95, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.6, 2.7, 4.0, 2.2,
       "[v] 과도 vs 정상 질문 구분 (6장)\n[v] 초기 marking 영향 이해 (7장)\n[v] P(t)·∫ 기준값 유도 (13–14장)\n[v] 경계 검산 4종 통과 (15장)\n[v] 수렴 예측 기록 (17장)",
       size=12, color=TEXT, font=F, leading=1.5)
    note(s, "여기까지 약 50분. 뒤는 GUI 창 정독(21–27장)과 실행·적분(32–41장).")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "관찰 계획 설계", "어떤 시점을, 몇 개나 실행할 것인가")
    rows = [
        ["실행", "관찰 대상", "시점/격자", "목적"],
        ["① 시점 실행 (Point)", "P{#Up=1}", "t = 1…10, 15, 20h (12점)", "기준값 대조의 기본 표"],
        ["② 곡선 실행 (Curve)", "P{#Up=1}", "0…40h 1h, 40…60h 2h 간격 (51점)", "곡선 형태·수렴 확인, 적분 재료"],
        ["③ 세밀 격자", "P{#Up=1}", "0…10h, 0.1h 간격 (101점)", "적분 수렴 실험(17장 예측)"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.6,1.8,3.4,3.2], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.4, 12.2, 0.5,
       "세 실행은 같은 모델, 같은 지표 — 다른 것은 '어디를 관찰하는가'뿐입니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 4.95, 12.2, 1.1,
       "GUI에서는 Transient Analysis 창의 Time과 Point/Curve 설정(22–25장)이 이 표를 그대로 반영합니다.\n"
       "CLI에서는 시점 목록이 든 for 루프 세 벌(31장 .mry)로 같은 것을 실행합니다. ③의 세밀 격자는 적분\n수렴을 보여 주기 위한 실행입니다(검산 관례: 수치 적분은 간격을 줄인 변화를 기록).",
       size=13, color=MUTED, leading=1.4)
    footer(s, "시점 목록은 계획서 기준(1–10 연속 + 15, 20) — 9.09h 시정수의 배수를 고르면 수렴이 잘 보입니다")
    note(s, "'관찰 설계'도 실험 설계라는 점 — 9회차 비교 설계와 짝을 이루는 오늘의 설계 축.")

# ---------- D. 설계 + Mercury 조작 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "계획서의 시범 구성 8단계를 오늘 21–30장에서 그대로 밟습니다")
    steps = [("초기 marking", "Place Properties\n(0,1) 확인", 21),
             ("Transient 창", "창 전체 구조\n정독", 22),
             ("Point 실행", "시점 10h,\nprecision", 23),
             ("Curve 실행", "곡선 파일\n출력·차트", 25),
             ("적분·비교", "사다리꼴→Simpson\n지표 비교표", 28)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*2.55
        rect(s, x, 2.3, 2.3, 1.9, fill=TINT, round_=0.08)
        badge(s, x+0.93, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.12, 2.1, 0.35, t, size=13, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.44, 2.1, 0.65, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
        if i < 4:
            arrow(s, x+2.32, 3.25, x+2.54, 3.25, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.6, 12.2, 0.4,
       "이 회차의 실습 형식을 확정하는 시범 — 실행 '창'을 장마다 하나씩 정독합니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.15, 12.2, 0.9,
       "11–16회차의 해석·시뮬레이션 창 설명도 같은 형식(창 전체 → 설정 확대 → 결과 → 대조)으로 이어집니다.\n"
       "왼쪽 번호 = 이 덱의 해당 슬라이드. CLI 실행(31–32장)은 같은 관찰의 기록용 두 번째 경로입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "계획서 '시범 구성 36–43장' 표가 오늘 덱의 뼈대. 강사는 이 10장을 창을 띄운 채 따라간다.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "① Place Properties — 초기 marking (0,1)", "오늘의 유일한 모델 수정")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig49_place_props.png", 0.7, 2.0, 4.9, 3.3)
    tx(s, 0.7, 5.45, 4.9, 0.3, "Properties of Places (공식 매뉴얼 Figure 49)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["항목", "내용"],
        ["어디를", "place Down 더블클릭 (또는 우클릭 → Properties)"],
        ["무엇을", "Down Marking = 1, Up Marking = 0"],
        ["무슨 뜻", "관측 시작(t=0)에 장비가 수리 중 — 고장 시작"],
        ["어디서 확인", "Down 원에 점 1개, Up은 빈 원 (1회차 47장과 같은 절차)"],
    ]
    tbl(s, 6.0, 2.0, 6.85, rows, col_w=[1.5,5.3], size=12, row_h=0.62, bold_col0=True)
    rect(s, 6.0, 5.35, 6.85, 1.05, fill=GTINT, round_=0.05)
    tx(s, 6.25, 5.55, 6.4, 0.7,
       "30초 실험 — marking 두 칸만 바꾸면 작동 시작 모델이 됩니다(1회차 47장).\n"
       "이 가벼움이 '초기 marking이 과도 해석의 입력'이라는 사실을 보여줍니다.",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "계획서 시범 36장: '고장 place의 초기 토큰이 1개임을 확인'. GUI 값 확인이 본체, 수정은 부속.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "② Transient Analysis 창 전체", "메뉴 경로와 창의 구조를 먼저 읽습니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 0.7, 2.0, 4.4, 4.5)
    tx(s, 0.7, 6.55, 4.4, 0.3, "Transient Analysis 창 (공식 매뉴얼 Figure 94)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["영역", "내용", "오늘 값"],
        ["여는 법", "Evaluate → SPN Evaluation → Transient Analysis", "—"],
        ["Method", "Uniformization / Runge-Kutta", "Uniformization"],
        ["Time", "관찰 시점 (기본 100)", "10 → 60 등"],
        ["Precision", "결과 정밀도 (기본 10⁻⁷)", "기본값 그대로"],
        ["Point / Curve", "한 시점만 / 0부터 Time까지 전부", "23장 · 25장"],
        ["Results", "창 하단 텍스트 영역", "24장에서 읽음"],
    ]
    tbl(s, 5.55, 2.05, 7.3, rows, col_w=[1.5,4.1,1.7], size=11, row_h=0.62, bold_col0=True)
    tx(s, 5.55, 6.35, 7.25, 0.6,
       "Uniformization은 반복 알고리즘 — 실행 시간이 입력 시간에 비례합니다(매뉴얼).\n"
       "결과는 창에 표시되고 파일로도 남습니다(26장).",
       size=12, color=MUTED, leading=1.3)
    footer(s, "매뉴얼 Figure 94 — 1회차 48장에서 잠깐 본 창을 오늘 처음부터 끝까지 사용합니다")
    note(s, "계획서 시범 37장. 창 영역 이름(콤보·Time·Precision·Point/Curve·Results)을 확정하는 장.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "③ Point 설정 확대", "관찰 시점 10h, 정밀도 10⁻⁷")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 0.7, 2.0, 5.4, 4.5)
    tx(s, 0.7, 6.55, 5.4, 0.3, "같은 창 — 이번엔 입력값에 집중 (매뉴얼 Figure 94)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "값", "의미"],
        ["Metric", "P{#Up=1}", "작동 확률 지표 선택"],
        ["Time", "10", "관찰 시점 t=10h (단위는 프로젝트의 h)"],
        ["Precision", "0.0000001", "10⁻⁷ — 출력 자릿수의 근거"],
        ["Method", "Uniformization", "수치해석(기본)"],
        ["실행", "Run 버튼", "결과가 하단 Results에 표시"],
    ]
    tbl(s, 6.55, 2.1, 6.3, rows, col_w=[1.4,1.9,3.0], size=12, row_h=0.6, bold_col0=True)
    tx(s, 6.55, 5.9, 6.3, 0.8,
       "Time의 단위는 창이 알려주지 않습니다 — delay를 h로 적었으므로 10은 10h.\n"
       "다른 시점을 보려면 Time을 고치고 Run을 반복(1회차 관찰 방식).",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "계획서 시범 38장: '관찰 시점 10시간에 해당하는 입력값과 precision을 표시'. 창 확대는 동일 Figure 재사용.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "④ 시점 결과 읽기", "0.606480812 — 기준값과 대조합니다")
    chip(s, 0.55, 1.62, "실행값")
    stat(s, 0.55, 2.05, 5.4, "0.606480812", "실측(t=10h) — 기준 0.606481과 6자리 일치",
         color=ACCENT, size=32, lsize=13)
    rows = [
        ["항목", "값", "비고"],
        ["해석 기준값", "0.606481", "13장 손계산 (0.909091·0.667129)"],
        ["실제 실행값", "0.606480812", "CLI points_down t=10 실측과 동일"],
        ["절대 오차", "≈ 1.9×10⁻⁷", "Precision 10⁻⁷과 같은 자릿수"],
    ]
    tbl(s, 6.35, 2.1, 6.5, rows, col_w=[2.0,2.0,2.7], size=12.5, row_h=0.6, bold_col0=True)
    rect(s, 0.55, 3.75, 5.4, 2.55, fill=GTINT, round_=0.05)
    tx(s, 0.8, 3.97, 4.9, 0.4, "결과가 놓이는 곳", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 0.8, 4.42, 4.95, 1.75,
       "GUI — Results 텍스트 영역의 해당 지표 줄.\n\nCLI — RESULT,ptd,10,0.606480812\n(33장 표 · stdout 원본).\n\n두 경로가 같은 값 — 오늘은\n기록이 남는 CLI 표를 근거로 씁니다.",
       size=12, color=TEXT, leading=1.35)
    tx(s, 6.35, 4.5, 6.5, 1.7,
       "읽는 법 — “고장 직후 10시간 뒤 장비가 작동하고 있을 확률은 약 60.6%”.\n"
       "아직 정상값(0.909091)의 2/3 수준 — 회복이 진행 중이라는 뜻입니다.\n"
       "같은 시점의 작동 시작 값은 0.939352(7장) — 시작 marking의 차이가 그대로 보입니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "계획서 시범 39장. '0.606480812 vs 기준 0.606481' 대조가 이 장의 전부 — 오차 출처는 수치 정밀도.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "⑤ Curve 설정 확대", "중간 시점 전부를 한 번에 얻는 설정")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 0.7, 2.0, 5.4, 4.5)
    tx(s, 0.7, 6.55, 5.4, 0.3, "같은 창 — Point(기본) 대신 Curve 선택 (매뉴얼 Figure 94)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["항목", "Point (기본)", "Curve"],
        ["결과", "입력한 시점 하나의 값", "0부터 Time까지 모든 중간 값"],
        ["출력", "창의 Results 영역", "텍스트 파일 (다음 장)"],
        ["Time 의미", "관찰 '시점'", "관찰 '끝' — 0…Time 기록"],
        ["쓰는 곳", "기준값 대조(24장)", "곡선 차트(27장)·적분(28장)"],
    ]
    tbl(s, 6.55, 2.1, 6.3, rows, col_w=[1.5,2.2,2.6], size=12, row_h=0.6, bold_col0=True)
    tx(s, 6.55, 5.35, 6.3, 1.3,
       "매뉴얼 — “Curve analysis writes in a plain text file all measures values\n"
       "computed in intermediate steps from time equals zero until the specified time.”\n"
       "우리 실습의 curve_down(0…60h)·grid_fine(0…10h, 0.1h)이 이 설정의 CLI 버전입니다.",
       size=12, color=MUTED, leading=1.35)
    note(s, "계획서 시범 40장. Point/Curve는 라디오 선택 — 곡선을 키면 파일이 생긴다는 점이 첫 정보.")

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "⑥-1 곡선 출력 파일", "실행 결과는 파일로도 남습니다 — 실제 파일 발췌")
    chip(s, 0.55, 1.62, "실행값")
    lines = open(f"{RUN}/results/T-TransientAnalysis.txt").read().splitlines()
    head = [ln.replace("\t", "  ") for ln in lines[:4]]
    tail = [ln.replace("\t", "  ") for ln in lines[-2:]]
    code_block(s, 0.55, 1.95, 6.9, 2.9,
               [[(ln, "E8EDF2")] for ln in head] +
               [[("  ...  (0.1h 간격 101행)", "8FA8BC")]] +
               [[(ln, "E8EDF2")] for ln in tail],
               size=11, title="results/T-TransientAnalysis.txt (실제 파일 — Curve 실행 결과)")
    rows = [
        ["규칙", "내용"],
        ["파일 이름", "프로젝트 이름 + “-TransientAnalysis.txt”"],
        ["첫 줄", "해석 방법 — Uniformization"],
        ["둘째 줄", "열 머리 — Time  P{#Up=1}"],
        ["내용", "0…10h, 0.1h 간격 101행 (grid_fine 실행과 동일)"],
    ]
    tbl(s, 7.8, 2.0, 5.05, rows, col_w=[1.3,3.7], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 7.8, 5.0, 5.0, 1.4,
       "매뉴얼 규칙 그대로 — “a plain text file having the filename\n"
       "of the project appended with the -TransientAnalysis.txt suffix”.\n"
       "이 파일이 오늘 적분(28–29장)의 원재료입니다.",
       size=12, color=MUTED, leading=1.35)
    tx(s, 0.55, 5.05, 6.9, 1.2,
       "관찰 — t=10 행의 0.606480812는 24장 시점 결과와 동일합니다.\n"
       "Point가 한 줄, Curve가 101줄 — 같은 해석의 두 가지 '인쇄'일 뿐입니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "실제 파일을 강의 중 에디터로 열어 보면 좋음. CLI의 grid_fine stdout과 값이 같음(37장 교차 검증).")
