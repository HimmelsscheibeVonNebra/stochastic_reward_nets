# -*- coding: utf-8 -*-
"""8회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # lecture08 루트

def _res(path):
    rows = []
    for ln in open(path):
        if ln.startswith("RESULT,"):
            f = ln.strip().split(",")
            rows.append((float(f[2]), *[float(v) for v in f[3:]]))
    return rows

# 실측 원본 (results/rewards2_stdout.txt) — (0, P{#Up>0}, E{#Up}, π(#Up=2), π(#Up=1), π(#Up=0))
R2 = _res(os.path.join(RUN, "results", "rewards2_stdout.txt"))
UP1, EUP, P2, P1, P0 = R2[0][1], R2[0][2], R2[0][3], R2[0][4], R2[0][5]

# 4회차 모델(장비 2·인력 1) 공통 그림 — 인력 반환 arc는 오프셋해 수동으로 그림
def _shared(s, x, y, w, h, place_d=0.6, size=11):
    pos = pn_model(s, x, y, w, h,
        places=[("Up", 0.08, 0.26, 2), ("Down", 0.92, 0.55, 0), ("Repairman", 0.08, 0.85, 1)],
        transitions=[("Fail", 0.45, 0.26, "timed", None), ("Repair", 0.5, 0.72, "timed", None)],
        arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
              ("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
              ("Repairman", "Repair", "io", None)],
        place_d=place_d, size=size)
    rep, man = pos["Repair"], pos["Repairman"]
    dx, dy = man[0]-rep[0], man[1]-rep[1]
    L = math.hypot(dx, dy) or 1e-6
    ux, uy = dx/L, dy/L
    nx_, ny_ = -uy, ux
    off = 0.14
    sx, sy = rep[0]+ux*0.15+nx_*off, rep[1]+uy*0.15+ny_*off
    ex, ey = man[0]-ux*(place_d/2+0.04)+nx_*off, man[1]-uy*(place_d/2+0.04)+ny_*off
    arrow(s, sx, sy, ex, ey, color=PRIMARY, w=1.8)
    return pos

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    GREY = RGBColor(0x3E, 0x5A, 0x72)
    # 모티프: 세 marking에 보상 점수가 붙는 그림
    xs = [8.0, 9.7, 11.4]
    toks = [2, 1, 0]
    rs = ["r = 2", "r = 1", "r = 0"]
    pis = ["π=0.8197", "π=0.1639", "π=0.0164"]
    for i, (cx, k) in enumerate(zip(xs, toks)):
        circle(s, cx, 2.7, 0.72, fill=INK, line=LIGHT if k else GREY, lw=2.0)
        if k == 2:
            circle(s, cx-0.13, 2.7, 0.15, fill=LGREEN, line=None)
            circle(s, cx+0.13, 2.7, 0.15, fill=LGREEN, line=None)
        elif k == 1:
            circle(s, cx, 2.7, 0.15, fill=LGREEN, line=None)
        tx(s, cx-0.75, 3.18, 1.5, 0.3, f"#Up = {k}", size=11, bold=True, color=LIGHT,
           align=PP_ALIGN.CENTER)
        tx(s, cx-0.75, 2.02, 1.5, 0.3, rs[i], size=12.5, bold=True, color=LGREEN,
           font=FM, align=PP_ALIGN.CENTER)
        tx(s, cx-0.75, 3.52, 1.5, 0.3, pis[i], size=10, color=GREY, font=FM, align=PP_ALIGN.CENTER)
        if i < 2:
            arrow(s, cx+0.42, 2.7, xs[i+1]-0.42, 2.7, color=GREY, w=1.8)
    tx(s, 7.6, 4.15, 4.2, 0.35, "E{#Up} = Σ π·r = 1.803", size=14, bold=True,
       color=LGREEN, font=FM, align=PP_ALIGN.CENTER)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 8회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "SRN과 보상", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.05, 6.3, 0.95,
       "marking마다 점수(보상)를 매기면 상태 분포 π가\n곧바로 성능 지표가 됩니다 — 확률에서 대수로,\n“있을까?”에서 “몇 대일까?”로.",
       size=14.5, color=LIGHT, leading=1.3)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "과정 이름 SRN의 R(reward)을 정식으로 여는 회차. 표지 그림=오늘 핵심 구조(π×r). 무대는 4회차 2장비 모델.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“장비 2대·수리 인력 1명 시스템에서 —\n지금 이 순간 한 대라도 작동할 확률은?\n평균적으로 몇 대가 작동하고 있나?”",
       size=24, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.95, 6.9, 2.4, [
        ("오늘의 산출물 ①", "보상표 2종 — r=1{#Up>0}와 r=#Up"),
        ("오늘의 산출물 ②", "Mercury metric 5개 실행 — P{·}·E{·}·π 분포"),
        ("오늘의 산출물 ③", "π×r 곱셈 검산 — 실행값과 손계산의 대조"),
    ], size=15.5, gap=12)
    stat(s, 7.9, 2.15, 5.1, "0.9836", "P{#Up>0} — 한 대라도 작동 (실측)", color=PRIMARY, size=32, lsize=13)
    stat(s, 7.9, 3.75, 5.1, "1.8033", "E{#Up} — 평균 작동 대수 (실측)", color=ACCENT, size=32, lsize=13)
    tx(s, 7.9, 5.35, 5.1, 0.6, "4회차에 만든 모델, 7회차에 배운 π — 오늘은 이 둘을 곱합니다.",
       size=12.5, color=MUTED, leading=1.25)
    note(s, "P는 '확률 질문', E는 '대수 질문' — 같은 π에서 두 종류 답이 나옴이 오늘의 첫 메시지. 값은 results 실측.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("보상 함수 정의", "marking마다 점수 r(M)를 대응시켜 지표를 설계합니다"),
        ("지시·기대 보상 구분", "r=1{조건}은 P{조건}, r=개수는 E{개수}로 대응"),
        ("π×r 검산", "Σπ(M)·r(M)을 손으로 계산해 실행값과 대조합니다"),
        ("Metric 식 문법", "P{·}·E{·} 작성 규칙(괄호·공백·상수)을 지킵니다"),
        ("Mercury 실행", "Stationary Analysis로 metric 5개를 구하고 읽습니다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 “보상식 유도·지표 비교표”는 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "과정 학습목표 3번(보상 지표 정의·해석)의 본체. 9회차는 같은 도구로 설계 비교로 확장.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "4회차 모델과 7회차 π를 하나로")
    cols = [
        ("앞회차에서 가져온 것", PRIMARY, TINT, [
            ("2장비·1인력 모델", "4회차 — Up 2토큰, Repairman, InfiniteServer"),
            ("정상상태 π", "7회차 — πQ=0·stationaryAnalysis"),
            ("지표식 경험", "P{#Up=1}(1회차), P{#A=1}(6회차) — 전부 보상이었습니다"),
            ("Metric 창 입문", "1회차 41·49장 — 오늘 본격 사용"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("보상 함수 r(M)", "marking마다 점수 — 6장"),
            ("지시 보상", "r=1{조건} → P{조건} — 7장"),
            ("기대 보상", "E{r}=Σπ·r → E{#Up} — 8장"),
            ("Metric 식 문법", "괄호·공백·부동소수 규칙 — 17장"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("과도 보상", "시간에 따른 지표 — 10회차"),
            ("시뮬레이션", "12–13회차"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=13, gap=10, dot=c)
    note(s, "'이미 보상을 써 왔다'(1회차 9장 예고)가 오늘의 복선 — B섹션에서 회수.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 결과 미리 보기", "오늘 만들 보상표와 실행값")
    chip(s, 0.55, 1.62, "모식도")
    _shared(s, 0.55, 2.15, 6.0, 3.4, place_d=0.62, size=11)
    tx(s, 0.55, 5.6, 6.0, 0.6,
       "4회차 모델 그대로 — 장비 2토큰(Up), 인력 1토큰(Repairman).\n고장 나면 인력이 한 건만 수리합니다.",
       size=12.5, color=MUTED, leading=1.3)
    rows = [
        ["지표", "보상 r", "metric 식", "실행값(실측)"],
        ["한 대 이상 작동 확률", "1{#Up>0}", "P{#Up>0}", f"{UP1:.6f}"],
        ["평균 작동 대수", "#Up", "E{#Up}", f"{EUP:.6f}"],
        ["π 분포 (2·1·0대)", "—", "P{#Up=k}", f"{P2:.6f} · {P1:.6f} · {P0:.6f}"],
    ]
    tbl(s, 6.9, 1.95, 5.9, rows, col_w=[1.9,1.0,1.3,2.2], size=11, row_h=0.62, bold_col0=True)
    tx(s, 6.9, 4.85, 5.9, 1.2,
       "같은 모델·같은 π에서 세 가지 답 — 확률(0.9836),\n대수(1.8033), 분포(0.82·0.16·0.02).\n차이는 오직 '점수를 어떻게 매겼는가'입니다.",
       size=13, bold=True, color=INK, leading=1.35)
    note(s, "보상이 지표를 결정한다는 것이 오늘 한 줄 요약. 실행값은 이미 실측된 results 원본 — C섹션에서 손으로 재현.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "보상 함수 r(M)", "marking마다 점수를 매깁니다")
    def_card(s, 0.55, 1.75, 6.3, 2.15, "보상 함수 (reward function)",
        "각 marking M에 실수 점수 r(M)를 대응시키는 함수.\n"
        "“이 상태가 얼마나 좋은가”를 모델 안에 넣는 장치입니다.",
        formula="r : marking → 점수   (예: r(M) = #Up)")
    rows = [
        ["marking", "뜻", "r = #Up", "r = 1{#Up>0}"],
        ["#Up=2 (둘 다 작동)", "완전 가동", "2", "1"],
        ["#Up=1 (한 대 작동)", "부분 가동", "1", "1"],
        ["#Up=0 (모두 정지)", "서비스 중단", "0", "0"],
    ]
    tbl(s, 6.9, 1.95, 5.9, rows, col_w=[2.1,1.3,0.9,1.2], size=12, row_h=0.56, bold_col0=True)
    tx(s, 6.9, 4.6, 5.9, 1.0,
       "같은 marking 열에 다른 점수 열을 얹은 것이\n보상표 — 오늘 만들 표 2종의 전부입니다(14장).",
       size=12.5, color=MUTED, leading=1.3)
    rect(s, 0.55, 4.2, 6.3, 1.6, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.4, 5.8, 1.2,
       "점수는 질문이 정합니다 —\n"
       "“몇 대나 돌아가나?” → 대수 그대로 #Up\n"
       "“서비스가 살아 있나?” → 조건식 1{#Up>0}\n"
       "가중치가 필요하면 2대=5점, 1대=1점 같은 표도 가능합니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "Mercury에서는 보상이 metric 식(P{·}·E{·})으로 표현됩니다 — 17장 문법")
    note(s, "'보상=점수'라는 낱말이 어색하면 '채점표'로. 질문→채점표→식의 순서가 지표 설계 순서.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "지시 보상 — 확률로 답하는 지표", "r = 1{조건} 이면 P{조건}이 됩니다")
    def_card(s, 0.55, 1.75, 6.3, 2.15, "지시 보상 (indicator reward)",
        "조건이 참인 marking에만 1점, 아니면 0점.\n"
        "기대값은 “조건을 만족하는 marking에 있을 확률”이 됩니다.",
        formula="E[1{c}] = Σ_{M: c참} π(M) = P{c}")
    rows = [
        ["질문", "조건 c", "metric 식", "오늘 실행값"],
        ["한 대라도 작동?", "#Up>0", "P{#Up>0}", f"{UP1:.6f}"],
        ["모두 정지?", "#Up=0", "P{#Up=0}", f"{P0:.6f}"],
        ["둘 다 작동?", "#Up=2", "P{#Up=2}", f"{P2:.6f}"],
    ]
    tbl(s, 6.9, 1.95, 5.9, rows, col_w=[1.7,1.2,1.4,1.6], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 6.9, 4.5, 5.9, 1.2,
       "1회차의 P{#Up=1}도 같은 구조였습니다 —\n“작동 marking에 있을 확률” = 지시 보상의 기대값.\n"
       "확률 질문은 전부 이 틀로 들어갑니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.2, 6.3, 1.6, fill=GTINT, round_=0.05)
    tx(s, 0.85, 4.4, 5.8, 1.2,
       "계산 구조 — π(#Up=2)와 π(#Up=1)을 더하면\nP{#Up>0}가 됩니다.\n"
       "0.819672 + 0.163934 = 0.983607 ✓\n(검산은 15장에서 표로)",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "'확률=지시 보상의 기대값' — 이 관점이 9장(1회차 회수)의 복선. 조건 결합 문법은 17장.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "기대 보상 — 대수로 답하는 지표", "r = #Up 이면 E{#Up}가 됩니다")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "기대 보상 (expected reward)",
        "정상상태에서 본 보상의 평균 — 각 marking의\nπ에 그 marking의 점수 r을 곱해 모두 더합니다.",
        formula="E{r} = Σ π(M) · r(M)")
    steps_calc(s, 6.9, 2.0, 5.9, [
        ("점수 곱하기", "2 × π(#Up=2) = 2 × 0.819672\n1 × π(#Up=1) = 1 × 0.163934"),
        ("더하기", "1.639344 + 0.163934\n= 1.803279"),
        ("오늘 실행값", f"E{{#Up}} = {EUP:.6f}\n— 손계산과 일치 (16장)"),
    ], gap=1.15)
    tx(s, 0.55, 4.35, 6.3, 1.2,
       "“평균 작동 대수 1.803” — 확률 하나(π)로 대수 답이 나왔습니다.\n"
       "같은 방식으로 평균 정지 대수(E{#Down}), 가중 가용도, 처리율까지\n모든 '평균' 지표가 이 곱셈 하나로 정의됩니다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "확률의 합(7장)과 점수의 합(8장) — P{·}와 E{·}의 차이는 보상이 0/1이냐 대수냐뿐입니다")
    note(s, "E{#Up}=Σπ·r 계산을 이 장에서 미리 보여줌 — C섹션 16장에서 표로 재확인. 1.803은 '2대 중 평균 1.8대'.")
def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "보상의 시간 평균 = 성능 지표", "실무의 지표들이 전부 이 언어입니다")
    cards = [
        ("가용도", "r = 1{#Up>0}", "장기 '서비스 생존' 비율 — SLA의 기본", PRIMARY, TINT),
        ("평균 가용 자원", "r = #Up", "용량 계획 — 평균 1.803대가 일함", ACCENT, GTINT),
        ("처리율·생산성", "r = c·#Up", "가동 대수×처리속도 c — Definition으로", AMBER, ATINT),
    ]
    for i, (t, f, d, c, tint) in enumerate(cards):
        y = 1.85 + i*1.32
        rect(s, 0.55, y, 12.3, 1.12, fill=tint, round_=0.05)
        tx(s, 0.85, y+0.14, 2.6, 0.4, t, size=15, bold=True, color=c)
        tx(s, 0.85, y+0.58, 2.6, 0.35, f, size=12.5, color=c, font=FM)
        tx(s, 3.8, y+0.32, 8.8, 0.55, d, size=13, color=TEXT, leading=1.2)
    rect(s, 0.55, 5.95, 12.3, 0.85, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 6.12, 11.8, 0.6,
       "연구 사례의 SLA 복구 지표(I-COA)도 보상의 (시간)적분으로 정의됐습니다 — 과정 전체가 이 언어를 공유합니다.",
       size=13, color=MUTED)
    note(s, "'보상=성능지표의 문법' 사례 3개. 처리율의 상수 c는 17장 Definition 규칙으로 연결.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "SRN의 R — 이름의 회수", "1회차에 심어둔 정의를 이제 씁니다")
    rows = [
        ["표기", "더해지는 질문", "오늘의 위치"],
        ["Petri net", "무엇이 가능한가 — 구조", "1–5회차에서 완성"],
        ["SPN", "언제, 어느 확률로 — 시간", "2·6회차 (CTMC)"],
        ["SRN", "그래서 품질 지표는 — 보상", "오늘 (π × r)"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[1.5,3.4,3.0], size=13, row_h=0.56, bold_col0=True)
    rect(s, 9.15, 1.95, 3.65, 3.5, fill=GTINT, round_=0.05)
    tx(s, 9.4, 2.2, 3.2, 0.4, "1회차 9장의 약속", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.4, 2.65, 3.25, 2.6,
       "“P{#Up=1}을 '작동 확률'로만\n읽지 말고 '지시 보상이 붙은\nmarking의 확률'로 보라”\n\n— 1회차 9장 강사 지침.\n오늘부터 그 관점이\n실행 가능한 계산이 됩니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.85, 8.3, 1.1,
       "1회차에 우리는 이미 보상을 쓰고 있었습니다 — P{#Up=1}은 r=1{#Up=1}의 기대값이었습니다.\n"
       "오늘은 그 자리에 필요한 보상을 직접 설계해 넣습니다. 이것이 SRN의 마지막 조각입니다.",
       size=13.5, bold=True, color=INK, leading=1.4)
    footer(s, "1회차 8장(계보 카드)·9장(보상)의 회수 — 세 단계가 오늘 처음으로 한 덱 안에 모두 작동합니다")
    note(s, "1회차 9장 원문 인용으로 과정 내러티브 완성. 학생에게 '이제 이름의 뜻을 안다'는 성취감을 줄 장.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 시스템 — 4회차 모델", "장비 2대·수리 인력 1명")
    chip(s, 0.55, 1.62, "모식도")
    _shared(s, 0.7, 2.15, 6.4, 3.5, place_d=0.66, size=12)
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["place", "Up / Down", "작동 / 고장·수리 대기", "토큰 2 / 0"],
        ["place", "Repairman", "수리 인력 (1명)", "토큰 1"],
        ["사건", "Fail", "장비 1대 고장", "평균 100h · InfiniteServer"],
        ["사건", "Repair", "수리 완료·인력 반환", "평균 10h · 인력 1명 필요"],
    ]
    tbl(s, 7.35, 1.95, 5.45, rows, col_w=[0.9,1.3,1.9,2.2], size=11, row_h=0.6, bold_col0=True)
    tx(s, 7.35, 5.15, 5.45, 1.0,
       "InfiniteServer — 장비 2대가 작동 중이면 총 고장율 2×0.01,\n수리는 인력 1명이라 한 번에 한 건(율 0.1).\n4회차에 만든 그대로입니다.",
       size=12, color=MUTED, leading=1.3)
    tx(s, 0.7, 5.9, 6.4, 0.5, "장비 토큰 합 2 · 인력 토큰 합 1 — 발화 어디서나 보존(4회차 검증)",
       size=12.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
    note(s, "4회차 모델 재점검 — 새로 그리지 않고 파일을 엽니다. InfiniteServer가 '대수 곱' rate를 만든다는 점 재확인.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "marking은 세 가지", "#Up = 2, 1, 0 — 보상표의 행")
    chip(s, 0.55, 1.62, "모식도")
    marks = [("#Up = 2", "(2,0,1)", "둘 다 작동 — 인력 대기", 2, 0, 1),
             ("#Up = 1", "(1,1,1)", "한 대 수리 중 — Repair 활성", 1, 1, 1),
             ("#Up = 0", "(0,2,1)", "모두 정지 — 1대는 수리 대기", 0, 2, 1)]
    for i, (cap, mk, sub, up, dn, rep) in enumerate(marks):
        x = 0.55 + i*4.2
        rect(s, x, 1.95, 3.9, 3.6, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
        pn_model(s, x+0.45, 2.2, 3.0, 2.5,
                 places=[("Up", 0.08, 0.22, up), ("Down", 0.9, 0.55, dn), ("Rep", 0.08, 0.85, rep)],
                 transitions=[("F", 0.45, 0.22, "timed", None), ("R", 0.5, 0.75, "timed", None)],
                 arcs=[("Up", "F", "io", None), ("F", "Down", "io", None),
                       ("Down", "R", "io", None), ("R", "Up", "io", None),
                       ("Rep", "R", "io", None), ("R", "Rep", "io", None)],
                 place_d=0.44, size=8.5)
        tx(s, x+0.2, 4.7, 3.5, 0.3, f"{cap}  M = {mk}", size=13, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
        tx(s, x+0.2, 5.02, 3.5, 0.45, sub, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.15)
    tx(s, 0.55, 5.85, 12.3, 0.7,
       "marking 순서 (#Up, #Down, #Repairman) — #Up=0에서는 Down에 2토큰이지만 수리는 인력 1명으로 한 건씩(4회차 관찰).\n"
       "세 marking이 곧 보상표의 세 행입니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "4회차 Token Game 관찰의 요약 그림. #Up=0의 '수리 대기 1대'가 π(#Up=0)를 키우는 병목 — 40장 해석과 연결.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "세 marking의 π 구하기", "7회차 방법 — 비율로 셉니다")
    chip(s, 0.55, 1.62, "기준값")
    ctmc_chain(s, 0.6, 2.2, 5.7, 2.9,
               states=[("#Up=2", 0.1, 0.5, False, True), ("#Up=1", 0.5, 0.5, False, False),
                       ("#Up=0", 0.9, 0.5, False, False)],
               arcs=[("#Up=2", "#Up=1", "0.02", 0.3), ("#Up=1", "#Up=2", "0.1", 0.3),
                     ("#Up=1", "#Up=0", "0.01", 0.3), ("#Up=0", "#Up=1", "0.1", 0.3)], d=0.64)
    rows = [
        ["항", "#Up=2", "#Up=1", "#Up=0"],
        ["고장율 (왼쪽으로)", "2×0.01 = 0.02", "1×0.01 = 0.01", "—"],
        ["수리율 (오른쪽으로)", "—", "0.1", "0.1"],
        ["π 비율 (π2 기준)", "1", "0.02/0.1 = 0.2", "0.2×0.01/0.1 = 0.02"],
    ]
    tbl(s, 6.6, 2.1, 6.2, rows, col_w=[1.7,1.5,1.5,1.5], size=11.5, row_h=0.6, bold_col0=True)
    rect(s, 6.6, 4.75, 6.2, 1.1, fill=GTINT, round_=0.05)
    tx(s, 6.85, 4.95, 5.7, 0.8,
       "정규화 — 1 : 0.2 : 0.02 = 50 : 10 : 1, 합 61.\nπ = (50/61, 10/61, 1/61) = (0.819672, 0.163934, 0.016393).",
       size=12.5, bold=True, color=RGBColor(0x14,0x6A,0x3A), leading=1.3)
    tx(s, 0.6, 5.4, 5.7, 1.0,
       "왼쪽 화살표 0.02 — 장비 2대가 모두 작동 중이므로\n고장율이 두 배(4회차 InfiniteServer).\n오른쪽 0.1 — 인력 1명, 항상 한 건만 수리.",
       size=12.5, color=MUTED, leading=1.3)
    footer(s, "기준값(손) — 실행값과의 대조는 38장. 7회차 '비율로 읽기'의 3상태 버전")
    note(s, "πQ=0를 비율로 푸는 방법의 확장. 50:10:1은 휘발성 메모리 대신 '합 61' 기억법. 검산: 50+10+1=61.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "보상표 2종", "같은 π, 다른 점수 — 지표가 달라집니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["marking", "π (기준값)", "π (실행값 6자리)", "r₁ = 1{#Up>0}", "r₂ = #Up"],
        ["#Up=2 (둘 다 작동)", "50/61 = 0.819672", f"{P2:.6f}", "1", "2"],
        ["#Up=1 (한 대 작동)", "10/61 = 0.163934", f"{P1:.6f}", "1", "1"],
        ["#Up=0 (모두 정지)", "1/61 = 0.016393", f"{P0:.6f}", "0", "0"],
    ]
    tbl(s, 0.55, 2.0, 8.9, rows, col_w=[2.3,1.9,2.0,1.3,1.0], size=12, row_h=0.56, bold_col0=True)
    rect(s, 9.7, 2.0, 3.1, 3.2, fill=ATINT, round_=0.05)
    tx(s, 9.95, 2.25, 2.6, 0.4, "두 표의 질문", size=13.5, bold=True, color=AMBER)
    tx(s, 9.95, 2.7, 2.65, 2.3,
       "r₁ — “한 대라도\n살아 있나?”\n→ P{#Up>0}\n\nr₂ — “평균 몇 대가\n작동하나?”\n→ E{#Up}\n\n곱셈은 다음 두 장.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.4, 8.9, 0.9,
       "검산(합) — 50/61 + 10/61 + 1/61 = 61/61 = 1 ✓. 실행값 6자리도 각 행 일치.\n"
       "이 표 하나가 오늘의 출발점입니다 — 지표는 이 표에 곱셈과 덧셈을 얹은 것뿐입니다.",
       size=13, bold=True, color=INK, leading=1.3)
    note(s, "π 열(기준·실행)을 나란히 두고 r 열 2개 — 4열짜리 이 표가 오늘 덱에서 가장 많이 재참조되는 표.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "손검산 ① — P{#Up>0}", "지시 보상: 점수 1인 행의 π 합")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("조건 만족 행 고르기", "r₁=1 → #Up=2, #Up=1\n두 행 (14장 표)"),
        ("π 더하기", "0.819672 + 0.163934\n(= 50/61 + 10/61)"),
        ("기준값", "60/61 = 0.983607\n(= 1 − π(#Up=0))"),
        ("실행값 대조", f"P{{#Up>0}} = {UP1:.9f}\n— 일치 (36장)"),
    ], gap=1.05)
    rows = [
        ["항목", "값"],
        ["π(#Up=2) × r₁", "0.819672 × 1"],
        ["π(#Up=1) × r₁", "0.163934 × 1"],
        ["π(#Up=0) × r₁", "0.016393 × 0"],
        ["합 = P{#Up>0}", "0.983607 ✓"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[2.6,2.6], size=13, row_h=0.52, bold_col0=True)
    tx(s, 6.9, 5.05, 5.95, 1.0,
       "보상이 0/1이면 곱셈이 '선택'이 됩니다 —\n조건에 맞는 marking의 π만 남기고 더합니다.\n지시 보상의 계산 구조 그 자체입니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "'확률 질문=π의 부분합' — 7장 공식의 숫자 버전. 1−π0와 같다는 관찰도 짚어주기(검산 이중화).")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "손검산 ② — E{#Up}", "기대 보상: 점수를 곱해 모두 더함")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("각 행 곱하기", "2 × 0.819672 = 1.639344\n1 × 0.163934 = 0.163934\n0 × 0.016393 = 0"),
        ("모두 더하기", "1.639344 + 0.163934 + 0\n= 1.803279"),
        ("기준값", "110/61 = 1.803279\n(= (2·50+1·10)/61)"),
        ("실행값 대조", f"E{{#Up}} = {EUP:.9f}\n— 일치 (37장)"),
    ], gap=1.1)
    rect(s, 6.9, 2.15, 5.95, 1.9, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "읽는 법", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.2, 2.85, 5.4, 1.05,
       "“장비 2대 중 평균 1.803대가 작동 중”.\n정지 대수는 2 − 1.803 = 0.197대 — 다음 질문(18장)입니다.",
       size=13, color=TEXT, leading=1.35)
    rect(s, 6.9, 4.3, 5.95, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.5, 5.4, 1.15,
       "왜 2가 아니냐 — 0.197대 중 0.182대는 인력이 넉넉해도 드는\n수리 시간(2×1/11), 0.015대는 인력 1명이라 기다리는 몫입니다(12장).",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "정지의 대부분은 수리 시간 자체이고 인력 대기는 0.015대뿐 — 9회차에서 인력을 늘려도 E{#Up}이 0.015대만 오르는 이유와 연결.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "Metric 식 문법", "P{·}·E{·}을 적는 네 가지 규칙")
    chip(s, 0.55, 1.62, "화면")
    rules = [
        ("① 기본 폼", "P{조건} · E{식} — 중괄호 안에 #place 비교식", "P{#Up>0}  o"),
        ("② 조건 결합", "AND·OR로 묶을 때는 각 조건에 괄호", "P{(#Up>0)AND(#Down=0)}  o"),
        ("③ 공백 금지", "식 안에 빈칸을 넣지 않습니다", "P{#Up > 0}  x"),
        ("④ 소수 리터럴 금지", "0.5 같은 상수를 식에 직접 쓰지 않음 — Definition으로", "E{0.5*#Up}  x → 정의 후 E{w*#Up}"),
    ]
    y = 1.95
    for t, d, ex in rules:
        rect(s, 0.55, y, 7.6, 0.98, fill=WHITE, line=LINE, lw=1.1, round_=0.05)
        tx(s, 0.8, y+0.12, 2.6, 0.35, t, size=13, bold=True, color=PRIMARY)
        tx(s, 0.8, y+0.5, 3.9, 0.4, d, size=11, color=MUTED, leading=1.15)
        tx(s, 4.8, y+0.3, 3.2, 0.4, ex, size=11.5, color=INK, font=FM)
        y += 1.1
    px, py, iw, ih = img_h(s, f"{FIG}/fig45_guard_float_error.png", 8.45, 2.1, 4.35, 2.2)
    tx(s, 8.45, 4.4, 4.35, 0.5, "가드에 소수를 직접 쓴 오류 사례 (매뉴얼 Figure 45)\n해결은 Definition 사용 — Figure 46, 27장에서",
       size=10, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    tx(s, 0.55, 6.4, 12.3, 0.4,
       "오늘 5개 지표는 규칙 ①만으로 충분합니다 — ②·④는 곱셈·가중 지표(9회차 과제)에 필요합니다.",
       size=13, bold=True, color=INK)
    note(s, "문법 규칙 4개 + 실제 오류 화면(Figure 45). Mercury가 식을 거부하는 대부분의 사례가 ③·④.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "예측 문제 — 평균 정지 대수", "같은 π, 보상만 바꿔서")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.0,
       "Q. 평균 정지 대수 E{#Down}은 얼마일까?\n힌트 — 장비 토큰 합은 항상 2입니다(4회차 보존).",
       size=20, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.85, 12.2, 1.45, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.08, 11.6, 1.0,
       "두 가지 경로가 있어야 합니다 —\n"
       "① 보상표 경로: r=#Down 열을 만들어 Σπ·r 계산   ② 보존식 경로: #Up + #Down = 2 이므로 E{#Down} = 2 − E{#Up}",
       size=14.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.75, 12.2, 0.8,
       "두 경로의 답이 같아야 합니다 — 확인은 42장. 오늘 실행 파일에는 이 지표가 없으므로 metric 한 줄 추가가 과제입니다(49장).",
       size=13.5, color=MUTED)
    note(s, "정답 0.196721 (=12/61). '보상 바꾸기'와 '보존식' 두 경로 일치가 오늘 검산 문화의 마지막 조각.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "Mercury를 켜기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "값", "비고"],
        ["π 비율", "50 : 10 : 1 (합 61)", "13장 유도"],
        ["π (2·1·0대)", "0.819672 · 0.163934 · 0.016393", "합 1 ✓"],
        ["P{#Up>0}", "60/61 = 0.983607", "15장"],
        ["E{#Up}", "110/61 = 1.803279", "16장"],
        ["E{#Down} (예측)", "12/61 = 0.196721", "18장 — 42장에서 회수"],
    ]
    tbl(s, 0.55, 2.0, 8.3, rows, col_w=[2.2,3.3,2.4], size=12, row_h=0.52, bold_col0=True)
    rect(s, 9.15, 2.0, 3.65, 3.55, fill=GTINT, round_=0.05)
    tx(s, 9.4, 2.25, 3.2, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.4, 2.7, 3.25, 2.65,
       "[v] marking 3개·π 비율 유도\n[v] 보상표 2종 작성\n[v] P{#Up>0} 부분합 검산\n[v] E{#Up} 곱셈 검산\n[v] 식 문법 4규칙 확인\n[v] E{#Down} 예측 적음",
       size=12.5, color=TEXT, font=F, leading=1.5)
    tx(s, 0.55, 5.5, 8.3, 0.9,
       "손계산 완료 — 이제 Mercury의 metric 5개가 같은 값을 주는지 봅니다(20장~).\n"
       "Metric Properties 창이 오늘의 주 무대입니다.",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "약 55분 지점. D섹션은 조작보다 '지표 설계' 중심 — 질문→보상→식 사이클 반복.")

# ---------- D. 설계 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "모델 재사용 + metric 5개가 오늘의 작업")
    steps = [("모델 열기", "4회차 shared2 구조\n(Up2·Down·Rep1)", 21),
             ("질문→보상", "설계표로 5개 지표 확정", 24),
             ("Metric 입력", "Metric Properties에\nName·Expression", 22),
             ("실행", "Stationary Analysis\n(method direct)", 28),
             ("값 읽기·검산", "π×r 대조 (36–38장)", 29)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*2.55
        rect(s, x, 2.3, 2.3, 1.85, fill=TINT, round_=0.08)
        badge(s, x+0.92, 2.5, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.08, 3.05, 2.14, 0.35, t, size=12.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.08, 3.4, 2.14, 0.7, d, size=9.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.15)
        if i < 4:
            arrow(s, x+2.32, 3.2, x+2.53, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.55, 12.2, 0.4,
       "모델 구조는 하나도 바꾸지 않습니다 — 보상만 추가하면 같은 π에서 새 지표가 나옵니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 0.9,
       "왼쪽 번호 = 이 덱의 해당 슬라이드. 5개 지표는 up1·eup·p2·p1·p0 — .mry에 이미 들어 있습니다(32장).\n"
       "GUI에서는 Metric 버튼(툴바 9번)으로 하나씩 만들거나 목록에서 관리합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "7회차 '모델 재사용'의 연장 — 오늘은 재료(metric)만 늘림. '질문→보상' 단계가 새로 생겼다는 점 강조.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "모델 상태 점검", "4회차 완성본을 그대로 엽니다")
    chip(s, 0.55, 1.62, "모식도")
    _shared(s, 0.7, 2.15, 6.4, 3.6, place_d=0.68, size=12)
    rows = [
        ["체크", "항목", "값"],
        ["[v]", "Up 초기 marking", "2 (장비 2대)"],
        ["[v]", "Repairman 초기 marking", "1 (인력 1명)"],
        ["[v]", "Fail", "Exponential 100h · InfiniteServer"],
        ["[v]", "Repair", "Exponential 10h · 인력 입력 arc"],
        ["[ ]", "metric 5개", "다음 장부터 추가"],
    ]
    tbl(s, 7.35, 2.0, 5.45, rows, col_w=[0.7,2.1,2.6], size=11.5, row_h=0.52, bold_col0=True)
    tx(s, 7.35, 5.15, 5.45, 1.0,
       "Token Game 한 바퀴(4회차 복습) — 두 번째 고장에서\n인력 반환을 기다리는 모습을 다시 확인하면\n#Up=0 marking의 의미가 눈에 보입니다.",
       size=12, color=MUTED, leading=1.3)
    note(s, "구조는 이미 검증된 모델 — 오늘 오류 가능성은 metric 식 오타뿐이라는 안내로 자신감 부여.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "Metric Properties — 핵심 화면", "Name · Expression · Value 세 필드")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig62_metric_props.png", 0.7, 2.0, 6.7, 4.35)
    tx(s, 0.7, 6.45, 6.7, 0.3, "Properties of Metrics (공식 매뉴얼 Figure 62)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "넣는 것", "오늘 값 예"],
        ["Name", "지표 이름 (식별자)", "up1"],
        ["Expression", "보상식 P{·} 또는 E{·}", "P{#Up>0}"],
        ["Value", "해석 결과 (실행 후 자동)", "0.983606… (29장)"],
    ]
    tbl(s, 7.75, 2.2, 5.05, rows, col_w=[1.2,2.0,1.8], size=11.5, row_h=0.66, bold_col0=True)
    tx(s, 7.75, 5.2, 5.05, 1.2,
       "여는 법 — 툴바 [Metric] 버튼(9번) 또는 좌측\n목록에서 metric 더블클릭(1회차 관례).\nValue는 실행 전 비어 있는 것이 정상입니다.",
       size=12, color=MUTED, leading=1.3)
    note(s, "오늘의 핵심 화면. Value가 차는 순간은 29장(fig90) — '실행 전 0' 당황 방복은 7회차 24장과 동일 포인트.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "metric 5개 정의표", "이름·식·뜻 — .mry와 1:1 대응")
    rows = [
        ["Name", "Expression", "뜻", "보상 r"],
        ["up1", "P{#Up>0}", "한 대 이상 작동 확률", "1{#Up>0}"],
        ["eup", "E{#Up}", "평균 작동 대수", "#Up"],
        ["p2", "P{#Up=2}", "둘 다 작동 확률", "1{#Up=2}"],
        ["p1", "P{#Up=1}", "한 대만 작동 확률", "1{#Up=1}"],
        ["p0", "P{#Up=0}", "모두 정지 확률", "1{#Up=0}"],
    ]
    tbl(s, 0.55, 1.95, 8.9, rows, col_w=[0.9,2.0,3.2,2.0], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 9.7, 1.95, 3.1, 3.6, fill=TINT, round_=0.05)
    tx(s, 9.95, 2.2, 2.6, 0.4, "왜 5개나?", size=13.5, bold=True, color=PRIMARY)
    tx(s, 9.95, 2.65, 2.65, 2.7,
       "지표 2개(확률·대수) +\nπ 분포 3개.\n\n분포까지 실행해 두면\n① 합=1 검산\n② 부분합 검산\n③ 35장 막대그림\n까지 한 번의 실행으로.\n\n“필요한 지표를 미리 다\n정의해 두는 것”이 관례.",
       size=11.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.35, 8.9, 0.9,
       "식은 전부 17장 규칙① 범위 — 괄호 결합·상수 없이도 지표 5개를 만들 수 있습니다.\nE{#Down}(18장 예측)은 과제로 직접 추가해 봅니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "Name은 알파벳 시작 식별자(1회차 규칙). .mry의 metric 줄 5개와 정확히 대응 — 32장에서 확인.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "지표 설계 — 질문을 보상으로 번역", "이 표가 오늘의 '설계' 전부입니다")
    rows = [
        ["운영 질문", "보상 r(M)", "metric 식"],
        ["한 대라도 살아 있나?", "1{#Up>0}", "P{#Up>0}"],
        ["평균 몇 대가 돌아가나?", "#Up", "E{#Up}"],
        ["완전 정지는 얼마나 자주?", "1{#Up=0}", "P{#Up=0}"],
        ["평균 몇 대가 멈춰 있나?", "#Down", "E{#Down}"],
        ["풀가동이어야 의미가 있다면?", "1{#Up=2}", "P{#Up=2}"],
    ]
    tbl(s, 0.55, 2.0, 12.3, rows, col_w=[4.6,3.3,3.4], size=13, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.75, 12.3, 0.9,
       "번역 순서 — ① 질문을 marking 조건이나 개수로 쓴다 ② 0/1이면 P{·}, 개수·가중치면 E{·} ③ 이름을 붙인다.\n"
       "모델을 고치지 않고 질문만 바꿔 새 지표를 얻는 것 — 보상 설계가 SRN의 실무적 힘입니다.",
       size=13.5, bold=True, color=INK, leading=1.35)
    note(s, "학생에게 자기 시스템 질문 하나를 이 표 양식으로 번역해 오게 하는 것이 과제 ③의 씨앗.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "Expression 입력 ① — 창 열기", "어디서 식을 적나")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig54_expression_editor_access.png", 0.7, 2.05, 6.6, 4.3)
    tx(s, 0.7, 6.45, 6.6, 0.3, "Expression Editor 접근 (공식 매뉴얼 Figure 54)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.75, 2.15, 5.05, 3.6, [
        ("여는 법", "Metric Properties의 Expression 칸에서 편집기 열기"),
        ("무엇을 적나", "P{#Up>0} — 17장 규칙 그대로"),
        ("도움 기능", "place 이름·연산자를 목록에서 넣을 수 있어 오타 예방"),
        ("다음 장", "편집기 화면(Figure 55)에서 실제 입력 과정"),
    ], size=12.5, gap=11)
    note(s, "식 오타가 오늘 최대 실수 원인 — 편집기의 목록 입력을 쓰라고 안내. 규칙③(공백) 재언급.")
