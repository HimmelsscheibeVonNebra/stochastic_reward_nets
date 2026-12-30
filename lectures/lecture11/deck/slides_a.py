# -*- coding: utf-8 -*-
"""11회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 실측값 (results/*_stdout.txt 원본) — 무수리 P{#Up=1} = exp(-0.01t), 수리 있음 → 10/11 수렴
NOREP = [(50, 0.6065309050000001), (100, 0.36787957200000004), (150, 0.22313005000000002),
         (200, 0.135335027), (300, 0.049786652), (400, 0.018315149000000003)]
REP = [(50, 0.909462481), (100, 0.9090924770000001), (200, 0.909091003), (400, 0.909091003)]

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    # 모티프: 초기 상태에서 흡수 상태로 — 두 번째는 돌아올 길이 없다
    ctmc_chain(s, 7.6, 1.9, 5.0, 4.2,
               states=[("Up", 0.14, 0.5, False, True), ("Down", 0.86, 0.5, True, False)],
               arcs=[("Up", "Down", "λ = 0.01 h⁻¹", -0.32)], d=0.78, size=13)
    tx(s, 7.6, 6.15, 5.0, 0.4, "이중 원 = 흡수 — 들어가면 나오는 전이가 없습니다",
       size=12, color=RGBColor(0x9F, 0xB4, 0xC6), align=PP_ALIGN.CENTER)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 11회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "흡수와\n최초 도달", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.8,
       "수리가 없는 장비는 언젠가 멈춥니다. 첫 고장까지의 시간을 확률로 계산하고,\n"
       "수리가 있는 모델과 '운명'을 나란히 놓아 비교합니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "1회차 모델(Up↔Down 순환)에서 Repair를 빼면 운명이 어떻게 바뀌는지가 오늘 전체. 표지 그림=오늘의 CTMC 전부.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“고장나면 끝나는 장비(수리 없음)는\n몇 시간까지 살아 있을까?\n첫 고장까지의 시간은 어떤 확률로?”",
       size=25, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 4.0, 6.9, 2.3, [
        ("오늘의 산출물 ①", "무수리 흡수 모델 norep — place 2개, timed 1개(평균 100h)"),
        ("오늘의 산출물 ②", "생존확률 exp(−λt) 유도 — 실측과 6자리 일치 대조"),
        ("오늘의 산출물 ③", "수리 있는 모델 rep과 운명 대비 — 0.909091 수렴 vs 0으로 감쇠"),
    ], size=15, gap=12)
    pn_model(s, 7.9, 2.3, 5.1, 3.4,
             places=[("Up", 0.1, 0.5, 1), ("Down", 0.9, 0.5, 0)],
             transitions=[("Fail", 0.5, 0.5, "timed", "Fail\n100h")],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None)],
             place_d=0.66, size=12)
    tx(s, 7.9, 5.85, 5.1, 0.3, "오늘 완성할 모델의 전부입니다", size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "'수리 없음'은 예외가 아니라 보증·폐기·예비 부품 같은 실제 시나리오. 1회차에서 Repair의 존재가 결과를 어떻게 바꿨는지가 42장의 복선.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("흡수 CTMC 그리기", "무수리 모델의 상태그래프를 이중 원으로 완성한다"),
        ("최초 도달 시간의 정의", "'첫 고장까지의 시간'을 확률변수로 정의한다"),
        ("생존확률 exp(−λt) 손계산", "무기억성에서 지수 감쇠를 유도하고 시점별 값을 계산한다"),
        ("가용도와 생존확률의 구분", "같은 지표식 P{#Up=1}이 모델에 따라 다른 뜻임을 설명한다"),
        ("수리 전이 추가 실험", "Repair 한 줄로 운명이 바뀌는 것을 예측·실행·대조한다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 보고서의 '지표 의미 서술'과 '기준값 대조표'는 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 4(구분)가 오늘의 핵심 오개념 처방 항목. 8장에서 정의하고 46장에서 실험으로 확정.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "앞회차에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("가져올 것", PRIMARY, TINT, [
            ("1회차 모델", "Up↔Down 순환, delay=평균시간 입력"),
            ("2회차 흡수·무기억", "되돌아올 길 없는 marking, 지수 시계의 무기억성"),
            ("5회차 이중 원", "흡수 상태를 그림으로 확인한 경험"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("최초 도달 시간", "첫 고장 시각 T를 확률변수로 다룬다"),
            ("생존확률 S(t)", "P(T>t) = exp(−λt) — 9장에서 유도"),
            ("가용도와의 구분", "같은 P{#Up=1}이 두 가지 의미가 됩니다"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("정상상태 분포", "흡수 CTMC의 정상상태는 자명(Down=1) — 7회차 도구 불필요"),
            ("시뮬레이션", "12·13회차 주제 — 오늘은 수치해석만 씁니다"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=13, gap=10, dot=c)
    note(s, "2회차 s10의 e^(−0.03t)(남은 확률)를 λ 하나짜리 특수형으로 다시 쓰는 것이 오늘 유도의 출발점.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델 미리 보기", "오늘 만들 모델의 전체 모습")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.75, 2.2, 6.1, 3.3,
             places=[("Up", 0.1, 0.5, 1), ("Down", 0.9, 0.5, 0)],
             transitions=[("Fail", 0.5, 0.5, "timed", "Fail\n100h")],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None)],
             place_d=0.68, size=12)
    tx(s, 0.75, 5.6, 6.1, 0.8,
       "장비 토큰 1개는 Up에서 출발해 Fail이 처음 발화하는 순간\nDown으로 이동하고, 그대로 영원히 머무릅니다.",
       size=13, color=MUTED, leading=1.3)
    rows = [
        ["구성요소", "이름", "값/의미", "개수"],
        ["place", "Up / Down", "작동 중 / 고장(흡수)", "2"],
        ["timed transition", "Fail", "평균 지연 100h (지수)", "1"],
        ["arc", "Up→Fail→Down", "화살표 2개, multiplicity 1", "2"],
        ["초기 marking", "(1, 0)", "작동 상태에서 시작", "토큰 1"],
    ]
    tbl(s, 7.15, 1.95, 5.7, rows, col_w=[1.9,2.0,3.0,0.7], size=12, row_h=0.52, bold_col0=True)
    tx(s, 7.15, 4.75, 5.7, 0.6, "Repair 전이가 없습니다 — 발화 한 번이면 끝납니다(흡수).",
       size=13.5, bold=True, color=INK)
    tx(s, 7.15, 5.4, 5.7, 0.7, "1회차 모델에서 Repair 하나를 뺀 구조입니다.\n42장에서 그 한 줄을 다시 넣어 비교합니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "모델 자체는 과정에서 가장 단순합니다. 오늘의 무게는 '시간의 확률' 해석에 있음을 예고.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "흡수 상태", "나가는 전이가 하나도 없는 marking")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "absorbing state (흡수 상태)",
             "활성 전이가 하나도 없어서 일단 들어가면 나올 수 없는 marking입니다.\n"
             "무수리 모델의 Down이 여기 해당합니다 — 장비는 멈추는 것이 아니라 '끝난' 것입니다.",
             formula="활성 전이 0개 ↔ 나가는 화살표 없음")
    bullets(s, 6.9, 1.95, 6.0, 3.5, [
        ("2회차 회수", "경쟁 모델의 Down1·Down2가 처음 등장한 흡수 상태"),
        ("5회차 회수", "상태그래프에서 이중 원으로 표기하고 열거로 확인"),
        ("오늘의 흡수", "Down 하나 — 들어오는 화살표(Fail)만 있고 나가는 것 없음"),
        ("CTMC 관점", "흡수 상태의 행은 전이율이 전부 0 (다음 장 Q 행렬)"),
    ], size=13.5, gap=11)
    footer(s, "모델이 흡수 상태에서 '멈추는' 것은 오류가 아니라 모델의 답이 끝났다는 뜻입니다")
    note(s, "'Mercury가 끝났다고? absorption이 의도된 답' — 학생 오해 방지. 5회차 이중원 그림을 언급만 하고 넘어감.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "최초 도달 시간", "'첫 고장까지 걸린 시간'을 확률변수로")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "first passage time (최초 도달 시간) T",
             "어떤 상태에 처음 도달하는 시각입니다. 오늘 질문에서는 T = 첫 고장 시각\n"
             "(Up→Down 발화 시점). T는 매 실험마다 다른 값을 갖는 확률변수입니다.",
             formula="T = Fail의 첫(그리고 마지막) 발화 시각")
    bullets(s, 6.9, 1.95, 6.0, 3.5, [
        ("확률변수", "같은 장비 100대의 첫 고장 시각은 제각각 — 값이 아니라 분포로 답함"),
        ("분포의 얼굴", "P(T>t)=생존확률 S(t), P(T≤t)=고장누적확률 F(t) — 34장"),
        ("평균의 의미", "E[T]=MTTF(평균 무고장 시간) = 100h — 16장에서 곡선 면적로 회수"),
        ("왜 '첫'인가", "수리가 없어 고장은 한 번뿐 — 최초=마지막이므로 깨끗한 정의"),
    ], size=13.5, gap=11)
    footer(s, "도달 시간 질문은 정상상태 질문과 직교합니다 — 같은 모델에서 다른 지표를 묻는 습관(계획서 학습목표 4)")
    note(s, "'최초 도달'은 15회차 대기열의 '첫 손실' 등 이후에도 재등장하는 문법. T를 대문자 확률변수로 쓰는 관례 확립.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "생존확률과 가용도 — 오늘의 핵심 구분", "같은 지표식이 모델에 따라 다른 뜻이 됩니다")
    rows = [
        ["항목", "① 1회차 모델 (수리 있음)", "② 오늘 모델 (수리 없음)"],
        ["모델", "Up↔Down 순환 (Fail 100h, Repair 10h)", "Up→Down 한 방향 (Fail 100h)"],
        ["P{#Up=1}의 뜻", "시점 t에 작동 중일 확률 = 시점 가용도", "첫 고장 전에 살아 있을 확률 = 생존확률 S(t)"],
        ["포함되는 이력", "고장→수리→재가동을 여러 번 반복한 이력 전부", "첫 고장까지의 단 한 구간"],
        ["t→∞ 극한", "0.909091 (=10/11) 수렴 — 7회차 정상상태", "0 으로 감쇠 — 언젠가 반드시 고장"],
        ["닫힌식", "μ/(λ+μ) + (λ/(λ+μ))·e^(−(λ+μ)t) — 작동 시작", "exp(−λt) — 다음 장 유도"],
    ]
    tbl(s, 0.55, 1.95, 12.25, rows, col_w=[1.6,5.4,5.4], size=12.5, row_h=0.62, bold_col0=True)
    rect(s, 0.55, 5.95, 12.25, 0.95, fill=ATINT, round_=0.05)
    tx(s, 0.85, 6.12, 11.7, 0.7,
       "지표식은 똑같이 P{#Up=1}입니다. 모델(전이 구조)이 뜻을 결정합니다 — 실행 전에 '이 확률은 무엇의 확률인가'를 문장으로 적는 것이 이 수업의 규칙.",
       size=13.5, color=TEXT, leading=1.3)
    note(s, "오늘 최대 오개념 처방 장. '같은 식=같은 의미'가 아님을 못박기. 44장(수리 있음 결과)·46장(확정)에서 실험으로 회수.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "지수 무수리 생존 = exp(−λt)", "무기억성에서 지수 감쇠가 나옵니다")
    chip(s, 0.55, 1.7, "기준값")
    steps_calc(s, 0.55, 2.3, 5.9, [
        ("순간 고장확률", "아주 짧은 dt 동안 고장 확률 ≈ λ·dt\n(λ=1/100=0.01 h⁻¹, 무기억 — 2회차)"),
        ("한 조각의 생존", "dt 동안 생존 = 1−λ·dt"),
        ("t까지의 생존", "t를 n조각으로 쪼개면\n(1−λt/n)ⁿ, n→∞"),
        ("극한", "lim (1−λt/n)ⁿ = e^(−λt)\n= 생존확률 S(t)"),
    ], gap=1.02)
    rect(s, 6.9, 2.15, 5.95, 2.3, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.4, 5.4, 0.4, "결론 — 한 줄", size=15, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.2, 2.9, 5.4, 0.55, "S(t) = exp(−λt)", size=24, bold=True, color=INK, font=FM)
    tx(s, 7.2, 3.6, 5.4, 0.7,
       "λ=0.01 h⁻¹이면 S(t)=e^(−0.01t).\n매 순간 같은 비율로 죽는 세계 — 그림은 매끈한 감쇠 곡선.",
       size=12.5, color=TEXT, leading=1.3)
    rect(s, 6.9, 4.75, 5.95, 1.35, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.95, 5.4, 1.0,
       "검산 — S(100)=e^(−1)=0.367879.\n'평균 100h' 장비가 100h에 살아 있을 확률은 37%.\n(왜 절반이 안 되는지는 17장 반감기에서)",
       size=13, color=TEXT, leading=1.3)
    footer(s, "e^(−λt)는 2회차 s10 '남은 확률'의 λ 하나짜리 특수형 — 골격은 같습니다")
    note(s, "극한 유도는 '연속 복리의 역' 비유로 충분. 엄밀한 유도(적분)는 통계 과목으로 미룬다는 방침 유지.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "CTMC로 보면 — 상태그래프와 Q", "두 상태, 화살표 하나, 행 합은 0")
    chip(s, 0.55, 1.62, "모식도")
    ctmc_chain(s, 0.7, 2.2, 5.6, 3.2,
               states=[("Up (초기)", 0.16, 0.5, False, True), ("Down (흡수)", 0.84, 0.5, True, False)],
               arcs=[("Up (초기)", "Down (흡수)", "0.01 h⁻¹", -0.3)], d=0.72, size=12)
    tx(s, 0.7, 5.5, 5.6, 0.5, "Up에 점(초기), Down에 이중 원(흡수) — 과정에서 가장 작은 흡수 CTMC",
       size=12, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    # qm 내장 타이틀 상자(폭 2.76in)는 이 캡션을 2줄로 wrap → 넓은 상자로 직접 배치(1줄 유지)
    tx(s, 7.4, 2.11, 5.5, 0.3, "생성행렬 Q (행=현재 상태, 6회차 문법)", size=14, bold=True, color=PRIMARY)
    qm(s, 7.4, 2.45, [["−0.01", "0.01"], ["0", "0"]], col_w=0.78, row_h=0.44, size=14)
    bullets(s, 7.15, 4.35, 5.7, 1.9, [
        ("행 합 0", "Up행 −0.01+0.01=0, Down행 0 — 확률 보존"),
        ("Down행이 0", "나가는 전이가 없다는 뜻 — 흡수의 행렬 표현"),
        ("평균 체류", "Up에서 평균 1/0.01=100h 후 Down — MTTF와 일치"),
    ], size=13, gap=9)
    note(s, "Q를 처음 보는 학생에게는 '흡수 행=0' 하나만 가져가기. 6회차에서 정식 유도를 이미 본 학생에게는 복습.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 시스템 정의", "수리하지 않는 장비 한 대")
    rect(s, 0.55, 1.8, 4.3, 3.3, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "시스템 가정", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 3.75, 2.4,
       "장비 한 대를 신규 투입합니다.\n\n• 고장은 평균 100h 간격(지수)\n• 고장 나면 폐기 — 수리 없음\n• 질문: '첫 고장까지 얼마나\n  버티는가' 하나에만 답합니다.",
       size=13, color=TEXT, leading=1.4)
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["상태", "Up", "작동 중", "—"],
        ["상태", "Down", "고장 — 흡수, 재기동 없음", "—"],
        ["사건", "Fail", "첫(유일한) 고장 발생", "평균 100h마다"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[0.9,1.4,3.4,1.9], size=13, row_h=0.52, bold_col0=True)
    tx(s, 5.3, 4.3, 7.4, 0.9,
       "수리를 뺀 이유 — 질문이 '첫 고장까지'이기 때문입니다. 고장 이후의 수리 정책은\n모델 범위 밖이며, 그 효과는 42장부터 '비교 모델'로 따로 다룹니다.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "이 표가 곧 모델 명세입니다. 21–24장에서 이 표를 Mercury 입력으로 옮깁니다")
    note(s, "보증 기간·예비품·미션 크리티컬 1회 사용 같은 실제 시나리오 예 1개씩 구두로.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "marking 상태", "두 개뿐입니다 — 하나는 출발, 하나는 흡수")
    chip(s, 0.55, 1.62, "모식도")
    for i, (cap, sub, up, dn) in enumerate([
            ("M0 = (1, 0)", "Up — 출발", 1, 0), ("M1 = (0, 1)", "Down — 흡수(끝)", 0, 1)]):
        pn_model(s, 1.2 + i*5.2, 2.15, 4.4, 2.9,
                 places=[("Up", 0.12, 0.5, up), ("Down", 0.88, 0.5, dn)],
                 transitions=[("Fail", 0.5, 0.5, "timed", None)],
                 arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None)],
                 place_d=0.6, size=11)
        tx(s, 1.2 + i*5.2, 5.12, 4.4, 0.3, cap, size=13.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
        tx(s, 1.2 + i*5.2, 5.45, 4.4, 0.3, sub, size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 5.95, 12.2, 0.7,
       "M1에서는 활성 전이가 하나도 없습니다 — 모델이 멈추는 것이 아니라 '끝난' 것입니다(2회차와 같은 원칙).\n"
       "marking 순서는 ( #Up, #Down ) 표기로 고정합니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "1·2회차 표기의 최소형. 발화이력은 항상 M0→M1 한 걸음 — 그 '한 걸음의 시각'이 오늘의 확률변수 T.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "파라미터 환산표", "숫자는 하나뿐입니다 — 그 하나가 곡선 전부")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "값", "뜻"],
        ["Fail delay (Mercury 입력)", "100 h", "고장 간격의 평균 — 입력란에는 이것"],
        ["고장율 λ = 1/delay", "0.01 h⁻¹", "계산에 쓰는 단위시간당 비율"],
        ["시정수 1/λ", "100 h", "감쇠의 시간 척도 — 매 100h마다 1/e 배"],
        ["반감기 ln2/λ", "69.31 h", "생존확률이 1/2가 되는 시각"],
        ["생존식 S(t)", "e^(−0.01t)", "오늘 모든 계산의 어머니"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[2.7,1.7,3.0], size=13, row_h=0.52, bold_col0=True)
    rect(s, 8.3, 2.0, 4.5, 3.4, fill=ATINT, round_=0.05)
    tx(s, 8.55, 2.25, 4.0, 0.4, "delay vs rate — 마지막 점검", size=13.5, bold=True, color=AMBER)
    tx(s, 8.55, 2.7, 4.05, 2.5,
       "Mercury 입력: delay=100.\n계산·해석: λ=0.01 h⁻¹.\n\n단위 착오가 최대 위험 —\ndelay에 0.01을 넣으면\n'평균 36초마다 고장'이 됩니다\n(2회차 6장 사고 사례).",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.3, 7.3, 0.8,
       "검산 — λ·(반감기)=0.01×69.31=0.6931=ln2. 시정수·반감기가 같은 λ에서 나온다는\n확인으로 환산 실수를 잡습니다.",
       size=13, bold=True, color=INK, leading=1.3)
    footer(s, "학생 제출 양식 = 이 표 형식(delay, rate, 단위, 유도식) — 2회차 관례 계속")
    note(s, "시정수·반감기를 지금 소개하면 17장·33장 해석이 매끄러움. 표를 칠판에 그대로 옮겨 두기.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "손계산 ① — S(100)", "Mercury를 켜기 전에 숫자를 예약합니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("식 세우기", "S(t)=e^(−λt), λ=0.01 h⁻¹"),
        ("대입", "S(100)=e^(−0.01·100)\n=e^(−1)"),
        ("값 계산", "e^(−1)=0.367879\n(표·계산기 이용)"),
        ("문장화", "100h 뒤에도 작동 중일 확률\n약 36.8%"),
    ], gap=1.02)
    rect(s, 6.9, 2.15, 5.95, 1.9, fill=ATINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "여기서 잠깐 — 직관 점검", size=14.5, bold=True, color=AMBER)
    tx(s, 7.2, 2.85, 5.4, 1.1,
       "'평균 100h'인데 100h 생존이 왜 50%가 아닐까? 평균은 '무고장 시간들의 평균'이지\n"
       "'생존이 절반으로 줄어드는 시각'이 아닙니다.",
       size=13, color=TEXT, leading=1.3)
    rect(s, 6.9, 4.3, 5.95, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.5, 5.4, 1.15,
       "예약 — 이 값(0.367879)은 오늘 실행 결과 표의\n기준열이 됩니다. 6자리가 일치해야 정상.\n"
       "실측 대조는 30장.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "'평균≠중앙값' 오개념을 지금 심고 17장(반감기 69.3h)에서 회수. 예약=예측 먼저 적는 습관(계획서).")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "손계산 ② — 시점별 검산표", "이 표 전체가 e^(−λt) 하나로 나옵니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [["시각 t (h)", "λt", "유도 S(t)=e^(−λt)", "생존율(%)"]]
    for t, v in NOREP:
        rows.append([f"{t:g}", f"{0.01*t:g}", f"{math.exp(-0.01*t):.6f}", f"{math.exp(-0.01*t)*100:.2f}%"])
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[1.4,1.2,2.6,1.7], size=12.5, row_h=0.46, bold_col0=True)
    tx(s, 8.3, 2.1, 4.5, 3.2,
       "계산 관찰 —\n\n"
       "•  λt=1마다 값이 1/e≈0.368 배\n   (50→150→250… 등비)\n"
       "•  λt=2에서 0.135, λt=4에서 0.018\n   — 지수 감쇠의 속도감\n\n"
       "이 열은 손계산(기준값)입니다.\n실측 열은 30장에서 옆에 놓습니다.",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "λt(무차원)만 보면 단위 실수도 잡힙니다 — λt 없이 계산한 값은 의심하라는 관례")
    note(s, "등비 관찰은 33장(곡선 해석)의 미리보기. e^(−1)·e^(−2)·e^(−4) 값은 외울 가치가 있다고 언급.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "'t시간 무고장'과 '평균 100h'의 관계", "평균은 곡선의 밑면적입니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("평균의 정의", "E[T] = ∫₀^∞ t·f(t) dt\n(f(t)=λe^(−λt) 밀도)"),
        ("깔끔한 형태", "= ∫₀^∞ S(t) dt\n(부분적분으로 동일 — 취사선택)"),
        ("계산", "∫₀^∞ e^(−λt) dt = 1/λ"),
        ("대입", "1/0.01 = 100 h = MTTF"),
    ], gap=1.02)
    rect(s, 6.9, 2.15, 5.95, 2.5, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "읽는 법 — 면적이 곧 평균", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.2, 2.85, 5.4, 1.7,
       "생존곡선 S(t) 아래의 면적이 무고장 시간의 평균입니다.\n"
       "빨리 죽는 장비는 곡선이 낮게 깔리고(면적 작음)\n오래 버티는 장비는 면적이 큽니다.\n"
       "32장의 실측 곡선으로 수치 검산합니다(35장).",
       size=13, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.95, 12.2, 0.8,
       "정리 — '평균 100h'는 S(t) 전체의 요약 숫자 하나입니다. 곡선을 보지 않고 평균만 보면\n"
       "시점별 생존(실제 보증 설계에 필요한 값)을 잃게 됩니다.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "면적 근사 검산(사다리꼴)은 35장에서 norep_curve 실측값으로 수행합니다")
    note(s, "적분 유도는 '두 형태 중 아무거나' 수준. 핵심은 E[T]=1/λ=delay — 입력값과 평균이 정확히 일치한다는 확인.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "반감기 — 생존이 절반이 되는 시각", "평균(100h)과 중앙값(69.3h)은 다릅니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("질문 바꾸기", "S(t)=0.5가 되는 t는?"),
        ("식", "e^(−0.01t)=0.5"),
        ("로그 풀기", "t = ln2 / 0.01"),
        ("값", "t = 69.31 h (중앙값)"),
    ], gap=1.02)
    rows = [
        ["요약 숫자", "값", "뜻"],
        ["중앙값(반감기)", "69.31 h", "장비 절반이 고장 난 시각"],
        ["평균(MTTF)", "100 h", "무고장 시간의 평균 = 면적"],
        ["비율", "69.31/100 = ln2", "지수분포는 늘 이 비율"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[2.1,1.7,2.6], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 6.9, 4.4, 5.95, 1.3,
       "왜 평균이 더 큰가 — 무고장 시간의 절반은 69.3h 전에 끝나지만,\n"
       "살아남은 절반은 오래 버텨 오른쪽 꼬리가 평균을 끌어올립니다.\n(지수분포의 왜곡: 오른쪽으로 긴 꼬리)",
       size=13, color=TEXT, leading=1.35)
    footer(s, "2회차 확인문제 Q2(ln2×시정수)의 정식 회수 — 이제 우리 도구로 계산했습니다")
    note(s, "'평균의 70% 시점에 절반이 죽는다'는 실무 경험칙. 33장 곡선에 0.5 기준선을 그어 눈으로 확인 예고.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "예측 문제 — 고장이 드물면", "Mercury를 고치기 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. 고장 간격이 평균 200h(λ=0.005 h⁻¹)인 장비는 t=200h에 생존 확률이 얼마일까?\n"
       "추가로 — 이 장비의 t=100h 생존확률도 예측해 보세요.",
       size=19, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.95, 12.2, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.17, 11.6, 1.0,
       "힌트 — λt를 먼저 계산하세요. t=200이면 λt=0.005×200=1. 그리고 t=100이면 λt=0.5 —\n"
       "λt가 같으면 생존확률도 같다는 것(15장 관찰)을 쓰면 계산기 없이 답할 수 있습니다.",
       size=14, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.65, 12.2, 0.8,
       "정답은 40장에서, 실제 모델 변경 실행은 과제(49장)로 확인합니다. 지금 예측을 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답: t=200 → e^(−1)=0.367879 (λt=1이므로 14장과 같은 값), t=100 → e^(−0.5)=0.606531 (오늘 t=50 실측과 동일). 'λt 불변' 구조 강조.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "Mercury로 만들기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "입력(소비)", "출력(생성)", "delay", "rate"],
        ["Fail", "Up 1개", "Down 1개", "100 h", "0.01 h⁻¹"],
    ]
    tbl(s, 0.55, 2.0, 6.7, rows, col_w=[0.9,1.6,1.6,1.2,1.5], size=12.5, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 3.35, 6.6, 2.6, [
        ("경쟁 없음 점검", "timed 전이가 하나뿐 — 2회차 경쟁 구조 아님"),
        ("상태공간 점검", "도달 marking = {(1,0), (0,1)}"),
        ("흡수 점검", "(0,1)에서 활성 전이 0개 — 되돌아옴 없음"),
        ("기준값 확보", "S(t)=e^(−0.01t) 표 완성(15장) — 실측 대조 준비"),
        ("준비 완료", "이제 Mercury 입력으로 옮깁니다 (20장~)"),
    ], size=13, gap=8)
    rect(s, 7.5, 2.0, 5.3, 3.9, fill=GTINT, round_=0.05)
    tx(s, 7.75, 2.25, 4.8, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.75, 2.72, 4.85, 3.0,
       "[v] place 2개 Up·Down 이름 확정\n"
       "[v] transition 1개 Fail delay=100\n"
       "[v] arc 2개 — 순환 없음(흡수)\n"
       "[v] 초기 marking (1,0)\n"
       "[v] 생존식 e^(−0.01t) 유도\n"
       "[v] 반감기 69.3h·MTTF 100h 검산",
       size=12.5, color=TEXT, font=F, leading=1.55)
    note(s, "여기까지 약 55분. 모델이 단순한 만큼 해석(생존 vs 가용도)에 시간 배분했다는 안내.")

# ---------- D. 설계·Mercury 만들기 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "1회차 절차에서 Repair만 빠집니다")
    steps = [("place 배치", "Up, Down 2개", 21),
             ("속성·marking", "Up=1, Down=0", 21),
             ("transition 배치", "Fail timed 1개", 22),
             ("arc 연결·저장", "Up→Fail→Down", 23)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.75, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.1, 2.7, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.55, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.1)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.55, 12.2, 0.4,
       "1회차 대비 차이 — 딱 하나: Repair 전이와 그 arc 2개를 만들지 않습니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 0.9,
       "조작은 전부 1회차에서 배웠습니다. 오늘은 '무엇을 넣지 않을지'가 모델링 결정이며,\n"
       "그 한 줄 차이가 곡선 전체를 바꿉니다(45장 대비 예고).",
       size=13, color=MUTED, leading=1.3)
    note(s, "모델 범위 결정=빼는 결정이라는 관점. 42장에서 그 한 줄을 다시 추가해 비교하는 구조 예고.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "place 설계", "상태 2개 — 출발 하나, 흡수 하나")
    rows = [
        ["place", "뜻", "토큰 1개의 의미", "초기값"],
        ["Up", "작동 중", "장비가 살아 있음", "1"],
        ["Down", "고장 — 흡수", "장비가 고장으로 정지(폐기)", "0"],
    ]
    tbl(s, 0.55, 1.95, 7.5, rows, col_w=[1.2,1.8,3.4,1.0], size=13, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.35, 7.4, 1.6, [
        ("이름 규칙", "1회차와 동일한 Up·Down — 그림만 보고 회차 간 비교가 가능하게"),
        ("표기 고정", "marking 순서 (Up, Down)을 덱 전체에서 유지"),
    ], size=13.5, gap=10)
    img_h(s, f"{FIG}/fig49_place_props.png", 8.4, 2.1, 4.3, 2.9)
    tx(s, 8.4, 5.15, 4.3, 0.5, "Place Properties — Marking=1 입력 위치 (매뉴얼 Figure 49)\nDown은 0(기본값 그대로)",
       size=11, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    note(s, "1회차 복습 화면 재사용. 새 place 2개 만들기 2분.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "transition 설계", "timed 1개 — 그리고 '만들지 않는 것'")
    rows = [
        ["전이", "종류", "입력 → 출력", "Delay", "rate"],
        ["Fail", "timed (지수)", "Up → Down", "100 h", "0.01 h⁻¹"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.0,1.5,1.9,1.1,1.2], size=13, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 3.4, 7.6, 2.4, fill=ATINT, round_=0.05)
    tx(s, 0.8, 3.62, 7.1, 0.35, "만들지 않는 것 — Repair", size=14, bold=True, color=AMBER)
    tx(s, 0.8, 4.05, 7.15, 1.6,
       "1회차 모델에는 delay=10h의 Repair가 있었습니다. 오늘은 의도적으로 뺍니다.\n\n"
       "그 결과 Down이 흡수가 되고 P{#Up=1}의 뜻이 '시점 가용도'에서 '생존확률'로 바뀝니다(8장).\n"
       "모델에서 무엇을 남기고 빼는지가 곧 질문의 정의입니다.",
       size=12.5, color=TEXT, leading=1.35)
    img_h(s, f"{FIG}/fig44_timed_props.png", 8.5, 2.1, 4.2, 4.2)
    tx(s, 8.5, 6.4, 4.2, 0.3, "Timed Transition Properties (매뉴얼 Figure 44)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "'빼는 것도 설계' 강조. Repair 추가 실험은 42장 — 같은 속성 창에서 한 줄 추가로 돌아옴.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "arc 설계", "화살표 2개 — 화살표가 없는 쪽이 의미를 만듭니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["arc", "방향", "역할"],
        ["arc 1", "Up → Fail", "Fail의 입력 — #Up≥1이면 활성"],
        ["arc 2", "Fail → Down", "Fail의 출력 — 발화 시 Down에 토큰"],
    ]
    tbl(s, 0.55, 2.0, 6.4, rows, col_w=[0.8,2.0,3.4], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 0.55, 3.95, 6.4, 2.2, fill=GTINT, round_=0.05)
    tx(s, 0.8, 4.15, 5.9, 0.4, "없는 arc가 모델을 결정합니다", size=14, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 0.8, 4.62, 5.9, 1.4,
       "Down → … 로 나가는 arc가 하나도 없습니다.\n"
       "•  순환 없음 = 흡수(6장 정의)\n"
       "•  경쟁 없음 = timed 전이가 하나뿐(2회차와 대비)\n"
       "그림 구조를 읽으면 모델의 운명이 보입니다.",
       size=12.5, color=TEXT, leading=1.4)
    pn_model(s, 7.5, 2.1, 5.3, 3.6,
             places=[("Up", 0.12, 0.5, 1), ("Down", 0.88, 0.5, 0)],
             transitions=[("Fail", 0.5, 0.5, "timed", "Fail 100h")],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None)],
             place_d=0.66, size=11)
    note(s, "5회차 불변량 관점(#Up+#Down=1)도 한 줄 언급 — 어느 발화에서도 토큰이 사라지지 않음.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "파라미터 확정", "이 표 하나가 Mercury 입력값의 전부입니다")
    rows = [
        ["항목", "값", "Mercury 입력 위치", "단위"],
        ["Up 초기 marking", "1", "Place Properties → Marking", "개"],
        ["Down 초기 marking", "0 (기본)", "Place Properties", "개"],
        ["Fail 분포·Delay", "Exponential, 100", "Timed Transition Properties", "h"],
        ["arc multiplicity", "1 (기본)", "Arc Properties", "개"],
        ["우선순위(Priority)", "1 (기본)", "Timed Transition Properties", "—"],
    ]
    tbl(s, 0.55, 1.95, 9.0, rows, col_w=[2.6,1.9,3.6,0.8], size=12.5, row_h=0.5, bold_col0=True)
    rect(s, 9.85, 1.95, 2.95, 3.5, fill=TINT, round_=0.05)
    tx(s, 10.1, 2.2, 2.5, 0.4, "관찰 계획", size=13.5, bold=True, color=PRIMARY)
    tx(s, 10.1, 2.65, 2.5, 2.6,
       "시점 t = 50, 100, 150,\n200, 300, 400 h에서\n\nP{#Up=1}을 읽습니다.\n\n기준값은 15장 표,\n곡선용 모델은 27장.",
       size=12, color=TEXT, leading=1.3)
    footer(s, "관찰 시점은 시정수 100h의 배수 위주 — 2회차 관례 계속")
    note(s, "norep_up 모델의 시점 6개는 결과 파일과 정확히 일치. 곡선용 17시점 모델을 따로 둔 이유 설명(27장).")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "Token Game — 경쟁이 없는 세계", "초록은 언제나 하나뿐입니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig98_token_game_on.png", 0.6, 2.05, 7.4, 4.2)
    tx(s, 0.6, 6.35, 7.4, 0.3, "Token Game On (매뉴얼 Figure 98) — 활성 전이가 초록으로 강조",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 8.3, 2.15, 4.5, 3.6, [
        ("M0에서", "활성 전이는 Fail 하나 — 2회차(초록 둘)와 다른 풍경"),
        ("발화", "Fail을 발화시키면 (0,1) — 이후 초록 없음, 모델이 끝"),
        ("되돌리기", "Undo(Ctrl+Z)로 M0 복귀 — 몇 번을 반복해도 결말은 Down"),
        ("확률은 별개", "언제 Down이 되는지는 Token Game이 답하지 않음 — 실행(30장~)"),
    ], size=13, gap=11)
    note(s, "구조 검증용. '몇 번을 돌려도 결말은 같고 시각만 다르다' — 그 시각의 분포가 e^(−λt)라는 연결.")
