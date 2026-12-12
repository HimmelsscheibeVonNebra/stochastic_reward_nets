# -*- coding: utf-8 -*-
"""14회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 실측값 (results/*_stdout.txt 원본) — P{#Done=1} = 완료 CDF
EXP = [(5.0, 0.39346930700000005), (10.0, 0.632120531), (20.0, 0.864664732), (40.0, 0.981684404)]
ERL = [(5.0, 0.264241094), (10.0, 0.593994153), (20.0, 0.9084218660000001), (40.0, 0.9969809150000001)]

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    GREY = RGBColor(0x9F, 0xB4, 0xC6)
    # 모티프: 두 수리 경로 — 1단계(10h) vs 2단계(5h+5h)
    tx(s, 7.5, 1.7, 2.5, 0.35, "지수 1단계", size=12.5, bold=True, color=LGREEN, align=PP_ALIGN.CENTER)
    pn_model(s, 7.4, 2.15, 5.2, 1.35,
             places=[("Down", 0.06, 0.5, 1), ("Done", 0.94, 0.5, 0)],
             transitions=[("R", 0.5, 0.5, "timed", None)],
             arcs=[("Down", "R", "io", "10h"), ("R", "Done", "io", None)],
             place_d=0.44, size=9)
    tx(s, 7.5, 4.0, 2.5, 0.35, "Erlang 2단계", size=12.5, bold=True, color=LGREEN, align=PP_ALIGN.CENTER)
    pn_model(s, 7.4, 4.45, 5.2, 1.35,
             places=[("Down", 0.05, 0.5, 1), ("Mid", 0.5, 0.5, 0), ("Done", 0.95, 0.5, 0)],
             transitions=[("S1", 0.27, 0.5, "timed", None), ("S2", 0.73, 0.5, "timed", None)],
             arcs=[("Down", "S1", "io", "5h"), ("S1", "Mid", "io", None),
                   ("Mid", "S2", "io", "5h"), ("S2", "Done", "io", None)],
             place_d=0.4, size=9)
    tx(s, 7.4, 5.95, 5.2, 0.35, "둘 다 평균 10h — 그래서 오늘의 질문이 생깁니다",
       size=11.5, color=GREY, align=PP_ALIGN.CENTER)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 14회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.7, 2.1, "평균이 같은\n지수·Erlang 수리", size=36, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.2, 6.3, 0.9,
       "평균 10h인 수리가 두 가지입니다 — 지수 한 단계(10h)와 지수 두 단계(5h+5h).\n"
       "어느 쪽이 더 빠를까? 이 질문 자체가 함정입니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": GREY}),
        (" 180분 · ", {"color": GREY}),
        ("실습 패키지 mercury-srn", {"color": GREY})], size=12.5)
    note(s, "표지 두 그림이 오늘 전체. '어느 쪽이 빠른가'에 대해 정답이 없음을 첫 5분 안에 깨뜨리는 것이 오늘 수업의 설계.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.6, 1.6,
       "“수리 시간의 평균이 둘 다 10시간이다.\n어느 설계가 더 좋은가 —\n이 질문에 답이 없다면, 무엇을 더 물어야 하는가?”",
       size=22, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 4.0, 7.2, 2.3, [
        ("오늘의 산출물 ①", "두 수리 모델 — exp_repair(10h 1단계) vs erlang2_repair(5h+5h 2단계)"),
        ("오늘의 산출물 ②", "완료 CDF 대조 — t=5·10·20·40h에서 크기가 뒤집히는 것을 실측"),
        ("오늘의 산출물 ③", "SLA 관점 — 기한 S를 정하는 순간 '더 좋은 쪽'이 달라지는 구조"),
    ], size=15, gap=12)
    rect(s, 8.3, 2.0, 4.55, 3.7, fill=ATINT, round_=0.06)
    tx(s, 8.55, 2.25, 4.05, 0.4, "미리 보는 결과", size=14.5, bold=True, color=AMBER)
    tx(s, 8.55, 2.75, 4.1, 2.8,
       "t=5h   지수 0.393 > Erlang 0.264\n"
       "t=10h 지수 0.632 > Erlang 0.594\n"
       "t=20h Erlang 0.908 > 지수 0.865\n"
       "t=40h Erlang 0.997 > 지수 0.982\n\n"
       "10h와 20h 사이에서 순서가 뒤집힙니다\n(교차점 t≈12.5h).",
       size=13, color=TEXT, leading=1.4)
    note(s, "'답이 없는 질문'에서 '질문을 바꾸는 것(기한 S를 정하자)'이 오늘의 사고 흐름 — SLA 프레임 도입.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("같은 평균, 다른 분포", "평균이 같아도 완료시간 분포가 달라짐을 보인다"),
        ("변동성(CV)의 언어", "지수 CV=1, Erlang-2 CV=1/√2 — 분포를 요약하는 두 번째 숫자"),
        ("위상형 모델링", "지수 단계의 직렬 조합으로 일반적 분포를 만든다"),
        ("CDF 대조와 교차점", "두 CDF가 기한에 따라 우열을 바꾸는 것을 실측·검산한다"),
        ("SLA 기한 설계", "기한 S가 정책 선택을 바꾼다는 실무 교훈을 얻는다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — '평균만으로 요약할 수 없다'는 근거 제시는 과제·프로젝트 전반의 서술 기준이 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 2(CV)가 오늘의 새 어휘. 7회차에서 쓴 '10/11' 같은 평균 기반 결론이 분포를 숨긴다는 반성에서 출발.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "가져올 것, 새로 배울 것")
    cols = [
        ("가져올 것", PRIMARY, TINT, [
            ("2회차 지수·무기억", "timed 전이=지수, delay=평균시간"),
            ("11회차 CDF", "F(t)=1−e^(−λt) — 첫 사건 누적확률"),
            ("10회차 transient", "같은 지표·같은 시점 비교 관례"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("Erlang(위상형)", "지수 단계의 직렬 조합 — Mid place 추가"),
            ("CV(변동계수)", "σ/μ — 평균 다음의 두 번째 요약 숫자"),
            ("완료 CDF 비교", "P{#Done=1}로 두 수리의 우열을 시점별로"),
            ("교차점", "두 CDF가 만나는 기한 — 정책이 바뀌는 지점"),
        ]),
        ("오늘 쓰지 않는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("시뮬레이션", "12·13회차 완결 — 오늘은 수치해석"),
            ("Coxian(병렬 위상)", "일반 위상형은 심화 — 오늘은 직렬만"),
        ]),
    ]
    xw = [(0.55, 4.0), (4.8, 4.5), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=12.5, gap=9, dot=c)
    note(s, "'지수 단계 조합도 CTMC 안'임을 미리 심어 두면 46장(수치해석 연결)이 자연스러움. 2회차 무기억 가정이 43장에서 회수됨.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델 미리 보기", "두 net, 같은 출발과 도착, 다른 중간")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.7, 2.1, 5.8, 1.6,
             places=[("Down", 0.07, 0.5, 1), ("Done", 0.93, 0.5, 0)],
             transitions=[("R", 0.5, 0.5, "timed", "R — 지수 10h")],
             arcs=[("Down", "R", "io", None), ("R", "Done", "io", None)],
             place_d=0.5, size=10)
    tx(s, 0.7, 3.75, 5.8, 0.35, "① exp_repair — 1단계", size=13.5, bold=True,
       color=PRIMARY, align=PP_ALIGN.CENTER)
    pn_model(s, 0.7, 4.35, 5.8, 1.6,
             places=[("Down", 0.05, 0.5, 1), ("Mid", 0.5, 0.5, 0), ("Done", 0.95, 0.5, 0)],
             transitions=[("S1", 0.27, 0.5, "timed", None), ("S2", 0.73, 0.5, "timed", None)],
             arcs=[("Down", "S1", "io", "5h"), ("S1", "Mid", "io", None),
                   ("Mid", "S2", "io", "5h"), ("S2", "Done", "io", None)],
             place_d=0.44, size=10)
    tx(s, 0.7, 6.0, 5.8, 0.35, "② erlang2_repair — 2단계(5h+5h)", size=13.5, bold=True,
       color=PRIMARY, align=PP_ALIGN.CENTER)
    rows = [
        ["항목", "① 지수", "② Erlang-2"],
        ["구조", "Down→R→Done", "Down→S1→Mid→S2→Done"],
        ["단계 수", "1 (10h)", "2 (5h+5h)"],
        ["평균", "10 h", "10 h (5+5)"],
        ["지표", "P{#Done=1}", "P{#Done=1} (동일)"],
        ["초기", "Down=1 — 고장 상태 시작", "(1, 0, 0)"],
    ]
    tbl(s, 6.9, 2.1, 5.9, rows, col_w=[1.0,2.3,2.6], size=12, row_h=0.52, bold_col0=True)
    tx(s, 6.9, 5.35, 5.9, 0.8,
       "관찰 조건까지 통일 — 같은 지표, 같은 시점(5·10·20·40h).\n"
       "다른 것은 '중간 구조'뿐입니다. 통제된 비교의 전형입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "두 모델의 출발·도착·지표·시점이 같고 구조만 다르다는 점이 '분포의 차이'를 깨끗하게 격리함.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "같은 평균, 다른 분포", "요약 숫자 하나가 전부가 아닙니다")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "평균이 같은 두 수리",
             "지수(평균 10h) 한 단계와, 지수(평균 5h) 두 단계의 합 — 둘 다 전체 수리시간의\n"
             "평균은 10h입니다. 하지만 '어떻게 10h가 되는가'의 생김새가 다릅니다.",
             formula="E[T₁]=10h,   E[T₂]=E[X]+E[Y]=5+5=10h")
    rows = [
        ["관찰 대상", "① 지수 10h", "② Erlang-2 (5+5)"],
        ["빨리 끝날 수 있나", "있다 — 매우 짧은 완료 가능", "거의 없다 — 두 단계를 다 거쳐야"],
        ["오래 끌 수 있나", "있다 — 무거운 꼬리", "드물다 — 꼬리가 가벼움"],
        ["평균", "10h", "10h"],
        ["느낌", "변덕스러움", "예측 가능함"],
    ]
    tbl(s, 7.0, 1.95, 5.85, rows, col_w=[1.6,2.0,2.25], size=11.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.35, 6.3, 1.8,
       "'어떻게'가 왜 중요한가 —\n"
       "•  SLA(기한 S 안에 끝낼 확률)는 평균이 아니라 분포 전체에서 나옵니다\n"
       "•  같은 평균을 유지하면서 분포를 바꾸는 것이 위상형(phase-type) 모델링입니다\n"
       "•  오늘은 그 가장 단순한 예: 단계를 둘로 쪼개 변동을 줄입니다",
       size=13, color=TEXT, leading=1.45)
    footer(s, "2회차 무기억 이야기의 속편 — '모든 timed 전이가 지수'라는 가정의 영향을 처음으로 정량적으로 봅니다")
    note(s, "'평균 유지 + 분포 변경'이 오늘 조작의 전부. SLA 단어는 여기서 한 번 뿌리고 42장에서 본격화.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "변동성 — CV", "평균 다음의 두 번째 요약 숫자")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "변동계수 CV = σ/μ",
             "표준편차를 평균으로 나눈 값 — '상대적인 흔들림'의 크기입니다.\n"
             "평균이 같은 두 분포를 비교할 때 쓰는 표준 어휘입니다.",
             formula="CV = σ/μ   (지수는 항상 CV=1)")
    rows = [
        ["모델", "평균 μ", "표준편차 σ", "CV"],
        ["지수(10h)", "10 h", "10 h", "1"],
        ["Erlang-2(5+5)", "10 h", "√50 ≈ 7.07 h", "1/√2 ≈ 0.707"],
        ["(참고) k단계", "10 h", "10/√k h", "1/√k"],
    ]
    tbl(s, 7.0, 1.95, 5.85, rows, col_w=[1.8,1.2,1.9,1.4], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 7.0, 4.45, 5.85, 1.5,
       "읽는 법 — CV가 작을수록 완료시간이 평균 근처에 몰립니다.\n"
       "Erlang-2는 지수의 70% 흔들림 — '단계를 나누면 변동이 줄어든다'는\n"
       "위상형 모델링의 기본 효과입니다(σ 계산은 16장).",
       size=13, color=TEXT, leading=1.35)
    tx(s, 0.55, 4.35, 6.3, 1.8,
       "왜 지수는 CV=1인가 —\n"
       "지수분포는 σ=μ=1/λ가 항상 같습니다.\n"
       "그래서 '지수 가정'은 '변동이 그만큼 크다'는 가정이기도 합니다.\n"
       "실제 수리 데이터는 보통 CV<1 — 43장에서 실측 사례로 회수합니다.",
       size=13, color=TEXT, leading=1.45)
    footer(s, "σ(Erlang-2)=√(5²+5²)=√50 — 독립 지수의 분산은 더해짐(16장 유도)")
    note(s, "CV=1이 '지수의 서명'이라는 관점이 오늘의 두 번째 큰 개념. 43장(실측 CV 작음)과 짝.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "초반(짧은 기한) — 지수가 이깁니다", "두 단계는 최소 비용이 두 배입니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.2, 6.1, [
        ("아주 짧은 t", "완료하려면 전체 단계를 다 끝내야 함"),
        ("지수 1단계", "F(t) ≈ λt — t에 비례해 자람\n(t=0 근처 기울기 1/10)"),
        ("Erlang 2단계", "F(t) ≈ (t/5)²/2 — t의 제곱으로 자람"),
        ("결과", "초반엔 지수가 앞섬\n실측: t=5h 0.393 vs 0.264"),
    ], gap=1.15)
    rect(s, 7.0, 2.15, 5.85, 2.4, fill=TINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "직관 — 최소 작업량", size=14.5, bold=True, color=PRIMARY)
    tx(s, 7.3, 2.85, 5.3, 1.6,
       "Erlang-2는 아무리 운이 좋아도 두 단계(각각 평균 5h)를\n"
       "거쳐야 합니다. 5h 안에 끝날 '행운'의 여지가 지수보다 작습니다.\n"
       "짧은 기한의 SLA에서는 이 최소 비용이 결정적입니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 6.7, 12.2, 0.9,
       "실측 미리보기 — t=5h: 지수 0.393469 / Erlang 0.264241, t=10h: 0.632121 / 0.593994.\n"
       "짧은 기한 두 시점 모두 지수가 이기지만, t=10h에서 격차는 0.129→0.038로 좁아집니다 — 역전 준비 중.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'초반 기울기' 비교는 33장 차트에서 눈으로 재확인. 제곱으로 시작하는 CDF의 느린 출발이 시각적 포인트.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "후반(넉넉한 기한) — Erlang이 이깁니다", "꼬리가 가벼운 쪽이 먼저 끝냅니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.2, 6.1, [
        ("큰 t에서 남는 것", "아직 안 끝난 확률 S(t)=1−F(t)"),
        ("지수 꼬리", "e^(−t/10) — 느리게 소멸\n(무기억: 한번 늦으면 계속 늦음)"),
        ("Erlang-2 꼬리", "e^(−t/5)(1+t/5) — 빠르게 소멸"),
        ("결과", "후반엔 Erlang이 앞섬\n실측: t=20h 0.908 vs 0.865"),
    ], gap=1.15)
    rect(s, 7.0, 2.15, 5.85, 2.4, fill=GTINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "직관 — 꼬리의 무게", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.3, 2.85, 5.3, 1.6,
       "지수는 '평균의 두 배가 넘게 끌리는' 일이 e^(−2)≈13.5%나 됩니다.\n"
       "Erlang-2는 변동이 작아 평균 근처에 몰리므로 20h 안에 90%를 끝냅니다.\n"
       "넉넉한 기한의 SLA에서는 꼬리가 곧 신뢰입니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 6.7, 12.2, 0.9,
       "실측 미리보기 — t=20h: Erlang 0.908422 / 지수 0.864665, t=40h: 0.996981 / 0.981684.\n"
       "순서가 완전히 뒤집혔습니다. 그렇다면 경계는 어디일까 — 다음 장이 오늘의 하이라이트입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "지수 꼬리 e^(-2) 13.5%는 2회차·11회차에서 본 값(0.135)의 재등장 — 연결해 주면 좋음.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "교차점과 오늘의 교훈", "기한이 답을 정합니다")
    rect(s, 0.55, 1.85, 6.0, 2.4, fill=ATINT, round_=0.06)
    tx(s, 0.85, 2.08, 5.5, 0.4, "교차점 t* ≈ 12.5h", size=15.5, bold=True, color=AMBER)
    tx(s, 0.85, 2.6, 5.5, 1.55,
       "t < t* (짧은 기한): 지수가 유리\n"
       "t > t* (넉넉한 기한): Erlang이 유리\n"
       "t*는 평균 10h의 약 1.25배 지점입니다.\n"
       "계산과 그림은 33·34장에서.",
       size=14, color=TEXT, leading=1.45)
    rect(s, 6.85, 1.85, 5.95, 2.4, fill=GTINT, round_=0.06)
    tx(s, 7.15, 2.08, 5.4, 0.4, "오늘의 교훈", size=15.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.15, 2.6, 5.4, 1.55,
       "“평균만으로 시스템을 요약할 수 없다.”\n\n"
       "어느 쪽이 좋은지는 기한(질문)이 정하고,\n"
       "모델(분포)은 그 답을 결정짓는 재료일 뿐입니다.",
       size=14, color=TEXT, leading=1.45)
    tx(s, 0.55, 4.6, 12.2, 0.5,
       "'더 좋은 수리'라는 질문은 완성되지 않은 질문입니다 — '기한 S 안에 끝날 확률'로 번역해야 비로소 답이 생깁니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.25, 12.2, 0.9,
       "이 번역(F(S) 질문화)은 15회차(대기열), 17회차(설계 비교)에서도 똑같이 쓰입니다.\n"
       "오늘 몸에 붙이는 것이 F(S) 프레임입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "교차점 존재를 먼저 선언하고 계산은 뒤에(33·34장) — '그림 먼저, 숫자 나중'의 구성. F(S) 용어는 계획서 수학 정의와 일치.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실험 설계", "질문을 F(S)로 번역합니다")
    rect(s, 0.55, 1.8, 4.3, 3.5, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "실험 설계", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 3.75, 2.6,
       "질문 — 기한 S 안에 수리가\n끝날 확률 F(S)는?\n\n"
       "모델 — 두 수리(평균 모두 10h)\n\n"
       "관찰 — S=5·10·20·40h\n4개 시점, 지표는 P{#Done=1}",
       size=13, color=TEXT, leading=1.4)
    rows = [
        ["요소", "① exp_repair", "② erlang2_repair"],
        ["전이", "R (지수 10h) 1개", "S1·S2 (지수 5h) 2개"],
        ["place", "Down, Done 2개", "Down, Mid, Done 3개"],
        ["초기", "(1, 0)", "(1, 0, 0)"],
        ["지표", "P{#Done=1}", "P{#Done=1} — 동일"],
        ["시점", "5, 10, 20, 40 h", "5, 10, 20, 40 h — 동일"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[0.9,2.9,3.4], size=12, row_h=0.5, bold_col0=True)
    tx(s, 5.3, 5.15, 7.4, 0.8,
       "완료 후 정지(흡수 Done) — 두 모델 모두 '수리가 끝난 뒤'는 논외입니다.\n"
       "11회차와 같은 흡수 골격에 수리시간 분포만 얹은 형태입니다.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "두 모델 모두 고장 상태(Down=1)에서 시작 — 13회차와 같은 발상, 지표는 확률이 아니라 완료 CDF")
    note(s, "'같은 지표·같은 시점' 원칙이 우열 비교의 전제 — 5장 표와 짝. 시점 4개는 짧은 기한 2개+넉넉한 기한 2개.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "두 모델의 구조", "그림 먼저 — 그다음 숫자")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.7, 2.2, 5.7, 1.8,
             places=[("Down", 0.07, 0.5, 1), ("Done", 0.93, 0.5, 0)],
             transitions=[("R", 0.5, 0.5, "timed", "10h")],
             arcs=[("Down", "R", "io", None), ("R", "Done", "io", None)],
             place_d=0.52, size=11)
    tx(s, 0.7, 4.0, 5.7, 0.35, "① 지수 — 한 번에 끝남", size=13.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    pn_model(s, 0.7, 4.55, 5.7, 1.8,
             places=[("Down", 0.05, 0.5, 1), ("Mid", 0.5, 0.5, 0), ("Done", 0.95, 0.5, 0)],
             transitions=[("S1", 0.27, 0.5, "timed", None), ("S2", 0.73, 0.5, "timed", None)],
             arcs=[("Down", "S1", "io", "5h"), ("S1", "Mid", "io", None),
                   ("Mid", "S2", "io", "5h"), ("S2", "Done", "io", None)],
             place_d=0.46, size=11)
    tx(s, 0.7, 6.4, 5.7, 0.35, "② Erlang-2 — Mid를 반드시 거침", size=13.5, bold=True,
       color=PRIMARY, align=PP_ALIGN.CENTER)
    bullets(s, 6.85, 2.3, 6.0, 3.6, [
        ("Mid의 의미", "수리의 '전 절반' — 토큰이 잠시 머무는 중간 상태"),
        ("순서 강제", "Down→Mid→Done 한 길 — 절반을 건너뛸 수 없음"),
        ("rate 환산", "각 단계 delay=5h → rate 0.2 h⁻¹ (2회차 관례)"),
        ("합의 평균", "5h+5h=10h — 다음 장 유도"),
        ("CTMC 상태", "3개 토큰 위치 = 3상태 흡수 연쇄 — 6회차 골격"),
    ], size=13, gap=10)
    note(s, "'Mid를 거치는 것 자체가 모델링 결정' — 점검 절차·승인 단계 같은 실제 이력과도 연결.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "손계산 ① — 지수 CDF", "11회차 식이 그대로 재사용됩니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.2, 6.1, [
        ("모델", "Down→(지수 10h)→Done — 단일 전이"),
        ("환산", "λ = 1/10 = 0.1 h⁻¹"),
        ("CDF", "F(t) = 1 − e^(−t/10)"),
        ("검산", "F(5)=1−e^(−0.5)=0.393469\nF(10)=1−e^(−1)=0.632121"),
    ], gap=1.15)
    rect(s, 7.0, 2.15, 5.85, 1.9, fill=GTINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "11회차와 같은 식", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.3, 2.85, 5.3, 1.1,
       "무수리 생존 S(t)=e^(−λt)의 짝 — 여기선 '완료' 방향의 CDF.\n"
       "첫 발화 시간 분포가 그대로 수리시간 분포로 재등장합니다.\n"
       "(F(10)=0.632121은 11회차 t=100h 생존 0.367880의 보수)",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 6.7, 12.2, 0.9,
       "t=20: F=1−e^(−2)=0.864665,  t=40: F=1−e^(−4)=0.981684 — 네 시점 전부 계산 완료.\n"
       "실측과의 대조는 32장, 값은 이미 results에 있습니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "1/λ=10=delay 재확인. e^(−0.5)·e^(−1)·e^(−2)·e^(−4)는 11회차에서 다 본 값들 — 복습 효과.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "손계산 ② — Erlang-2 CDF", "공식을 쓰고, 검산으로 믿습니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.2, 6.1, [
        ("단계율", "각 단계 지수(5h) → rate 0.2 h⁻¹"),
        ("합의 CDF", "F(t) = 1 − e^(−t/5)(1 + t/5)"),
        ("검산 t=5", "1 − e^(−1)·2 = 1 − 0.735759\n= 0.264241"),
        ("검산 t=10", "1 − e^(−2)·3 = 1 − 0.406006\n= 0.593994"),
    ], gap=1.02)
    rect(s, 7.0, 2.15, 5.85, 1.9, fill=TINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "공식의 출처", size=14.5, bold=True, color=PRIMARY)
    tx(s, 7.3, 2.85, 5.3, 1.1,
       "두 독립 지수의 합 = Erlang-2(k=2) — 감마분포의 특수한 경우.\n"
       "유도(적분)는 이 수업 범위 밖, 오늘은 '공식 + 검산'으로 사용합니다.\n"
       "t=20: 1−e^(−4)·5=0.908422,  t=40: 1−e^(−8)·9=0.996981",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 6.3, 12.2, 0.9,
       "검산 관례 — 공식을 믿는 근거는 검산입니다: 손값 0.264241이 실측 0.264241과\n"
       "소수 6자리 일치하면 공식·모델·실행이 함께 신뢰됩니다(32장).",
       size=13, color=MUTED, leading=1.35)
    footer(s, "Erlang-k 일반화 — F(t)=1−e^(−kt/μ)·Σ_{i=0..k−1}(kt/μ)ⁱ/i!  (μ=10h) — 44장")
    note(s, "공식 암기 요구 없음. '단계를 k로 나누면 k배 rate의 감마' 구조만 기억시키기 — 44장 CV 표로 환원.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "검산표 — 손계산 전체", "이 표가 실측 대조의 기준입니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [["기한 S (h)", "① 지수 1−e^(−S/10)", "② Erlang 1−e^(−S/5)(1+S/5)", "우세"]]
    for t, f1 in [(5, 0.393469), (10, 0.632121), (20, 0.864665), (40, 0.981684)]:
        f2 = 1 - math.exp(-t/5)*(1+t/5)
        rows.append([f"{t:g}", f"{f1:.6f}", f"{f2:.6f}", "지수" if f1 > f2 else "Erlang"])
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.4,3.4,4.6,1.4], size=13, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.6, 12.2, 0.5,
       "손계산만으로 이미 결론이 보입니다 — S=20h에서 우세가 뒤집힙니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.2, 12.2, 0.9,
       "검산 관찰 —\n"
       "•  지수 열: 11회차에서 계산한 값들과 정확히 같은 숫자들(S=10h → 0.632121)\n"
       "•  격차: +0.129 → +0.038 → −0.044 → −0.015 — 부호가 한 번 바뀌고 다시 줄어듭니다",
       size=13, color=MUTED, leading=1.35)
    footer(s, "실측 대조(32장)에서 이 표 전체가 6자리 일치해야 정상입니다")
    note(s, "예측 문화 — 실행 전 이미 '역전'을 알고 들어감. 실측은 확인 절차라는 구조(19장 체크리스트로 연결).")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "왜 두 단계의 합도 평균 10h인가", "기댓값의 선형성과 분산의 덧셈")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.2, 6.1, [
        ("재료", "X, Y ~ 지수(평균 5h), 독립"),
        ("평균", "E[X+Y] = 5 + 5 = 10 h\n(기댓값은 항상 더해짐)"),
        ("분산", "Var = 5² + 5² = 50\n(독립일 때만 분산이 더해짐)"),
        ("표준편차", "σ = √50 ≈ 7.071 h\n→ CV = 7.071/10 = 0.707"),
    ], gap=1.15)
    rect(s, 7.0, 2.15, 5.85, 2.1, fill=GTINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "7장 표의 근거", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.3, 2.85, 5.3, 1.3,
       "Erlang-2의 σ=7.071, CV=0.707이 여기서 나옵니다.\n"
       "지수(10h)는 σ=10, CV=1 — 같은 평균, 다른 흔들림의\n숫자적 정체입니다.",
       size=13, color=TEXT, leading=1.35)
    tx(s, 0.55, 6.7, 12.2, 0.9,
       "일반화 — k단계(각 10/k h): 평균 10h 불변, σ=10/√k, CV=1/√k.\n"
       "k→∞이면 CV→0, 완료시간은 상수 10h로 수렴합니다 — '예정된 수리'의 극한(44장).",
       size=13, color=MUTED, leading=1.35)
    note(s, "기댓값 선형성은 종속이어도 성립, 분산 덧셈은 독립 필요 — 이 구분을 한 문장으로 언급.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "예측 문제", "실행 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 1.1,
       "Q1. S=40h에서는 어느 쪽 완료확률이 높을까? 그리고 그 차이는 S=20h보다 클까, 작을까?\n"
       "Q2. S=12h라면? (힌트: 교차점이 12h와 13h 사이라는 계산 결과를 써보세요)",
       size=19, bold=True, color=INK, leading=1.35)
    rect(s, 0.55, 4.05, 12.2, 1.25, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.27, 11.6, 0.9,
       "힌트 — Q1: 두 CDF 모두 1에 가까워지는 곳에서 차이는 어떻게 될까?   Q2: t=12에서의 두 값을 직접 계산해 보세요\n"
       " (지수 1−e^(−1.2), Erlang 1−e^(−2.4)·3.4).",
       size=14, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.65, 12.2, 0.8,
       "정답은 34장(교차점 계산)·37장(후반 해석)에서 확인합니다. 지금 예측을 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답: Q1 Erlang 우세, 차이는 S=20h(0.044)보다 작음(0.015) — 둘 다 1에 가까워지므로. Q2 t=12: 지수 0.698806 > Erlang 0.691559 — 아직 지수 우세(교차 전).")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "종이 연습 — marking 흐름", "Erlang의 세 발화 단계를 손으로")
    chip(s, 0.55, 1.62, "모식도")
    marks = [("M0 = (1, 0, 0)", "고장 — 수리 대기", 1, 0, 0),
             ("M1 = (0, 1, 0)", "전 절반 진행(Mid)", 0, 1, 0),
             ("M2 = (0, 0, 1)", "완료(Done) — 흡수", 0, 0, 1)]
    for i, (cap, sub, d, m, done) in enumerate(marks):
        pn_model(s, 0.7 + i*4.15, 2.2, 3.75, 2.5,
                 places=[("Down", 0.08, 0.5, d), ("Mid", 0.5, 0.5, m), ("Done", 0.92, 0.5, done)],
                 transitions=[("S1", 0.29, 0.5, "timed", None), ("S2", 0.71, 0.5, "timed", None)],
                 arcs=[("Down", "S1", "io", None), ("S1", "Mid", "io", None),
                       ("Mid", "S2", "io", None), ("S2", "Done", "io", None)],
                 place_d=0.42, size=9)
        tx(s, 0.7 + i*4.15, 4.75, 3.75, 0.3, cap, size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
        tx(s, 0.7 + i*4.15, 5.08, 3.75, 0.3, sub, size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 5.6, 12.2, 0.9,
       "활성 전이는 항상 하나뿐 — M0에서 S1, M1에서 S2, M2에서는 없음(Done 흡수).\n"
       "경쟁도 선택도 없는 순차 연쇄 — 그래서 완료시간은 정확히 '두 지수의 합'(Erlang-2)입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "2회차(경쟁)·3회차(분기)와 대비되는 '순차' 구조 — 세 가지 갈림길 유형의 마지막 조각.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "Mercury로 만들기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["모델", "전이", "delay", "rate", "검산"],
        ["① exp", "R 1개", "10 h", "0.1 h⁻¹", "F=1−e^(−t/10)"],
        ["② erl2", "S1·S2 2개", "5 h / 5 h", "0.2 / 0.2 h⁻¹", "F=1−e^(−t/5)(1+t/5)"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[0.9,1.4,1.3,1.6,2.6], size=12, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 3.9, 7.2, 2.4, [
        ("평균 일치", "두 모델 모두 10h — 16장 유도"),
        ("지표 일치", "P{#Done=1}로 동일 — 우열 비교의 전제"),
        ("시점 일치", "5·10·20·40h 4개 통일"),
        ("기준값 확보", "15장 검산표 완성"),
        ("준비 완료", "Mercury 입력으로 옮깁니다(20장~)"),
    ], size=13, gap=8)
    rect(s, 8.15, 2.0, 4.65, 3.8, fill=GTINT, round_=0.05)
    tx(s, 8.4, 2.25, 4.15, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.4, 2.7, 4.2, 2.9,
       "[v] 두 net 구조 확정(Mid 포함)\n"
       "[v] delay 10 vs 5+5 (rate 0.1 vs 0.2)\n"
       "[v] 초기 (1,0,0)·(1,0,0,0) 표기\n"
       "[v] 지표 P{#Done=1} 동일\n"
       "[v] CDF 두 식 검산 완료\n"
       "[v] 역전 예측(S=20h) 기록",
       size=12.5, color=TEXT, font=F, leading=1.5)
    note(s, "여기까지 약 55분. 두 모델 만들기 20분 + 실행·차트가 오늘의 하이라이트 구간.")

# ---------- D. 설계·Mercury 만들기 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "모델 두 개를 같은 조건으로")
    steps = [("모델 ①", "exp_repair.mry\nDown→R(10h)→Done", 21),
             ("모델 ②", "erlang2_repair.mry\n+S1·Mid·S2(5h+5h)", 22),
             ("실행", "같은 시점 4개씩", 24),
             ("대조", "한 표·한 차트로", 25)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.75, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.1, 2.7, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.6, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.15)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.55, 12.2, 0.4,
       "새로운 조작은 딱 하나 — 중간 place(Mid) 추가와 전이 둘에 각각 delay=5 입력.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 0.9,
       "1회차 이후 배운 place·transition·arc 도구로 전부 커버됩니다. 오늘의 새 것은 조작이 아니라\n"
       "구조(위상형)와 해석(교차점)에 있습니다 — 만들기는 15분이면 충분합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "조작 부담이 작은 회차 — 그만큼 해석(33~42장)에 시간 배분. 15회차(대기열)는 다시 조작이 늘어남을 예고.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "exp_repair.mry — 전문", "① 지수 1단계")
    code_block(s, 0.55, 2.05, 7.3, 3.4, [
        [("SPN ExpR {", "E8EDF2")],
        [(" place Down(tokens=1);", "E8EDF2")],
        [(" place Done(tokens=0);", "E8EDF2")],
        [(" timedTransition R(inputs=[Down], outputs=[Done], delay=10);", "E8EDF2")],
        [(" metric cdf = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Done=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("evalTime=5.0;", "7FD1A8")],
        [("main {", "8FA8BC")],
        [(" for evalTime in [5.0,10.0,20.0,40.0] {", "E8EDF2")],
        [("  c = solve(ExpR,cdf);", "E8EDF2")],
        [("  println(\"RESULT,expr,\"..evalTime..\",\"..c);", "E8EDF2")],
        [(" }", "8FA8BC")],
        [("}", "8FA8BC")],
    ], size=10.5, title="exp_repair.mry (실제 파일 전문)")
    tx(s, 8.15, 2.2, 4.7, 3.4,
       "읽는 법 —\n\n"
       "•  Down(tokens=1): 고장 상태 시작\n"
       "•  R 하나, delay=10 (지수)\n"
       "•  지표 P{#Done=1} = 완료 CDF\n"
       "•  시점 4개 for 루프\n\n"
       "11회차 norep와 골격 동일 —\n생존 S(t)의 '완료 버전'입니다.",
       size=13, color=TEXT, leading=1.45)
    note(s, "파일명·태그(expr)가 결과 표의 열 이름이 됨 — 네이밍 관례 유지.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "erlang2_repair.mry — 전문", "② Erlang-2 (5h + 5h)")
    code_block(s, 0.55, 2.05, 7.3, 3.4, [
        [("SPN Erl2 {", "E8EDF2")],
        [(" place Down(tokens=1);", "E8EDF2")],
        [(" place Mid(tokens=0);", "7FD1A8")],
        [(" place Done(tokens=0);", "E8EDF2")],
        [(" timedTransition S1(inputs=[Down], outputs=[Mid], delay=5);", "7FD1A8")],
        [(" timedTransition S2(inputs=[Mid], outputs=[Done], delay=5);", "7FD1A8")],
        [(" metric cdf = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Done=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("main {", "8FA8BC")],
        [(" for evalTime in [5.0,10.0,20.0,40.0] {", "E8EDF2")],
        [("  c = solve(Erl2,cdf);", "E8EDF2")],
        [("  println(\"RESULT,erl2,\"..evalTime..\",\"..c);", "E8EDF2")],
        [(" }", "8FA8BC")],
        [("}", "8FA8BC")],
    ], size=10.5, title="erlang2_repair.mry (실제 파일 전문)")
    tx(s, 8.15, 2.2, 4.7, 3.4,
       "①과의 차이(초록) —\n\n"
       "•  place Mid 하나 추가\n"
       "•  전이 둘 (S1, S2), 각 delay=5\n"
       "•  지표·시점·출력형식 완전 동일\n\n"
       "다른 것은 '중간 구조'뿐 —\n실험의 변인이 코드로 명시됩니다.",
       size=13, color=TEXT, leading=1.45)
    note(s, "diff 3줄(place 1 + transition 2) — 5장 '통제된 비교'의 코드 버전. 23장에서 구조 비교로 정리.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "두 모델 diff — 구조 비교", "평균은 같고 구조가 다릅니다")
    code_block(s, 0.55, 2.1, 7.3, 2.3, [
        [("exp_repair.mry      :  place Down, Done;", "E8EDF2")],
        [("                      timedTransition R(delay=10);", "E8EDF2")],
        [("", "E8EDF2")],
        [("erlang2_repair.mry  :  place Down, Mid, Done;        <- +Mid", "7FD1A8")],
        [("                      timedTransition S1(delay=5);  <- 5h", "7FD1A8")],
        [("                      timedTransition S2(delay=5);  <- +S2, 5h", "7FD1A8")],
    ], size=11, title="diff 요약 — 3줄")
    rows = [
        ["관점", "① 지수", "② Erlang-2"],
        ["단계 수", "1", "2"],
        ["rate", "0.1", "0.2 (각 단계)"],
        ["평균/σ/CV", "10 / 10 / 1", "10 / 7.07 / 0.707"],
        ["CTMC 상태", "2 (Down, Done)", "3 (Down, Mid, Done)"],
    ]
    tbl(s, 8.15, 2.2, 4.7, rows, col_w=[1.2,1.6,1.9], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.75, 12.2, 0.9,
       "'평균 유지 + 단계 분해' — 이 한 수법으로 분포를 조각냅니다. k를 늘리면 더 집중시키고(44장),\n"
       "단계별 rate를 다르게 하면 Coxian처럼 복잡한 분포도 만듭니다(심화).",
       size=13, color=MUTED, leading=1.35)
    note(s, "CTMC 상태 수 비교가 46장(수치해석으로 풀리는 이유)의 복선 — 지수 조합은 CTMC를 벗어나지 않음.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "실행 방법", "두 모델 한 번에 — 대조까지 자동")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.3, 2.9, [
        [("$ cd lectures/lecture14", "8FA8BC")],
        [("$ python3 run_sample.py", "8FA8BC")],
        [("", "E8EDF2")],
        [("14회차 — 평균이 같은 지수·Erlang 수리 — 검증 결과", "7FD1A8")],
        [("  PASS  지수 t=5h", "E8EDF2")],
        [("  PASS  Erlang2 t=5h (역전: 지수가 빠름)", "E8EDF2")],
        [("  ...  (t=10·20·40h, 총 8항목 — 31장)", "8FA8BC")],
    ], size=11, title="실행 명령과 출력 시작(실제 출력)")
    tx(s, 8.15, 2.2, 4.7, 3.4,
       "실행기 검증 항목 —\n\n"
       "•  두 모델 × 4시점 = 8개 값\n"
       "•  각 값을 검산식 기준과 자동 대조\n"
       "•  t=5h·t=20h 항목 설명에 '역전'\n"
       "    메모까지 붙어 있습니다\n\n"
       "원본 stdout은 results/에 보존.",
       size=13, color=TEXT, leading=1.45)
    tx(s, 0.55, 5.25, 7.3, 1.0,
       "Mercury 단독 실행 — java -jar Mercury6.2.jar -cli models/erlang2_repair.mry\n"
       "출력 RESULT,erl2,시각,완료확률 — 태그로 두 모델을 구분해 한 표로 모읍니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "run_sample.py의 CHECKS에 '역전' 메모가 들어 있는 것이 이 회차 실행기의 특색 — 결과 해석이 대조에 새겨져 있음.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "입력 화면 — 중간 place와 두 delay", "기존 창 두 개로 끝납니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig49_place_props.png", 0.7, 2.05, 4.0, 2.7)
    tx(s, 0.7, 4.85, 4.0, 0.5, "Place Properties — Mid 추가·Marking 0 (매뉴얼 Figure 49)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    img_h(s, f"{FIG}/fig44_timed_props.png", 5.1, 2.05, 4.0, 2.7)
    tx(s, 5.1, 4.85, 4.0, 0.5, "Timed Transition Properties — S1·S2에 delay=5 (매뉴얼 Figure 44)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    bullets(s, 9.5, 2.15, 3.3, 3.6, [
        ("Mid 만들기", "place 도구로 하나 더 — 이름·Marking=0"),
        ("S1·S2", "timed 전이 둘, delay 각 5"),
        ("arc 4개", "Down→S1→Mid→S2→Done"),
        ("Token Game", "26장에서 순서 확인"),
    ], size=12.5, gap=10)
    note(s, "1회차 화면의 재활용 — '새 창은 없다'는 안내만으로 조작 불안이 사라짐.")
