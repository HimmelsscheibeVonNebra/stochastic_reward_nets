# -*- coding: utf-8 -*-
"""13회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 실측값 — results/stsim_w*_stdout.txt 원본(2026-11-08 실행 스냅샷)
# RESULT,w0,0,0.9090909140169128,0.9065749618849296
# RESULT,w50,0,0.9090909140169128,0.9047238887031998
# RESULT,w5000,0,0.9090909140169128,0.9081481914714574
# sim 값은 실행마다 달라진다(random seed) — 표마다 스냅샷임을 명시
WSIM = [(0, 0.9065749618849296), (50, 0.9047238887031998), (5000, 0.9081481914714574)]
EXACT = 0.9090909140169128
EXACT6 = 0.909091

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    GREY = RGBColor(0x9F, 0xB4, 0xC6)
    # 모티프: 시간축 — 워밍업 구간(버림)과 관측 구간(수집)
    x0, x1 = 7.5, 12.6
    rect(s, x0, 3.5, 1.9, 0.9, fill=RGBColor(0x1A, 0x2C, 0x40), line=GREY, lw=1.2, round_=0.12)
    tx(s, x0, 4.55, 1.9, 0.3, "워밍업 — 버림", size=11, bold=True, color=GREY, align=PP_ALIGN.CENTER)
    rect(s, x0+2.0, 3.5, 3.1, 0.9, fill=RGBColor(0x2E, 0x5E, 0x4A), line=LGREEN, lw=1.2, round_=0.12)
    tx(s, x0+2.0, 4.55, 3.1, 0.3, "관측 — 시간 비율 수집", size=11, bold=True, color=LGREEN, align=PP_ALIGN.CENTER)
    arrow(s, x0, 3.2, x1, 3.2, color=GREY, w=1.6)
    tx(s, x0, 2.75, 5.1, 0.3, "시뮬레이션 시간 t →", size=11.5, color=GREY, align=PP_ALIGN.CENTER)
    tx(s, x0, 5.35, 5.1, 0.3, "시작 상태의 흔적은 버리고, 장기 비율만 남깁니다",
       size=11.5, color=GREY, align=PP_ALIGN.CENTER)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 13회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "정상상태 시뮬레이션과\n워밍업", size=38, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.3, 6.3, 0.9,
       "긴 시간을 시뮬레이션해 상태별 체류 비율로 장기 평균을 잽니다.\n"
       "초반 과도는 워밍업으로 버리고 — 실행할 때마다 값이 달라지는 것도 관찰합니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": GREY}),
        (" 180분 · ", {"color": GREY}),
        ("실습 패키지 mercury-srn", {"color": GREY})], size=12.5)
    note(s, "표지 그림=오늘의 유일한 아이디어(버림/수집 구분). 12회차가 '시행 반복'이었다면 오늘은 '시간 흘려보내기'.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.5, 1.6,
       "“시뮬레이션으로 정상상태 가용도를 잴 수 있을까?\n장비가 고장난 상태에서 시작하면\n그 흔적은 결과에 얼마나 남을까?”",
       size=23, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 4.0, 7.0, 2.3, [
        ("오늘의 산출물 ①", "stationarySimulation .mry 문법 — warmup 0/50/5000 세 모델"),
        ("오늘의 산출물 ②", "정확해 0.909091과 시뮬레이션 추정값의 대조 표"),
        ("오늘의 산출물 ③", "'재실행하면 sim이 달라진다' 관찰 — random seed의 실체"),
    ], size=15, gap=12)
    rect(s, 8.0, 2.0, 4.9, 3.6, fill=TINT, round_=0.06)
    tx(s, 8.25, 2.25, 4.4, 0.4, "미리 보는 결말", size=14.5, bold=True, color=PRIMARY)
    tx(s, 8.25, 2.75, 4.4, 2.7,
       "정확해(수치해석) 0.909091\n시뮬레이션 0.906575 / 0.904724 / 0.908148\n"
       "(warmup 0 / 50 / 5000, 한 번 실행의 값)\n\n"
       "세 값 모두 0.909091 근처에서 흔들립니다 —\n이 '흔들림'이 오늘의 공부거리입니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "결말 먼저 보여주고 '왜 같지 않은가'를 파고드는 구조. 값은 results/ 스냅샷 — 재실행하면 달라짐을 36장에서 직접 확인.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("정상상태 시뮬레이션의 원리", "긴 시간의 체류 비율 = 장기 평균임을 설명한다"),
        ("워밍업의 역할", "초기 과도를 버려 시작 marking의 영향을 지운다"),
        ("stationarySimulation 문법", "parameters=(warmup=…) .mry 문법을 읽고 고친다"),
        ("결과의 변동성 관찰", "sim이 재실행마다 달라지는 이유와 기록 관례"),
        ("수치해석 vs 시뮬레이션", "상태폭발·비마르코프에서의 선택 기준을 안다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 '시작 상태·워밍업·관측 조건 명시 보고'는 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 4(변동성)가 12회차 CI 개념의 이어짐. '시뮬레이션 결과에는 실행 조건이 딸려온다'가 관통 주제.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "가져올 것, 새로 배울 것")
    cols = [
        ("가져올 것", PRIMARY, TINT, [
            ("7회차 정상상태", "π(Up)=10/11=0.909091 — 수치해석(direct)"),
            ("1회차 모델", "Up↔Down 순환, Fail 100h·Repair 10h"),
            ("12회차 시뮬레이션", "추정값의 흔들림, 통계적 해석, 기록 관례"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("시간비율 시뮬레이션", "시행 반복이 아니라 시간을 흘려보냄"),
            ("워밍업", "초반 과도 구간을 통계에서 버림"),
            ("stationarySimulation", "Mercury .mry 문법 — 22장 전문"),
            ("종료 조건", "신뢰수준·상대오차·최소 발화 수·시간제한"),
        ]),
        ("오늘 쓰지 않는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("transientSimulation", "12회차와 같은 이유로 사용 안 함"),
            ("배치 평균 이론", "Batches and Errors 창은 개념 소개만(10회)"),
        ]),
    ]
    xw = [(0.55, 4.0), (4.8, 4.5), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=12.5, gap=9, dot=c)
    note(s, "7회차 값 10/11이 오늘 내내 'exact'로 재등장 — 복습 5분이면 충분. 12회차 관례(시드·조건 기록)를 그대로 확장.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 실험 미리 보기", "같은 모델 세 벌, 다른 것은 warmup 한 줄")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.75, 2.2, 5.5, 3.3,
             places=[("Up", 0.12, 0.28, 0), ("Down", 0.12, 0.72, 1)],
             transitions=[("Fail", 0.85, 0.28, "timed", "Fail 100h"),
                          ("Repair", 0.85, 0.72, "timed", "Repair 10h")],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
                   ("Down", "Repair", "io", None), ("Repair", "Up", "io", None)],
             place_d=0.58, size=11)
    tx(s, 0.75, 5.6, 5.5, 0.6,
       "초기 marking (0, 1) — 고장 상태에서 시작합니다.\n(10회차 '고장 시작' 실험의 회수)",
       size=12.5, color=MUTED, leading=1.3)
    rows = [
        ["모델", "다른 점", "역할"],
        ["stsim_w0.mry", "warmup=0", "워밍업 없음 — 편향 관찰"],
        ["stsim_w50.mry", "warmup=50", "짧은 워밍업"],
        ["stsim_w5000.mry", "warmup=5000", "긴 워밍업 — 편향 소멸 기대"],
    ]
    tbl(s, 6.7, 1.95, 6.1, rows, col_w=[2.0,1.7,2.9], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 6.7, 4.4, 6.1, 1.0,
       "세 모델은 warmup 숫자 한 글자 빼고 완전히 같습니다(23장 diff).\n"
       "나머지 조건(신뢰수준 0.95, 상대오차 0.005 등)은 모두 고정 — 통제된 비교입니다.",
       size=13, color=MUTED, leading=1.35)
    tx(s, 6.7, 5.5, 6.1, 0.6, "출력 — exact(수치해석)와 sim(시뮬레이션)을 한 행에.",
       size=13, bold=True, color=INK)
    note(s, "'한 줄 diff 실험' 구조가 12회차(run_sample 변형)·14회차(모델 2개)와 같은 계보임을 짚기.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "시뮬레이션으로 정상상태 재기", "오래 돌린 시간의 비율이 장기 평균입니다")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "정상상태 시뮬레이션",
             "가상의 시간을 길게 흘려보내며, 관심 상태에 머문 시간의 비율로 장기 평균을 추정합니다.\n"
             "π(Up) ≈ (Up에 있던 시간) / (전체 시간) — 시행 반복(12회차)과 다른 시뮬레이션입니다.",
             formula="π(Up) ≈ T(Up) / T(전체),  T(전체) → ∞")
    bullets(s, 6.9, 1.95, 6.0, 3.5, [
        ("12회차와 다른 점", "시행 0/1 반복이 아니라 한 줄의 시간 궤적을 오래 관찰"),
        ("왜 되는가", "에르고딕 성질 — 한 궤적의 시간 평균 = 앙상블 평균(장기)"),
        ("재료", "모델(발화 시각 추척)만 있으면 됨 — CTMC 풀이 불필요"),
        ("대가", "값이 흔들림 — 오차 관리(워밍업·종료조건)가 절반의 공부"),
    ], size=13.5, gap=11)
    footer(s, "정상상태의 뜻은 7회차에서 정의했습니다 — 오늘은 그 값을 '시간 비율'로 다시 만드는 방법입니다")
    note(s, "에르고딕은 '길게 돌리면 평균이 수렴한다' 수준으로. 12회차 문법(질문→시행→비율)과 대비되는 (질문→시간→비율) 구조.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "워밍업", "초반 과도를 통계에서 버립니다")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "warm-up (워밍업)",
             "시뮬레이션 시작 후 일정 구간의 데이터를 통계에서 제외하는 것입니다.\n"
             "시작 marking에서 온 과도(편향)가 사라진 뒤부터 수집하겠다는 뜻입니다.",
             formula="π̂ = T(Up, warmup 이후) / T(전체 − warmup)")
    chip(s, 6.9, 1.9, "모식도")
    x0 = 7.3
    line(s, x0, 3.15, 12.6, 3.15, color=LINE, w=1.4)
    rect(s, x0, 3.0, 1.7, 0.3, fill=RGBColor(0xF1,0xF4,0xF6), line=MUTED, lw=1.0)
    rect(s, x0+1.8, 3.0, 3.5, 0.3, fill=GTINT, line=ACCENT, lw=1.0)
    tx(s, x0, 2.55, 1.7, 0.3, "0 → warmup", size=10.5, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, x0+1.8, 2.55, 3.5, 0.3, "수집 구간", size=10.5, bold=True,
       color=RGBColor(0x14,0x6A,0x3A), align=PP_ALIGN.CENTER)
    tx(s, x0, 3.5, 5.3, 1.6,
       "•  버린 시간도 시뮬레이션은 돌아갑니다(비용)\n"
       "•  warmup은 '얼마나 버릴지'의 숫자 — 오늘 0/50/5000\n"
       "•  너무 짧으면 시작 흔적이 남고(15장)\n"
       "    너무 길면 관측 낭비입니다(45장)",
       size=12.5, color=TEXT, leading=1.45)
    footer(s, "Mercury .mry에서는 parameters=(warmup=5000, …) 한 항목 — 22장 전문에서 확인")
    note(s, "'버린다'는 통계에서만 버리고 시뮬레이션 시계는 계속 간다는 점을 명확히 — 잦은 오해.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "시작 상태의 영향", "고장(D=1)에서 시작하면 초반은 고장 비중이 존니다")
    chip(s, 0.55, 1.62, "모식도")
    # 과도 곡선 개념도: 0.606에서 출발해 0.909로 상승하는 곡선(10회차 값) — shapes
    x0, y0 = 0.9, 2.2
    pw, ph = 5.6, 3.0
    # 워밍업 음영 — 축·곡선 아래에 깔아 y축과 곡선 초반을 덮지 않게 함
    rect(s, x0, y0, 0.18*pw, ph, fill=RGBColor(0xF1,0xF4,0xF6), line=None)
    line(s, x0, y0+ph, x0+pw, y0+ph, color=LINE, w=1.4)
    line(s, x0, y0, x0, y0+ph, color=LINE, w=1.4)
    # 0.909091 기준선
    ref_y = y0 + ph - 0.909091*ph
    line(s, x0, ref_y, x0+pw, ref_y, color=ACCENT, w=1.8)
    tx(s, x0+pw-1.6, ref_y-0.32, 1.6, 0.28, "0.909091", size=11, bold=True, color=ACCENT, align=PP_ALIGN.RIGHT)
    # 개념 곡선(부드러운 상승) — 작은 세그먼트들
    pts = [(0.0, 0.606481), (0.08, 0.70), (0.18, 0.78), (0.32, 0.85), (0.5, 0.888),
           (0.7, 0.903), (1.0, 0.909)]
    for (u1, v1), (u2, v2) in zip(pts, pts[1:]):
        line(s, x0+u1*pw, y0+ph-v1*ph, x0+u2*pw, y0+ph-v2*ph, color=PRIMARY, w=2.6)
    tx(s, x0+0.02, y0+0.1, 1.2, 0.3, "초반 과도", size=10.5, bold=True, color=MUTED)
    tx(s, x0, y0+ph+0.12, pw, 0.3, "시간 t (h) — 고장(D=1) 시작 시 P{#Up=1} 궤적(10회차 값 인용)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.0, 2.15, 5.9, 3.5, [
        ("10회차 회수", "고장 시작 시 t=10h 가용도 0.606481 → 시간이 지나 0.909091로 상승"),
        ("편향의 방향", "초반(낮은 가용도)이 비율에 섞이면 π̂은 0.909091보다 아래로"),
        ("워밍업의 쓸모", "그 초반을 버리면 편향이 사라짐 — 오늘 실험의 가설"),
        ("남는 것", "표본 잡음 — 시뮬레이션은 원래 흔들립니다(12회차)"),
    ], size=13.5, gap=11)
    footer(s, "곡선은 10회차 결과값(0.606481@10h 등)을 잇는 개념 도식 — 오늘 실행값은 아닙니다")
    note(s, "10회차 고장 시작 곡선의 재활용 — '왜 아래로 끌리는지'를 그림으로. 15장 논리·32장 실측 해석과 연결.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "종료 조건 — 언제 멈추나", "개념 수준으로만: 네 가지 숫자")
    rows = [
        ["파라미터", "오늘 값", "뜻(개념)"],
        ["confidenceLevel", "0.95", "신뢰수준 — 12회차 95%와 같은 개념"],
        ["maxRelativeError", "0.005", "상대오차 0.5% 목표 — 이만하면 멈춤"],
        ["minFiringTransitions", "100", "최소 발화 수 — 너무 짧은 실행 방지"],
        ["maxTimeMilliseconds", "60000", "시간제한 — 60초 넘으면 강제 종료"],
    ]
    tbl(s, 0.55, 2.0, 7.9, rows, col_w=[2.6,1.4,3.9], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.0, 7.9, 0.8,
       "시뮬레이션은 '무한히' 돌릴 수 없습니다 — 언제 멈출지 숫자로 정해 두고,\n"
       "그 조건이 결과의 품질(±0.5% 목표)과 비용(60초 상한)을 함께 결정합니다.",
       size=13, color=TEXT, leading=1.35)
    rect(s, 8.7, 2.0, 4.1, 3.9, fill=ATINT, round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "오늘의 읽을거리", size=13.5, bold=True, color=AMBER)
    tx(s, 8.95, 2.7, 3.65, 3.0,
       "세 실행 모두 같은 종료조건으로\n돌았습니다 — 그래서 결과 차이는\nwarmup(과 워밍업 뒤 표본)에서\n왔다고 볼 수 있습니다.\n\n"
       "0.005×0.909091 ≈ ±0.0045 —\n허용 오차의 숫자 표현(35장).",
       size=12.5, color=TEXT, leading=1.45)
    footer(s, "정확한 배치(batches) 이론은 다루지 않습니다 — '품질 목표+비용 상한'이라는 설계 감각이 오늘의 목표")
    note(s, "파라미터 값은 .mry 전문(22장) 그대로. '왜 60초인가' 질문엔 '보험' — 실험 설계의 상한선 관례.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "수치해석 vs 시뮬레이션 — 선택 기준", "오늘 모델은 둘 다 되니까 대조가 가능합니다")
    rows = [
        ["판단 항목", "수치해석 (stationaryAnalysis)", "시뮬레이션 (stationarySimulation)"],
        ["상태 수", "작을 때(오늘 2개) 완벽", "몇 만 개도 — 상태폭발에 강함"],
        ["분포 가정", "지수 또는 지수 단계의 조합", "일반분포도 그대로 가능"],
        ["결과", "결정론적 — 0.909091 딱 하나", "통계량 — 실행마다 흔들림"],
        ["비용", "즉시", "워밍업+관측 시간, 종료조건 관리"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[1.9,4.9,5.45], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.15, 12.25, 0.5,
       "전략 — 될 때는 수치해석, 안 될 때만 시뮬레이션. 둘 다 되면 대조(오늘)가 최고의 검증입니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.8, 12.25, 0.9,
       "상태폭발의 예 — 서로 다른 장비 20대를 구별하면 상태 2²⁰≈100만 개로 수치해석이 무거움(같은 장비면 대수만 세어 21개).\n"
       "비마르코프의 예 — 수리시간이 지수가 아니면 Up/Down 2상태 CTMC로는 못 씀. 지수 단계로 나누면 다시 CTMC가 됨(14회차).",
       size=13, color=MUTED, leading=1.35)
    note(s, "44장(확장)의 기초표. '둘 다 되면 대조'가 오늘 구조의 존재 이유 — 12회차와 동일한 철학.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실험 설계", "바꾸는 것은 warmup 하나뿐")
    rect(s, 0.55, 1.8, 4.3, 3.5, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "실험 설계", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 3.75, 2.6,
       "모델 — 1회차 순환 모델\n(Up 0, Down 1 로 시작)\n\n"
       "질문 — 시뮬레이션으로 π(Up)을\n잰다면 시작 상태 흔적은?\n\n"
       "변인 — warmup 0 / 50 / 5000\n고정 — 그 외 전부(종료조건 포함)",
       size=13, color=TEXT, leading=1.4)
    rows = [
        ["항목", "값", "비고"],
        ["Fail delay", "100 h (λ=0.01)", "고정"],
        ["Repair delay", "10 h (μ=0.1)", "고정"],
        ["초기 marking", "(0, 1) — Down 시작", "오늘의 포인트"],
        ["exact", "stationaryAnalysis direct", "0.909091 (13장 유도)"],
        ["sim", "stationarySimulation", "warmup만 3종"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[1.7,3.0,2.7], size=12.5, row_h=0.5, bold_col0=True)
    tx(s, 5.3, 5.05, 7.4, 0.8,
       "왜 고장 시작인가 — 워밍업의 효과를 가장 크게 보는 시작 상태이기 때문입니다.\n"
       "작동 시작이면 초반 편향 자체가 작아 실험 재미가 없습니다(10회차 대비의 연장).",
       size=13, color=MUTED, leading=1.3)
    note(s, "'편향을 드러내는 시작 상태'를 고른 것도 실험 설계 — 통제된 비교의 통제 항목 확인.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "모델 구조 확인", "순환 CTMC — 그리고 시작은 Down")
    chip(s, 0.55, 1.62, "모식도")
    ctmc_chain(s, 0.9, 2.5, 4.6, 2.6,
               states=[("Up", 0.14, 0.5, False, False), ("Down (시작)", 0.86, 0.5, False, True)],
               arcs=[("Up", "Down (시작)", "0.01", 0.34), ("Down (시작)", "Up", "0.1", 0.34)],
               d=0.62, size=12)
    tx(s, 0.7, 5.45, 5.6, 0.5, "Down에서 출발해 순환 — 이중 원(흡수)은 하나도 없습니다",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["marking", "#Up #Down", "의미"],
        ["(0, 1) 시작", "0 1", "고장 상태로 시뮬레이션 시작"],
        ["(1, 0)", "1 0", "Repair 발화 후 작동"],
        ["돌아옴", "—", "순환 — 11회차 흡수와 정반대"],
    ]
    tbl(s, 6.9, 2.2, 5.95, rows, col_w=[1.5,1.5,2.9], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 6.9, 4.6, 5.95, 1.2,
       "정상상태가 존재하는 이유 — 되돌아오는 전이(Repair)가 있어\n어느 상태에서 시작해도 오래 돌면 같은 비율에 도달합니다.\n"
       "(흡수 모델은 정상상태가 '전부 Down' — 11회차와 대비)",
       size=13, color=TEXT, leading=1.35)
    note(s, "11회차(흡수·생존)와 13회차(순환·정상상태)의 구조 대비 — 같은 그림 성분, 반대 성격.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "정확해 유도 — 10/11", "7회차 계산의 3줄 복습이 오늘의 기준값입니다")
    chip(s, 0.55, 1.7, "기준값")
    steps_calc(s, 0.55, 2.3, 6.1, [
        ("비율 방정식", "정상상태에서는 유입=유출\nπ(Up)·λ = π(Down)·μ"),
        ("대입", "π(Up)·0.01 = π(Down)·0.1\n→ π(Down) = π(Up)/10"),
        ("합 = 1", "π(Up) + π(Down) = 1\nπ(Up)(1 + 1/10) = 1"),
        ("풀기", "π(Up) = 10/11 = 0.909091"),
    ], gap=1.15)
    rect(s, 7.1, 2.15, 5.75, 1.8, fill=GTINT, round_=0.06)
    tx(s, 7.4, 2.38, 5.2, 0.4, "exact = 0.909091", size=16, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.4, 2.9, 5.2, 0.9,
       "오늘 모든 sim 값의 기준입니다. Mercury 수치해석(direct)도\n이 값을 그대로 돌려줍니다(30장 — 자릿수까지).",
       size=12.5, color=TEXT, leading=1.3)
    tx(s, 0.55, 6.5, 12.2, 0.9,
       "시뮬레이션이 이 값 '근처'에 도달해야 한다는 것이 오늘 예측입니다.\n"
       "근접의 기준도 미리 정해 둡니다 — 종료조건의 상대오차 0.5%면 ±0.0045 안(35장).",
       size=13, color=MUTED, leading=1.35)
    note(s, "유도가 처음인 학생에게는 유입=유출 직관(수평 유지) 위주로. μ/(λ+μ) 형태로 일반화는 구두로.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "과도는 얼마나 빨리 사라지나", "시정수 1/(λ+μ) = 9.09h가 척도입니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.2, 6.1, [
        ("과도의 속도", "순환 CTMC의 과도는\ne^(−(λ+μ)t) 꼴로 사라짐"),
        ("시정수", "1/(λ+μ) = 1/0.11"),
        ("값", "≈ 9.09 h"),
        ("워밍업 환산", "50h ≈ 5.5τ,  5000h ≈ 550τ"),
    ], gap=1.15)
    rows = [
        ["warmup", "시정수 배수", "기대"],
        ["0", "0τ", "과도가 통째로 섞임 — 편향 최대"],
        ["50", "5.5τ", "과도의 99.6% 소멸(e^(−5.5))"],
        ["5000", "550τ", "과도 사실상 0 — 편향 소멸"],
    ]
    tbl(s, 7.0, 2.2, 5.85, rows, col_w=[1.2,1.7,3.0], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 6.4, 12.2, 0.9,
       "예상 — w0은 아래로 끌린 값, w5000은 편향 없이 잡음만 남은 값.\n"
       "w50도 이론상 과도는 거의 사라지므로(99.6%) '거의 괜찮을' 것입니다 — 실측이 이 예상을 흔들면 그것도 관찰입니다.",
       size=13, color=MUTED, leading=1.35)
    footer(s, "e^(−5.5)=0.0041, e^(−550)≈0 — 지수 감쇠(11회차)의 재활용 계산")
    note(s, "τ 배수 계산이 34장 w50 해석(왜 예상보다 멀까)의 떡밥. '예측이 빗나갈 수 있다'는 시뮬레이션의 본성 예고.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "가설 — 워밍업이 없으면", "초반 고장 비중이 결과를 끌어내립니다")
    rect(s, 0.55, 1.9, 6.0, 2.4, fill=ATINT, round_=0.06)
    tx(s, 0.85, 2.12, 5.5, 0.4, "논리 전개 (w0)", size=14.5, bold=True, color=AMBER)
    tx(s, 0.85, 2.6, 5.5, 1.6,
       "①  Down=1로 시작 → 시뮬레이션 초반은 고장 체류 비중이 크다\n"
       "②  그 구간의 시간도 전체 비율에 그대로 섞인다(warmup=0)\n"
       "③  따라서 π̂(Up)은 0.909091보다 아래로 쏠릴 것",
       size=13, color=TEXT, leading=1.45)
    rect(s, 6.85, 1.9, 5.95, 2.4, fill=GTINT, round_=0.06)
    tx(s, 7.15, 2.12, 5.4, 0.4, "가설 (w5000)", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.15, 2.6, 5.4, 1.6,
       "①  5000h(≈550τ)면 시작 흔적은 완전히 사라진다\n"
       "②  편향 소멸 — 남는 차이는 표본 잡음뿐\n"
       "③  따라서 π̂은 0.909091의 ±잡음 범위(±0.0045) 안에 올 것",
       size=13, color=TEXT, leading=1.45)
    tx(s, 0.55, 4.65, 12.2, 0.5, "방향 예측을 먼저 적어 둡니다 — sim(w0) ≤ 0.909091 근처, sim(w5000) ≈ 0.909091.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.3, 12.2, 0.9,
       "단, 시뮬레이션은 한 번의 실행이 하나의 표본 — 가설이 '방향'만 맞고 크기는 흔들릴 수 있습니다.\n"
       "그래서 결과를 볼 때 '편향(체계)'과 '잡음(우연)'을 나눠 읽는 훈련이 필요합니다(34장).",
       size=13, color=MUTED, leading=1.35)
    note(s, "예측 문화의 계속 — 방향 예측 후 실측. w50의 결과(예상보다 멀어도 방향은 아래)가 34장의 재료.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "보고 형식 — 시작 상태·워밍업·관측 조건", "시뮬레이션 결과는 조건과 세트입니다")
    rows = [
        ["기재 항목", "오늘 값", "이유"],
        ["시작 marking", "(0,1) — Down", "결과 편향의 원인"],
        ["warmup", "0 / 50 / 5000 h", "무엇을 버렸는지"],
        ["종료조건", "CL 0.95, 오차 0.005 등", "언제 멈췄는지"],
        ["추정값", "sim 값(6자리)", "± 허용오차와 함께"],
        ["실행 시각/시드", "스냅샷 기록", "재실행하면 달라지므로"],
    ]
    tbl(s, 0.55, 2.0, 7.9, rows, col_w=[1.9,2.6,3.4], size=12.5, row_h=0.5, bold_col0=True)
    rect(s, 8.7, 2.0, 4.1, 3.6, fill=TINT, round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "12회차 관례와 비교", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.95, 2.7, 3.65, 2.7,
       "12회차: N·시드·신뢰수준\n13회차: 시작상태·warmup·종료조건\n\n"
       "공통점 — 숫자만 적으면 재현\n불가. 조건이 곧 숫자의 일부입니다.\n"
       "계획서의 '시작 상태, 워밍업,\n관측 길이를 같은 표에' 관행.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "보고 양식을 먼저 보여주면 결과 장(30장)의 열 구성이 자연스럽게 이해됨.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "예측 문제", "실행 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 1.1,
       "Q1. 세 실행(w0·w50·w5000) 중 exact 0.909091에 가장 가까울 것은?\n"
       "Q2. sim 값들은 재실행하면 어떻게 될까? (exact는?)",
       size=19, bold=True, color=INK, leading=1.35)
    rect(s, 0.55, 4.0, 12.2, 1.3, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.22, 11.6, 0.95,
       "힌트 — Q1: 15장 가설(편향의 크기)을 순서로 배열해 보세요.   Q2: 12회차에서 '시드를 바꾸면 무엇이 변했나'를 떠올리세요.\n"
       " Mercury의 시뮬레이션은 재실행마다 무작위 궤적을 새로 뽑습니다.",
       size=14, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.7, 12.2, 0.8,
       "정답은 30장(결과 표)·36장(재실행 관찰)에서 확인합니다. 지금 예측을 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답: Q1 이번 스냅샷에선 w5000(0.908148, 차이 0.0009)이 가장 가까움 — 단 '매번 그럴 것'은 아님을 34장에서. Q2 sim 변함/exact 불변.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "종이 연습 — 시간 예산 그리기", "버리는 시간과 모으는 시간")
    chip(s, 0.55, 1.62, "모식도")
    # 세 실험의 타임라인
    for i, (w, lab) in enumerate([(0, "w0"), (50, "w50"), (5000, "w5000")]):
        y = 2.4 + i*1.05
        total = 5200
        x0, tw = 2.3, 8.0
        wfrac = w/total
        rect(s, x0, y, max(tw*wfrac, 0.12), 0.55, fill=RGBColor(0xF1,0xF4,0xF6), line=MUTED, lw=1.0)
        rect(s, x0 + tw*wfrac, y, tw*(1-wfrac), 0.55, fill=GTINT, line=ACCENT, lw=1.0)
        tx(s, 0.9, y+0.12, 1.3, 0.3, lab, size=13, bold=True, color=INK, align=PP_ALIGN.RIGHT)
        tx(s, x0+tw+0.12, y+0.12, 1.4, 0.3, f"버림 {w:g}h", size=10.5, color=MUTED)
    line(s, 2.3, 5.75, 10.3, 5.75, color=LINE, w=1.2)
    tx(s, 2.3, 5.85, 8.0, 0.3, "시뮬레이션 시간(개념 — 실제 관측 길이는 종료조건이 정함)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 6.3, 12.2, 0.5,
       "관찰 — w0은 버림이 없고(전부 수집), w5000은 시작 흔적이 살아 있는 구간을 통째로 버립니다.",
       size=13.5, bold=True, color=INK)
    note(s, "막대는 개념 도식(실제 관측 길이 아님) — 종료조건이 관측을 늘리므로 수집 막대는 계속 자란다는 점 구두 추가.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "실행 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["재료", "값", "확인"],
        ["exact", "10/11 = 0.909091", "13장 유도 — 대조 기준"],
        ["시정수", "9.09 h", "14장 — warmup 환산"],
        ["허용 오차", "±0.0045", "0.005×0.909091"],
        ["편향 방향", "아래(−)", "15장 가설"],
        ["기대 순서", "w5000이 최근접?", "17장 예측 — 결과에서 확인"],
    ]
    tbl(s, 0.55, 2.0, 6.9, rows, col_w=[1.5,2.4,2.9], size=12, row_h=0.48, bold_col0=True)
    bullets(s, 0.62, 5.1, 6.8, 1.7, [
        ("세 모델 diff", "warmup 숫자 하나뿐인지 눈으로 확인(23장)"),
        ("기록 양식", "16장 표 채워 두기"),
        ("준비 완료", "실행으로 넘어갑니다(20장~)"),
    ], size=13, gap=9)
    rect(s, 7.8, 2.0, 5.0, 3.9, fill=GTINT, round_=0.05)
    tx(s, 8.05, 2.25, 4.5, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.05, 2.7, 4.55, 3.0,
       "[v] exact 10/11 유도\n"
       "[v] 시정수 9.09h·허용 ±0.0045\n"
       "[v] 편향 방향 예측(아래)\n"
       "[v] warmup 3종 diff 확인 예정\n"
       "[v] 보고 양식 확보\n\n"
       "→ 예측을 적었으면 실행은 빠릅니다.",
       size=12.5, color=TEXT, font=F, leading=1.5)
    note(s, "여기까지 약 55분. 이후 .mry 문법 20분 + 실행·관찰이 오늘의 몸무게.")

# ---------- D. 설계·Mercury 모델 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "한 모델을 만들고 warmup만 세 번 바꿉니다")
    steps = [("모델 구조", "Up↔Down, Down=1 시작", 21),
             ("metric 두 개", "exact + sim", 21),
             ("w0 작성·실행", "stationarySimulation 문법", 22),
             ("복제 두 벌", "warmup 50 / 5000", 23)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.75, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.1, 2.7, 0.35, t, size=13, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.6, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.15)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.55, 12.2, 0.4,
       "GUI에서는 같은 일이 Stationary Simulator 창의 설정으로 일어납니다 — 이 수업은 CLI(.mry)로 기록을 남깁니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.15, 12.2, 0.9,
       "12회차에서 Mercury 시뮬레이터(transient 쪽)를 쓰지 않은 것과 대조적으로, 정상상태 시뮬레이션은\n"
       ".mry 전문의 문법·파라미터가 명시적이고 exact와 한 파일에서 대조되므로 이 회차에서 다룹니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "'transient는 안 쓰고 stationary는 쓴다'의 기준 — 문법 명시성과 검증 가능성. 논리 일관성 질문 대비.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "모델 구조와 metric", "exact와 sim을 한 파일에")
    pn_model(s, 0.7, 2.2, 5.4, 3.2,
             places=[("Up", 0.12, 0.28, 0), ("Down", 0.12, 0.72, 1)],
             transitions=[("Fail", 0.85, 0.28, "timed", "100h"),
                          ("Repair", 0.85, 0.72, "timed", "10h")],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
                   ("Down", "Repair", "io", None), ("Repair", "Up", "io", None)],
             place_d=0.56, size=11)
    tx(s, 0.7, 5.4, 5.4, 0.5, "초기 (0,1) — 고장에서 시작", size=12.5, bold=True,
       color=PRIMARY, align=PP_ALIGN.CENTER)
    rows = [
        ["metric", "정의", "역할"],
        ["exact", "stationaryAnalysis(direct)", "정확해 — 7회차 문법"],
        ["sim", "stationarySimulation(warmup=…)", "시뮬레이션 추정"],
    ]
    tbl(s, 6.6, 2.2, 6.2, rows, col_w=[1.1,3.0,2.1], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 6.6, 4.15, 6.2, 1.4,
       "두 지표의 expression은 똑같이 P{#Up=1}입니다.\n계산 방법만 다릅니다 — direct는 방정식,\nsimulation은 시간 비율(6장).\n"
       "같은 파일에 둠으로써 대조가 '실행 한 번'으로 끝납니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "'같은 식, 다른 계산' — 11회차 8장(같은 식, 다른 의미)의 짝. 두 구분을 같이 정리해 주면 좋음.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "stsim_w0.mry — 전문", "오늘의 핵심 문법이 있는 장입니다")
    code_block(s, 0.55, 2.0, 7.5, 4.3, [
        [("SPN Single {", "E8EDF2")],
        [(" place Up(tokens=0);", "E8EDF2")],
        [(" place Down(tokens=1);", "7FD1A8")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);", "E8EDF2")],
        [(" timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);", "E8EDF2")],
        [(" metric exact = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#Up=1}\");", "E8EDF2")],
        [(" metric sim = stationarySimulation(parameters=(warmup=0,", "7FD1A8")],
        [("   confidenceLevel=0.95,maxRelativeError=0.005,", "7FD1A8")],
        [("   minFiringTransitions=100,maxTimeMilliseconds=60000),", "7FD1A8")],
        [("   expression=\"P{#Up=1}\");", "7FD1A8")],
        [("}", "E8EDF2")],
        [("main {", "8FA8BC")],
        [(" e = solve(Single,exact);  s = solve(Single,sim);", "E8EDF2")],
        [(" println(\"RESULT,w0,0,\"..e..\",\"..s);", "E8EDF2")],
        [("}", "8FA8BC")],
    ], size=10.5, title="stsim_w0.mry (실제 파일 전문)")
    tx(s, 8.35, 2.15, 4.5, 4.0,
       "읽는 법 —\n\n"
       "•  Down(tokens=1): 고장 시작\n"
       "•  exact: direct 수치해석\n"
       "•  sim: parameters=( … ) 안에\n"
       "    warmup·신뢰수준·상대오차·\n"
       "    최소발화수·시간제한이 전부\n"
       "•  출력: exact와 sim을 한 행\n\n"
       "초록 = 오늘 새 문법·오늘 바꿀 줄.",
       size=13, color=TEXT, leading=1.4)
    note(s, "이 전문이 오늘의 'Mercury 학습' 전부. parameters 튜플 문법을 천천히 읽어주기.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "세 모델 diff — 한 줄", "실험 설계가 그대로 드러납니다")
    code_block(s, 0.55, 2.1, 7.5, 2.5, [
        [("stsim_w0.mry    … warmup=0,    confidenceLevel=0.95, …", "E8EDF2")],
        [("stsim_w50.mry   … warmup=50,   confidenceLevel=0.95, …", "7FD1A8")],
        [("stsim_w5000.mry … warmup=5000, confidenceLevel=0.95, …", "7FD1A8")],
        [("", "E8EDF2")],
        [("# 나머지 줄(모델·exact·출력 태그)은 모두 동일", "8FA8BC")],
    ], size=11, title="세 파일의 유일한 차이")
    code_block(s, 0.55, 4.8, 7.5, 1.5, [
        [("EIC", "7FD1A8")],
        [("RESULT,w0,0,0.9090909140169128,0.9065749618849296", "E8EDF2")],
        [("RESULT,w50,0,0.9090909140169128,0.9047238887031998", "E8EDF2")],
        [("RESULT,w5000,0,0.9090909140169128,0.9081481914714574", "E8EDF2")],
    ], size=9.5, title="stdout 원본(전문) — results/ 스냅샷")
    tx(s, 8.35, 2.25, 4.5, 3.8,
       "diff 한 줄 = 실험 한 개 —\n\n"
       "•  모델·종료조건·식 전부 동일\n"
       "•  바꾼 것: 버리는 시간의 양\n\n"
       "출력 태그(w0/w50/w5000)만으로\n어느 실험인지 식별됩니다.\n"
       "이 관례가 14회차(모델 2개)·\n16회차에도 이어집니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "stdout 3행이 오늘 결과의 전부 — 다음 섹션에서 이 세 숫자를 해부. 스냅샷(2026-11-08)임을 다시 못박기.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "parameters 다시 읽기", "다섯 항목의 역할")
    rows = [
        ["항목", "값", "역할", "바꾸면 생기는 일"],
        ["warmup", "0/50/5000", "버리는 초기 시간(h)", "오늘의 실험 변인"],
        ["confidenceLevel", "0.95", "구간의 신뢰수준", "높이면 더 오래 돌아야"],
        ["maxRelativeError", "0.005", "상대오차 목표", "작게 하면 더 오래 돌아야"],
        ["minFiringTransitions", "100", "최소 발화 수", "짧은 실행의 요행 방지"],
        ["maxTimeMilliseconds", "60000", "시간 상한(ms)", "무한 실행의 보험"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[2.5,1.7,3.0,5.0], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.35, 12.25, 0.5,
       "정밀도를 올기면(오차 0.005→0.001) 실행 시간이 늘어납니다 — 품질은 비용으로 삽니다(12회차 √N과 같은 구조).",
       size=13.5, bold=True, color=INK)
    note(s, "'오차 0.001 실험'을 과제 후보로 언급 — 실행 시간이 체감으로 늘어나는 것이 좋은 관찰 과제.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "exact 계산 화면 — Stationary Analysis", "7회차 창의 재방문(참값 쪽)")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig88_stationary_window.png", 0.7, 2.05, 6.6, 4.5)
    tx(s, 0.7, 6.6, 6.6, 0.3, "Stationary Analysis 창 (매뉴얼 Figure 88) — direct 방법 선택",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.6, 2.15, 5.25, 3.4, [
        ("이 창이 내는 값", "exact = 0.909091 — 결정론적, 재실행해도 동일"),
        ("7회차 회수", "같은 창에서 delay 10h→20h 실험(5/6)을 했습니다"),
        ("오늘의 짝", "sim은 이 창이 아니라 Simulator 설정(warmup 등)의 몫"),
        ("대조의 의미", "exact가 있으니 sim의 오차를 숫자로 말할 수 있음"),
    ], size=13, gap=11)
    note(s, "GUI에선 창 두 개(direct/simulation)가 .mry에선 metric 두 줄 — 같은 것의 두 표기라는 대응 재확인.")
