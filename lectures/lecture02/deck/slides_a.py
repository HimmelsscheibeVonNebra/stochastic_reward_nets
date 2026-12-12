# -*- coding: utf-8 -*-
"""2회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 실측값 (results/race_stdout.txt 원본)
RACE = [(10, 0.086393881, 0.172787810), (50, 0.258956423, 0.517913345),
        (100, 0.316737309, 0.633475734), (200, 0.332506348, 0.665015063),
        (500, 0.333331098, 0.666668738)]
RACE25 = [(100, 0.198651872, 0.794610280), (200, 0.199989763, 0.799964936),
          (500, 0.199996379, 0.800003620)]

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    # 모티프: 하나의 place에서 갈라지는 두 전이
    pn_model(s, 7.4, 1.7, 5.3, 4.4,
             places=[("Working", 0.1, 0.5, 1), ("Down1", 0.9, 0.16, 0), ("Down2", 0.9, 0.84, 0)],
             transitions=[("Fail1", 0.5, 0.16, "timed", None), ("Fail2", 0.5, 0.84, "timed", None)],
             arcs=[("Working", "Fail1", "io", None), ("Fail1", "Down1", "io", None),
                   ("Working", "Fail2", "io", None), ("Fail2", "Down2", "io", None)],
             place_d=0.56, size=10)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 2회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "시간 전이와\n발화 경쟁", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.8,
       "평균을 전이율로 바꾸고, 두 전이가 같은 place에서 경쟁할 때\n'어느 쪽이 먼저 발화하는가'를 확률로 계산합니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "1회차 모델(Up↔Down 순환)과 달리 오늘은 '되돌아오지 않는' 두 갈림길. 표지 그림=오늘 완성 모델.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“한 place에서 두 timed 전이가 동시에 활성이다.\n어느 쪽이 먼저 발화할까,\n그 확률은 얼마일까?”",
       size=26, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.9, 6.9, 2.4, [
        ("오늘의 산출물 ①", "경쟁 모델 — place 3개, timed transition 2개(평균 100h / 50h)"),
        ("오늘의 산출물 ②", "첫 발화 확률 유도 — 전이율의 비 1/3 : 2/3"),
        ("오늘의 산출물 ③", "실제 Mercury 실행 — 흡수 확률의 시간적 접근 곡선"),
    ], size=15.5, gap=12)
    pn_model(s, 7.9, 2.1, 5.1, 4.2,
             places=[("Working", 0.1, 0.5, 1), ("Down1", 0.92, 0.14, 0), ("Down2", 0.92, 0.86, 0)],
             transitions=[("Fail1", 0.5, 0.14, "timed", "Fail1"), ("Fail2", 0.5, 0.86, "timed", "Fail2")],
             arcs=[("Working", "Fail1", "io", None), ("Fail1", "Down1", "io", None),
                   ("Working", "Fail2", "io", None), ("Fail2", "Down2", "io", None)],
             place_d=0.6, size=11)
    tx(s, 7.9, 6.0, 5.1, 0.3, "오늘 완성할 모델의 전부입니다", size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "'동시에 활성'이 핵심 조건. 1회차 Fail/Repair는 서로 다른 marking에서 활성이라 경쟁이 아니었다는 점을 45장에서 회수.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("평균 ↔ 전이율 환산", "delay(평균시간)을 rate=1/평균로 바꾸고 단위(h⁻¹)를 맞춘다"),
        ("경쟁 조건의 이해", "같은 입력 place를 공유하는 timed 전이가 '경쟁'을 만든다"),
        ("첫 발화 확률 유도", "λ₁/(λ₁+λ₂) 형태의 확률을 rate의 비로 계산한다"),
        ("Mercury 실행·대조", "transient 결과에서 흡수 확률의 접근을 읽고 유도값과 대조한다"),
        ("조건 변경 실험", "delay 하나를 바꿔 예측→재실행→확인의 사이클을 돈다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 '경쟁 모델 예상표'와 '환산 근거'는 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 1·2는 과정 학습목표 2번(rate 구분)의 첫 실행, 5번은 검증 목표 연습.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "1회차에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("1회차에서 가져온 것", PRIMARY, TINT, [
            ("delay = 평균시간", "Mercury timed 전이 입력은 평균(100h·10h)"),
            ("활성·발화·marking", "활성 조건 #토큰≥1, 발화 전후 marking 변화"),
            ("transient 실행", "CLI로 P{#Up=1} 시점 확률을 계산한 경험"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("전이율(rate)", "평균의 역수 1/delay — 6장에서 바로 시작"),
            ("발화 경쟁", "두 timed 전이가 같은 place에서 시간을 다툼"),
            ("흡수 상태", "들어가면 나오지 못하는 marking — 경쟁의 종착점"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("생성행렬 Q", "6회차에 정식으로 다룹니다"),
            ("정상상태 해석", "7회차 — 오늘은 transient만 씁니다"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=13, gap=10, dot=c)
    note(s, "1회차 실행 경험(P{#Up=1} 읽기)이 있으므로 오늘 실행 섹션은 표 읽기 중심으로 진행 가능.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델 미리 보기", "오늘 만들 모델의 전체 모습")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.75, 2.2, 6.1, 3.6,
             places=[("Working", 0.1, 0.5, 1), ("Down1", 0.93, 0.12, 0), ("Down2", 0.93, 0.88, 0)],
             transitions=[("Fail1", 0.5, 0.12, "timed", "Fail1\n100h"), ("Fail2", 0.5, 0.88, "timed", "Fail2\n50h")],
             arcs=[("Working", "Fail1", "io", None), ("Fail1", "Down1", "io", None),
                   ("Working", "Fail2", "io", None), ("Fail2", "Down2", "io", None)],
             place_d=0.66, size=12)
    tx(s, 0.75, 5.95, 6.1, 0.6,
       "장비 토큰 1개는 Working에서 출발해 Fail1 또는 Fail2 중\n먼저 발화하는 쪽의 Down으로 영원히 이동합니다.",
       size=13, color=MUTED, leading=1.25)
    rows = [
        ["구성요소", "이름", "값/의미", "개수"],
        ["place", "Working / Down1 / Down2", "작동 중 / 고장1 흡수 / 고장2 흡수", "3"],
        ["timed transition", "Fail1 / Fail2", "평균 지연 100h / 50h (지수분포)", "2"],
        ["arc", "Working→Fail→Down 등", "화살표 4개, multiplicity 1", "4"],
        ["초기 marking", "(1, 0, 0)", "작동 상태에서 시작", "토큰 1"],
    ]
    tbl(s, 7.15, 1.95, 5.7, rows, col_w=[2.0,2.4,3.2,0.8], size=12, row_h=0.52, bold_col0=True)
    tx(s, 7.15, 4.75, 5.7, 0.6, "되돌아오는 arc가 없습니다 — 발화 한 번이면 끝납니다(흡수).",
       size=13, bold=True, color=INK)
    note(s, "1회차와 구조적 차이만 짚기: 순환 없음, 두 전이가 같은 place 공유. 상세 만들기는 20장부터.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "delay와 전이율(rate)", "같은 사건을 두 가지 숫자로 말하는 방법")
    def_card(s, 0.55, 1.75, 6.3, 2.35, "전이율 rate = 1 / 평균시간",
             "평균 100시간마다 일어나는 사건은 단위시간당 0.01번 일어납니다.\n"
             "Mercury 입력은 delay(평균), 계산은 rate — 환산을 늘 명시적으로.",
             formula="rate = 1/delay   [rate]=h⁻¹")
    rows = [
        ["전이", "delay (Mercury 입력)", "rate = 1/delay", "뜻"],
        ["Fail1", "100 h", "0.01 h⁻¹", "시간당 1% 꼴로 발화"],
        ["Fail2", "50 h", "0.02 h⁻¹", "Fail1의 두 배 빠름"],
        ["Repair (1회차)", "10 h", "0.1 h⁻¹", "참고 — 오늘 모델에는 없음"],
    ]
    tbl(s, 7.15, 1.95, 5.75, rows, col_w=[1.2,2.0,1.35,1.9], size=12, row_h=0.52, bold_col0=True)
    rect(s, 0.55, 4.15, 12.25, 1.25, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.35, 11.7, 0.9,
       "반드시 구분해야 하는 이유 — delay에 0.01을 넣으면 '평균 0.01시간마다 고장'(100h가 아니라 36초!)이 됩니다.\n"
       "Mercury는 둘 중 무엇을 원하는지 물어보지 않습니다. 입력 전에 단위를 적고 환산식을 남기는 것이 이 수업의 규칙입니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "SYLLABUS 수학 정의: Mercury delay는 평균시간이며 rate는 그 역수다")
    note(s, "이 표가 과제 '환산 근거' 제출 양식의 기초. h⁻¹ 단위 읽는 벑('매 시간'이 아니라 '단위시간당')도 구두로.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "발화 경쟁이란", "같은 입력 place를 공유하는 timed 전이")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.7, 2.2, 5.9, 3.5,
             places=[("Working", 0.1, 0.5, 1), ("Down1", 0.93, 0.12, 0), ("Down2", 0.93, 0.88, 0)],
             transitions=[("Fail1", 0.5, 0.12, "timed", None), ("Fail2", 0.5, 0.88, "timed", None)],
             arcs=[("Working", "Fail1", "io", None), ("Fail1", "Down1", "io", None),
                   ("Working", "Fail2", "io", None), ("Fail2", "Down2", "io", None)],
             place_d=0.62, size=11)
    tx(s, 0.7, 5.55, 5.9, 0.5, "두 전이 모두 활성 — #Working = 1 ≥ 1",
       size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A), align=PP_ALIGN.CENTER)
    bullets(s, 6.9, 2.15, 6.0, 3.4, [
        ("경쟁의 조건", "두 timed 전이의 입력 arc가 같은 place를 가리킵니다"),
        ("두 개의 시계", "활성된 순간 각 전이마다 지수 시계가 돕니다(평균 100h / 50h)"),
        ("다음 사건", "먼저 울리는 시계의 전이가 발화하고, 진 것의 시계는 무효"),
        ("되돌림 없음", "발화하면 토큰이 Working을 떠나 두 전이 모두 비활성 — 경쟁 종료"),
    ], size=14, gap=11)
    footer(s, "1회차 모델의 Fail·Repair는 입력 place가 달라(Up / Down) 같은 순간에 경쟁하지 않습니다")
    note(s, "'두 시계' 비유가 오늘의 핵심 직관. Token Game(26장)에서 활성 전이 2개가 동시에 초록인 것으로 눈으로 확인.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "무기억성과 다음 발화", "지수 시계는 '기다린 시간'을 잊습니다")
    def_card(s, 0.55, 1.75, 6.3, 1.9, "memoryless (무기억)",
             "지수분포의 남은 시간은 얼마나 기다렸는지와 무관하게 항상 같은 분포입니다.\n"
             "그래서 '지금 이 순간 어느 시계가 먼저 울릴까'는 항상 같은 확률 구조로 답할 수 있습니다.",
             formula="P(남은 시간 > t + s | 기다림 s) = P(남은 시간 > t)")
    bullets(s, 6.9, 1.95, 6.0, 3.6, [
        ("질문의 전환", "'고장 시점은 언제?' → '다음 발화는 어느 전이?'"),
        ("순간의 경쟁", "아주 짧은 dt 동안 Fail1 발화 확률 ≈ 0.01·dt, Fail2 ≈ 0.02·dt"),
        ("비가 답이다", "같은 dt 안에서 일어난다면 비율은 0.01 : 0.02 = 1 : 2"),
        ("왜 지수인가", "무기억성이 성립해야 이 계산이 매 순간 반복 가능 — 모델 가정(1회차에서 다룬 가정)"),
    ], size=14, gap=11)
    footer(s, "이 가정이 깨지는 경우(마모·점검 주기)는 14회차 위상형 분포에서 다룹니다")
    note(s, "dt 논증은 엄밀하지 않아도 됨 — '비율이 유지된다'는 감으로. 유도는 다음 장.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "첫 발화 확률 — 유도", "rate의 비가 곧 확률의 비입니다")
    chip(s, 0.55, 1.7, "기준값")
    steps_calc(s, 0.55, 2.3, 5.9, [
        ("전이율 환산", "λ₁ = 1/100 = 0.01 h⁻¹\nλ₂ = 1/50  = 0.02 h⁻¹"),
        ("총 발화 강도", "Λ = λ₁ + λ₂ = 0.03 h⁻¹\n'무언가 먼저 일어나는' 속도"),
        ("Fail1가 먼저일 확률", "λ₁ / Λ = 0.01/0.03\n= 1/3"),
        ("Fail2가 먼저일 확률", "λ₂ / Λ = 0.02/0.03\n= 2/3"),
    ], gap=1.02)
    rect(s, 6.9, 2.15, 5.95, 2.3, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.4, 5.4, 0.4, "일반 공식", size=15, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.2, 2.9, 5.4, 0.55, "P(전이 i가 먼저) = λᵢ / Σλⱼ", size=21, bold=True, color=INK, font=FM)
    tx(s, 7.2, 3.6, 5.4, 0.7,
       "활성된 모든 timed 전이의 rate를 더해 denominator.\n우선순위가 같을 때만 성립 — 즉시 전이 우선순위는 3회차.",
       size=12.5, color=TEXT, leading=1.3)
    rect(s, 6.9, 4.75, 5.95, 1.35, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.95, 5.4, 1.0,
       "직관 검산 — Fail2 시계가 평균적으로 두 배 빠르므로\n먼저 울릴 확률도 두 배. 1:2 비율 → 1/3, 2/3.",
       size=13, color=TEXT, leading=1.3)
    footer(s, "검산 규칙: 두 확률의 합은 1 (1/3 + 2/3) — 다른 누군가가 반드시 이깁니다")
    note(s, "합이 1 확인은 학생 습관화. '비율→정규화' 구조는 3회차 가중치, 6회차 분기 확률과 같은 골격.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "흡수 상태와 시간의 흐름", "유한 시간에는 '아직 아무것도 안 일어남'이 남습니다")
    ctmc_chain(s, 0.55, 2.1, 5.6, 3.5,
               states=[("Working", 0.12, 0.5, False, True),
                       ("Down1", 0.88, 0.15, True, False),
                       ("Down2", 0.88, 0.85, True, False)],
               arcs=[("Working", "Down1", "0.01 h⁻¹", 0.25),
                     ("Working", "Down2", "0.02 h⁻¹", -0.25)], d=0.72, size=12)
    tx(s, 0.55, 5.6, 5.6, 0.5, "이중 원 = 흡수 상태(나가는 화살표 없음)",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["시각 t", "P(Down1)", "P(Down2)", "P(Working) — 아직"],
        ["10 h", "0.0864", "0.1728", "0.7408"],
        ["100 h", "0.3167", "0.6335", "0.0498"],
        ["500 h", "0.3333", "0.6667", "≈ 0.0000"],
    ]
    tbl(s, 6.6, 2.2, 6.3, rows, col_w=[1.2,1.6,1.6,2.4], size=13, row_h=0.52, bold_col0=True)
    tx(s, 6.6, 4.5, 6.3, 1.0,
       "세 확률의 합은 항상 1. 흡수 확률은 (1/3)(1−e^(−0.03t)), (2/3)(1−e^(−0.03t))\n으로 늘어나고, 그 차이만큼 Working에 남습니다. t→∞에서 1/3, 2/3 도달.",
       size=13, color=TEXT, leading=1.3)
    footer(s, "표의 값은 계산 규칙 예고 — 실측 대조는 36장. 0.03 = λ₁+λ₂")
    note(s, "'유한 시점에서 1/3보다 작은 이유'가 학생이 가장 많이 헷갈리는 부분. 남은 확률=아직 발화 전으로 설명.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 시스템 정의", "두 고장 모드가 경쟁하는 장비")
    rect(s, 0.55, 1.8, 4.3, 3.3, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "시스템 가정", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 3.75, 2.4,
       "장비 한 대가 두 가지 방식으로\n멈출 수 있습니다.\n\n• 전원 계열 고장 — 평균 100h 간격\n• 통신 계열 고장 — 평균 50h 간격\n\n먼저 오는 쪽의 고장 상태로\n영구 정지한다(수리 없음).",
       size=13, color=TEXT, leading=1.4)
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["상태", "Working", "정상 작동 중", "—"],
        ["상태", "Down1", "고장1 흡수(전원 계열)", "—"],
        ["상태", "Down2", "고장2 흡수(통신 계열)", "—"],
        ["사건", "Fail1", "전원 계열 고장 발생", "평균 100h마다"],
        ["사건", "Fail2", "통신 계열 고장 발생", "평균 50h마다"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[0.9,1.7,3.2,1.9], size=13, row_h=0.5, bold_col0=True)
    tx(s, 5.3, 5.15, 7.4, 0.6,
       "수리 전이를 뺀 이유 — 오늘 질문은 '어느 고장이 먼저인가' 하나에만 있습니다.\n모델 범위를 질문에 맞게 좁히는 것이 1회차의 교훈입니다.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "이 표가 곧 모델 명세입니다. 20–24장에서 이 표를 그림으로 옮깁니다.")
    note(s, "'수리 없음'은 가정이며 한계 — 실제 시스템엔 수리가 있음. 7회차 정상상태에서 수리 있는 모델로 확장 예고.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "marking 상태", "세 개뿐입니다 — 그리고 둘은 흡수")
    chip(s, 0.55, 1.62, "모식도")
    marks = [("M0 = (1, 0, 0)", "Working — 출발", 1, 0, 0),
             ("M1 = (0, 1, 0)", "Down1 — Fail1 승리", 0, 1, 0),
             ("M2 = (0, 0, 1)", "Down2 — Fail2 승리", 0, 0, 1)]
    for i, (cap, sub, w, d1, d2) in enumerate(marks):
        x = 0.55 + i*4.2
        pn_model(s, x+0.25, 2.15, 3.6, 2.9,
                 places=[("Working", 0.1, 0.5, w), ("Down1", 0.93, 0.12, d1), ("Down2", 0.93, 0.88, d2)],
                 transitions=[("F1", 0.5, 0.12, "timed", None), ("F2", 0.5, 0.88, "timed", None)],
                 arcs=[("Working", "F1", "io", None), ("F1", "Down1", "io", None),
                       ("Working", "F2", "io", None), ("F2", "Down2", "io", None)],
                 place_d=0.5, size=9.5)
        tx(s, x+0.25, 5.12, 3.6, 0.3, cap, size=13, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
        tx(s, x+0.25, 5.45, 3.6, 0.3, sub, size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 5.85, 12.2, 0.7,
       "M1·M2에서는 활성 전이가 하나도 없습니다(어떤 입력 place도 비어 있음) — 모델이 멈추는 것이 아니라 '끝난' 것입니다.\n"
       "marking 순서는 ( #Working, #Down1, #Down2 ) 표기로 고정합니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "1회차 (1,0)/(0,1) 표기의 3원소 확장. 흡수=활성 전이 0개 정의를 여기서 확정.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "파라미터 환산표", "이 표 하나가 오늘 계산의 전부입니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "delay (입력값)", "rate = 1/delay", "설명"],
        ["Fail1", "100 h", "0.01 h⁻¹", "전원 계열 고장"],
        ["Fail2", "50 h", "0.02 h⁻¹", "통신 계열 고장 — 두 배 빠름"],
        ["합 Λ", "—", "0.03 h⁻¹", "무언가 먼저 일어나는 총 속도"],
        ["첫 발화 비", "—", "0.01 : 0.02", "정규화 → 1/3 : 2/3"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[1.3,1.9,2.0,2.6], size=13.5, row_h=0.55, bold_col0=True)
    rect(s, 8.3, 2.0, 4.5, 2.9, fill=ATINT, round_=0.05)
    tx(s, 8.55, 2.25, 4.0, 0.4, "단위 규칙 (1회차에서 정한 규칙 계속)", size=13.5, bold=True, color=AMBER)
    tx(s, 8.55, 2.7, 4.05, 2.0,
       "시간 단위는 h로 통일.\n\nrate의 단위는 h⁻¹ — '단위시간당 횟수'.\n\n0.01 h⁻¹ = 100시간에 평균 1번.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.15, 7.3, 1.0,
       "검산 — 두 rate의 비 0.01:0.02 = 1:2. 확률로 정규화하면 합이 1이 되도록:\n1/(1+2) = 1/3, 2/(1+2) = 2/3.",
       size=13.5, bold=True, color=INK, leading=1.3)
    footer(s, "Mercury에는 rate가 아닌 delay=100, 50을 입력합니다 — 29장 입력 표")
    note(s, "학생 과제 제출 양식 = 이 표 형식(delay, rate, 단위, 근거).")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "손계산 ① — 첫 발화 확률", "Mercury를 켜기 전에 숫자를 예약합니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("활성 확인", "M0=(1,0,0)에서 Fail1·Fail2\n모두 입력 #Working=1 ≥ 1 → 활성"),
        ("rate 환산", "λ₁=0.01, λ₂=0.02 (h⁻¹)\n경쟁 우선순위 같음(기본 1)"),
        ("비율과 정규화", "0.01:0.02 = 1:2\n합 3으로 나눔"),
        ("결과", "P(Fail1 먼저)=1/3≈0.3333\nP(Fail2 먼저)=2/3≈0.6667"),
    ], gap=1.05)
    rect(s, 6.9, 2.15, 5.95, 1.9, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "이 숫자의 의미", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.2, 2.85, 5.4, 1.1,
       "같은 장비 100대가 있으면 약 33대는 전원 계열로, 67대는 통신 계열로\n멈춘다는 뜻. 실험 반복의 비율이지 특정 한 대의 운명은 아닙니다.",
       size=13, color=TEXT, leading=1.3)
    rect(s, 6.9, 4.3, 5.95, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.5, 5.4, 1.15,
       "예약 — 이 값은 t→∞의 흡수 확률입니다.\n유한 시간 t에서는 더 작습니다(다음 장 유도).\n실측과 대조할 때 이 구분을 반드시 씁니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "'예약' 개념(예측을 먼저 적어두는 습관)은 계획서의 예측 문제 원칙.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "손계산 ② — 시간이 지나면", "남은 확률이 e^(−0.03t)로 줄어듭니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("아무것도 안 일어남", "P(Working 유지, t) = e^(−Λt)\n= e^(−0.03t)"),
        ("탈출한 확률", "1 − e^(−0.03t)\n시간이 지나면 1로 감"),
        ("경쟁 반영", "탈출한 가운데 Fail1 비중 1/3,\nFail2 비중 2/3"),
        ("결과 식", "P(Down1, t) = (1/3)(1−e^(−0.03t))\nP(Down2, t) = (2/3)(1−e^(−0.03t))"),
    ], gap=1.05)
    rows = [
        ["t (h)", "e^(−0.03t)", "P(Down1)", "P(Down2)"],
        ["10", "0.740818", "0.086394", "0.172788"],
        ["100", "0.049787", "0.316738", "0.633476"],
        ["200", "0.002479", "0.332506", "0.665015"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[1.1,1.75,1.5,1.5], size=13, row_h=0.5, bold_col0=True)
    tx(s, 6.9, 4.4, 5.95, 1.3,
       "유도 표 — 이 값들이 오늘의 해석 기준값입니다.\n실측 대조는 36장. e^(−0.03·10)=e^(−0.3) 같은\n계산은 전자계산기 또는 표 값을 씁니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "e^(−Λt) 유도 자체(적분)는 6회차 — 오늘은 '남은 확률' 구조로 사용")
    note(s, "유도 없이 구조만: 탈출확률×비율. 시정수 1/0.03≈33h 언급하면 곡선 해석(36장)이 쉬워짐.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "토큰 보존", "모든 발화에서 #Working+#Down1+#Down2 = 1")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["발화", "#Working", "#Down1", "#Down2", "합"],
        ["Fail1", "−1", "+1", "0", "1 → 1 (보존)"],
        ["Fail2", "−1", "0", "+1", "1 → 1 (보존)"],
    ]
    tbl(s, 0.55, 2.0, 6.8, rows, col_w=[1.3,1.5,1.3,1.3,2.0], size=13, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 3.95, 6.7, 2.0, [
        ("확률 버전 보존", "P(Working) + P(Down1) + P(Down2) = 1 — 모든 시각에서"),
        ("실측 검산법", "실행 결과의 두 확률을 더해 1에서 빼면 '아직' 확률"),
        ("1회차와 비교", "그때는 #Up+#Down=1 (두 상태), 오늘은 세 상태"),
    ], size=13.5, gap=10)
    rect(s, 7.6, 2.0, 5.25, 3.4, fill=TINT, round_=0.05)
    tx(s, 7.85, 2.25, 4.75, 0.4, "구조 검증 관점 (5회차 예고)", size=13.5, bold=True, color=PRIMARY)
    tx(s, 7.85, 2.7, 4.8, 2.5,
       "보존 법칙은 그림만 봐도 확인됩니다 —\n\n• Working에서 나가는 arc 2개(−1씩)\n• Down1·Down2로 들어오는 arc 각 1개(+1)\n• 어느 발화에서도 장비 토큰은 사라지지 않음\n\n행렬(invariant)로 증명하는 방법은 5회차.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "보존=3상태 확률 합 1로 연결. 실측 검산(1−p1−p2)은 34장에서 실제 숫자로.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "종이 연습 — 경쟁 시나리오", "빈칸을 채우며 흐름을 확인합니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["단계", "활성 전이", "다음 발화 확률", "발화 후 marking"],
        ["0 (시작)", "Fail1, Fail2 동시", "1/3 : 2/3", "(1, 0, 0)"],
        ["1-a", "Fail1 승리", "— (흡수)", "(0, 1, 0)"],
        ["1-b", "Fail2 승리", "— (흡수)", "(0, 0, 1)"],
        ["2", "□", "□", "□"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[1.1,2.1,2.0,2.1], size=13, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.1, 7.2, 0.8,
       "정답 — 2단계: 어떤 marking(M1·M2)에서도 활성 전이 없음, 발화 확률도 없음, marking 불변.\n"
       "경쟁은 딱 한 번 일어나고 끝납니다.",
       size=12.5, color=MUTED, leading=1.3)
    rect(s, 8.15, 2.0, 4.65, 3.4, fill=WHITE, line=LINE, lw=1.2, round_=0.04)
    tx(s, 8.4, 2.25, 4.15, 0.4, "강의 중 발화 — 질문 2개", size=14, bold=True, color=PRIMARY)
    tx(s, 8.4, 2.75, 4.2, 2.5,
       "질문 1 — delay가 100h, 100h로 같으면 첫 발화 확률은?\n\n질문 2 — Fail2가 먼저 발화한 뒤, 그 시계는 어떻게 되는가?\n\n(답은 26–27장 Token Game에서 확인)",
       size=13, color=TEXT, leading=1.4)
    note(s, "답: 1/2·1/2 / 진 시계는 무효(취소) — 발화하지 못한 채 사라짐. 3회차 1:1 실측(0.499999999)과 연결.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "예측 문제 — delay를 바꾸면", "Mercury를 고치기 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. Fail2의 delay를 50h에서 25h로 줄이면(고장이 더 자주),\n첫 발화 확률은 어떻게 바뀔까? 새로운 1/3 자리를 계산해 보세요.",
       size=20, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.9, 12.2, 1.4, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.12, 11.6, 1.0,
       "힌트 — 환산부터: λ₂ = 1/25 = 0.04 h⁻¹. 비율 0.01 : 0.04.\n비율을 정규화해 두 확률의 합을 1로 만들어 보세요.",
       size=14.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.7, 12.2, 0.8,
       "정답과 실제 재실행 결과는 38장·40장에서 확인합니다. 예측을 지금 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답: 1/5·4/5. '더 자주 고장 나는 쪽 확률↑' 방향 감각 + rate 비 계산 둘 다 확인.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "Mercury로 만들기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "입력(소비)", "출력(생성)", "delay", "rate"],
        ["Fail1", "Working 1개", "Down1 1개", "100 h", "0.01 h⁻¹"],
        ["Fail2", "Working 1개", "Down2 1개", "50 h", "0.02 h⁻¹"],
    ]
    tbl(s, 0.55, 2.0, 6.7, rows, col_w=[0.9,1.6,1.6,1.2,1.5], size=12.5, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 4.0, 6.6, 2.2, [
        ("경쟁 조건 점검", "두 전이의 입력이 같은 place(Working) — OK"),
        ("상태공간 점검", "도달 marking = {(1,0,0), (0,1,0), (0,0,1)}"),
        ("흡수 점검", "M1·M2에서 활성 전이 0개 — 되돌아옴 없음"),
        ("준비 완료", "이제 Mercury 입력으로 옮깁니다 (20장~)"),
    ], size=13.5, gap=9)
    rect(s, 7.5, 2.0, 5.3, 3.3, fill=GTINT, round_=0.05)
    tx(s, 7.75, 2.25, 4.8, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.75, 2.72, 4.85, 2.4,
       "[v] place 3개 이름·의미 확정\n[v] transition 2개 delay·rate 확정\n[v] arc 4개 — 두 전이가 Working 공유\n[v] 초기 marking (1,0,0)\n[v] 첫 발화 확률 1/3·2/3 유도\n[v] 흡수·보존 확인",
       size=12.5, color=TEXT, font=F, leading=1.5)
    note(s, "여기까지 약 55분. 이후 절반은 Mercury 조작·실행.")

# ---------- D. 설계·Mercury 만들기 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "1회차와 같은 절차 — 새로운 것은 없습니다")
    steps = [("place 배치", "Working, Down1, Down2", 21),
             ("속성·marking", "이름과 초기 토큰 (1,0,0)", 22),
             ("transition 배치", "Fail1, Fail2 timed 2개", 23),
             ("arc 연결·저장", "두 전이가 Working 공유", 24)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.75, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.1, 2.7, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.55, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.1)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.55, 12.2, 0.4,
       "1회차 대비 차이 — place 2→3개, 순환 없음(되돌리는 arc 없음), delay 100/50.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 0.9,
       "조작 자체는 1회차에서 전부 배웠습니다. 오늘은 '무엇을 넣을지'가 다를 뿐입니다 —\n이 회차부터 조작 슬라이드는 간결하게, 설계·해석에 시간을 더 씁니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "이후 회차들의 기본 운용: 조작은 1회차 매뉴얼을 참조하고 새 요소만 새 장으로.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "place 설계", "상태 3개 — 흡수 둘, 출발 하나")
    rows = [
        ["place", "뜻", "토큰 1개의 의미", "초기값"],
        ["Working", "정상 작동 중", "장비가 살아 있음", "1"],
        ["Down1", "전원 계열 고장(흡수)", "장비가 고장1로 정지", "0"],
        ["Down2", "통신 계열 고장(흡수)", "장비가 고장2로 정지", "0"],
    ]
    tbl(s, 0.55, 1.95, 7.5, rows, col_w=[1.3,2.2,2.6,1.0], size=13, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.5, 7.4, 1.7, [
        ("이름 규칙", "1회차와 동일 — 알파벳 시작·영숫자·밑줄"),
        ("표기 고정", "marking 순서 (Working, Down1, Down2)를 덱 전체에서 유지"),
    ], size=13.5, gap=10)
    img_h(s, f"{FIG}/fig49_place_props.png", 8.4, 2.1, 4.3, 2.9)
    tx(s, 8.4, 5.15, 4.3, 0.5, "Place Properties — Marking=1 입력 위치 (매뉴얼 Figure 49)\n나머지 두 place는 0(기본값 그대로)",
       size=11, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    note(s, "1회차 복습 화면 재사용. 새 place 만들기 3분이면 충분.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "transition 설계", "timed 2개 — delay가 오늘의 핵심 입력")
    rows = [
        ["전이", "종류", "입력 → 출력", "Delay", "rate"],
        ["Fail1", "timed (지수)", "Working → Down1", "100 h", "0.01 h⁻¹"],
        ["Fail2", "timed (지수)", "Working → Down2", "50 h", "0.02 h⁻¹"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.0,1.5,1.9,1.1,1.2], size=13, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.3, 7.6, 1.5, fill=ATINT, round_=0.05)
    tx(s, 0.8, 4.5, 7.1, 0.35, "delay vs rate — 마지막 점검", size=13.5, bold=True, color=AMBER)
    tx(s, 0.8, 4.9, 7.15, 0.85,
       "Mercury 입력란에 넣는 것: delay(평균) 100과 50.\n계산기로 확인하는 것: rate 0.01과 0.02. 입력 직전에 표로 대조합니다.",
       size=12.5, color=TEXT, leading=1.3)
    img_h(s, f"{FIG}/fig44_timed_props.png", 8.5, 2.1, 4.2, 4.2)
    tx(s, 8.5, 6.4, 4.2, 0.3, "Timed Transition Properties (매뉴얼 Figure 44)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "immediate 버튼(툴바 4번)은 오늘 사용 안 함 — 3회차. Priority도 기본 1 그대로(경쟁은 우선순위 같을 때).")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "arc 설계", "화살표 4개 — 경쟁의 조건이 여기서 만들어집니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["arc", "방향", "역할"],
        ["arc 1", "Working → Fail1", "Fail1의 입력 — #Working≥1이면 활성"],
        ["arc 2", "Fail1 → Down1", "Fail1의 출력 — 발화 시 Down1에 토큰"],
        ["arc 3", "Working → Fail2", "Fail2의 입력 — arc 1과 같은 place!"],
        ["arc 4", "Fail2 → Down2", "Fail2의 출력 — 발화 시 Down2에 토큰"],
    ]
    tbl(s, 0.55, 2.0, 6.4, rows, col_w=[0.8,2.0,3.4], size=12.5, row_h=0.5, bold_col0=True)
    rect(s, 0.55, 4.85, 6.4, 1.3, fill=GTINT, round_=0.05)
    tx(s, 0.8, 5.05, 5.9, 0.95,
       "핵심 — arc 1과 arc 3이 같은 place를 가리키는 구조가 '경쟁'입니다.\n"
       "순환(되돌아오는 arc)이 없는 것이 '흡수'입니다. 그림 구조 = 모델 의미.",
       size=12.5, color=TEXT, leading=1.3)
    pn_model(s, 7.5, 2.1, 5.3, 4.1,
             places=[("Working", 0.1, 0.5, 1), ("Down1", 0.93, 0.12, 0), ("Down2", 0.93, 0.88, 0)],
             transitions=[("Fail1", 0.5, 0.12, "timed", None), ("Fail2", 0.5, 0.88, "timed", None)],
             arcs=[("Working", "Fail1", "io", None), ("Fail1", "Down1", "io", None),
                   ("Working", "Fail2", "io", None), ("Fail2", "Down2", "io", None)],
             place_d=0.62, size=11)
    note(s, "arc 반대 방향 실험(Working 대신 Down에 입력)은 흡수가 깨지는 반례 — 질문 나오면 5회차 불변량으로 연결.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "파라미터 확정", "이 표 하나가 Mercury 입력값의 전부입니다")
    rows = [
        ["항목", "값", "Mercury 입력 위치", "단위"],
        ["Working 초기 marking", "1", "Place Properties → Marking", "개"],
        ["Down1·Down2 초기 marking", "0 (기본)", "Place Properties", "개"],
        ["Fail1 분포·Delay", "Exponential, 100", "Timed Transition Properties", "h"],
        ["Fail2 분포·Delay", "Exponential, 50", "Timed Transition Properties", "h"],
        ["arc multiplicity", "1 (기본)", "Arc Properties", "개"],
        ["우선순위(Priority)", "1 (기본)", "Timed Transition Properties", "—"],
    ]
    tbl(s, 0.55, 1.95, 9.0, rows, col_w=[2.7,1.9,3.5,0.8], size=12.5, row_h=0.5, bold_col0=True)
    rect(s, 9.85, 1.95, 2.95, 3.5, fill=TINT, round_=0.05)
    tx(s, 10.1, 2.2, 2.5, 0.4, "관찰 계획", size=13.5, bold=True, color=PRIMARY)
    tx(s, 10.1, 2.65, 2.5, 2.6,
       "시점 t = 10, 50, 100,\n200, 500 h에\n\nP{#Down1=1}과\nP{#Down2=1}을 읽습니다.\n\n유도값은 15장 표.",
       size=12, color=TEXT, leading=1.3)
    footer(s, "강사용 검산 기준(계획서): 첫 발화 확률 1/3·2/3 — 유한 시점 흡수 확률은 이 값에 접근")
    note(s, "관찰 시점 선정 이유: 시정수 33h의 배수들 + 500h(사실상 수렴). 학생이 고르게 하면 좋은 토론.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "Token Game — 경쟁이 눈에 보입니다", "활성 전이가 두 개 동시에 켜집니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig98_token_game_on.png", 0.6, 2.05, 7.4, 4.2)
    tx(s, 0.6, 6.35, 7.4, 0.3, "Token Game On (매뉴얼 Figure 98) — 활성 전이가 초록으로 강조",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 8.3, 2.15, 4.5, 3.4, [
        ("1회차와 다른 점", "초록 전이가 하나가 아니라 둘 — Fail1·Fail2 동시 활성"),
        ("발화", "둘 중 하나를 더블클릭하면 경쟁이 '끝난' 모습만 볼 수 있음"),
        ("Token Game의 한계", "어느 쪽이 이길지는 보여주지 않음 — 확률은 해석 실행(32장~)"),
        ("되돌리기", "Undo(Ctrl+Z)로 M0 복귀 후 반복 — 다른 쪽도 선택 가능"),
    ], size=13, gap=11)
    note(s, "'Token Game은 순서 검증 도구, 확률은 해석의 몫' — 1회차 43장 원칙의 경쟁 버전.")
