# -*- coding: utf-8 -*-
"""7회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # lecture07 루트

def _res(path):
    rows = []
    for ln in open(path):
        if ln.startswith("RESULT,"):
            f = ln.strip().split(",")
            rows.append((float(f[2]), *[float(v) for v in f[3:]]))
    return rows

# 실측 원본: steady_delay10 → (0, direct, iterative), steady_delay20 동일, steady_curve → (t, d10, d20)
S10 = _res(os.path.join(RUN, "results", "steady_delay10_stdout.txt"))
S20 = _res(os.path.join(RUN, "results", "steady_delay20_stdout.txt"))
SC  = _res(os.path.join(RUN, "results", "steady_curve_stdout.txt"))

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    GREY = RGBColor(0x3E, 0x5A, 0x72)
    # 모티프: 두 곡선(작동 시작·고장 시작)이 한 평행선으로 수렴
    line(s, 7.5, 3.55, 12.6, 3.55, color=GREY, w=2.0)
    tx(s, 10.9, 3.16, 1.9, 0.3, "π(Up) = 10/11", size=11.5, bold=True, color=LGREEN, font=FM)
    up = [(7.5, 2.45), (8.4, 3.0), (9.3, 3.3), (10.2, 3.45), (11.4, 3.52), (12.6, 3.54)]
    dn = [(7.5, 4.75), (8.4, 4.0), (9.3, 3.78), (10.2, 3.66), (11.4, 3.6), (12.6, 3.57)]
    for pts, c in [(up, LIGHT), (dn, LGREEN)]:
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            line(s, x1, y1, x2, y2, color=c, w=2.2)
    tx(s, 7.5, 4.95, 5.1, 0.3, "1회차에 본 두 곡선 — 도착점을 오늘 계산합니다",
       size=11.5, color=GREY, align=PP_ALIGN.CENTER)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 7회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "정상상태 분포", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 3.6, 6.3, 1.0,
       "곡선이 도착하던 0.909091 — 이 값 자체를\nπQ = 0 을 풀어 계산합니다.\n시간을 무한히 흘려보지 않고 한 번에.",
       size=14.5, color=LIGHT, leading=1.3)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "6회차까지는 '시간을 크게 잡아 수렴을 관찰'. 오늘부터는 수렴값을 방정식으로 직접 구함. 표지 곡선=1회차 52장 그림의 축소판.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“아주 오래 두고 관찰하면,\n장비는 시간의 몇 %를 작동하며 보낼까?\n그 값을 실행 없이 계산할 수 있을까?”",
       size=25, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.95, 6.9, 2.4, [
        ("오늘의 산출물 ①", "π 유도 — πQ=0, Σπ=1 풀기 → 10/11, 5/6"),
        ("오늘의 산출물 ②", "Mercury stationaryAnalysis 실측 — direct·iterative 두 방법"),
        ("오늘의 산출물 ③", "수리 delay 10h↔20h 비교 — 가용도 해석"),
    ], size=15.5, gap=12)
    draw_pn(s, 7.9, 2.1, s=0.88, up=1, down=0, names=True)
    tx(s, 7.9, 5.55, 5.3, 0.6, "1회차 모델을 그대로 씁니다 —\nUp·Down, Fail 100h, Repair 10h",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
    note(s, "1회차 52장에서 '유도는 7회차'로 미뤄둔 약속의 회수 회차. 학생이 0.909091을 기억하는지 먼저 확인.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("정상상태의 의미", "장기 시간 비율로서의 π — 초기 marking 무관성 포함"),
        ("πQ=0 풀기", "2상태 평형 방정식을 손으로 풀어 10/11·5/6 유도"),
        ("direct·iterative 구분", "두 수치해석 방법의 차이와 오차 크기 읽기"),
        ("Mercury 실행", "Stationary Analysis 창에서 방법 선택·실행·결과 읽기"),
        ("파라미터 변경 실험", "Repair delay 10→20 변경으로 가용도 하락 해석"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 “π 계산 근거와 두 방법 오차 기록”은 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "과정 학습목표 4번(정상상태·과도 질문 구분)의 정상상태 절반. 보상 절반은 8회차.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "6회차의 Q가 오늘의 재료입니다")
    cols = [
        ("앞회차에서 가져온 것", PRIMARY, TINT, [
            ("1회차 모델", "Up·Down, Fail 100h, Repair 10h — 오늘도 이 모델"),
            ("수렴 관찰", "t=200h에서 0.909091 도달(1회차 50·52장)"),
            ("rate 환산", "2회차 — 0.01 h⁻¹, 0.1 h⁻¹"),
            ("생성행렬 Q", "6회차 — 행합 0, 상태·전이율 표"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("정상상태 분포 π", "장기 시간 비율 — 6장"),
            ("πQ=0", "평형 방정식 — 7장"),
            ("direct(GTH)", "소거 기반 직접법 — 8장"),
            ("iterative(Gauss-Seidel)", "반복법과 허용오차 — 8장"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("보상 E{·}", "8회차 — 오늘은 P{#Up=1}까지"),
            ("시뮬레이션", "12–13회차"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=13, gap=10, dot=c)
    note(s, "새 개념이 4개이지만 전부 'π를 구하는 방법'에 관한 것. 모델 자체는 단 하나(1회차) — 오늘은 계산 회차.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 결과 미리 보기", "오늘 얻을 숫자 세 개")
    chip(s, 0.55, 1.62, "모식도")
    draw_pn(s, 0.8, 2.2, s=0.95, up=1, down=0, names=True,
            note_up="수리 10h → π(Up)=10/11", note_down="delay를 20으로 바꾸면 5/6")
    rows = [
        ["실험", "π(Up) 기준값", "실행값(direct)", "오차"],
        ["Repair delay 10h", "10/11 = 0.909091", f"{S10[0][1]:.6f}", "0 (비트 일치)"],
        ["Repair delay 20h", "5/6 = 0.833333", f"{S20[0][1]:.6f}", "0 (비트 일치)"],
        ["direct vs iterative", "—", f"차 {abs(S10[0][1]-S10[0][2]):.1e}", "반복법 정밀도"],
    ]
    tbl(s, 7.05, 1.95, 5.8, rows, col_w=[2.1,1.9,1.6,1.3], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 7.05, 4.55, 5.8, 0.9,
       "손계산으로 구한 π와 Mercury 실행값이\n같은 자릿수에서 만납니다 — 오늘의 검증 목표.",
       size=13.5, bold=True, color=INK, leading=1.3)
    tx(s, 0.55, 6.1, 12.2, 0.5,
       "“가용도(availability)” — π(Up)는 장기 작동 비율이라는 이름을 갖습니다. 오늘의 0.909091이 그 값입니다.",
       size=13, color=MUTED)
    note(s, "결과 먼저 공개하는 스타일(1회차 24장 검산 기준처럼). '어떻게 이 숫자가 나오는가'가 C섹션.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "정상상태 분포 π란", "오래 관찰한 시간의 비율")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "정상상태 분포 π (stationary distribution)",
        "아주 오래 운영했을 때 각 상태에 머무는 시간의 비율.\n"
        "순환하는 CTMC(흡수 없음)에서 존재하며, 초기 상태와 무관합니다.",
        formula="π(Up) = 0.909091 → 시간의 90.9%를 작동하며 보냄")
    bullets(s, 6.9, 1.95, 6.0, 2.2, [
        ("1회차 예측의 회수", "“작동 시작과 고장 시작, 비율은 같아질까?”(1회차 25장) — 같아진다가 정답"),
        ("1회차 실측의 회수", "두 곡선이 같은 값 0.909091에 도달(1회차 52장) — 그 도착점이 π"),
        ("왜 무관한가", "오래 지나면 시작점의 영향이 지수적으로 사라짐(e^(−0.11t))"),
    ], size=13, gap=10)
    rect(s, 0.55, 4.35, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.55, 11.7, 1.1,
       "과도(transient)와의 차이 — 과도 확률 P(t)는 “t시간에 어디 있나”(시점마다 값이 변함).\n"
       "정상상태 π는 “길게 보면 어디에 얼마나 있나”(t→∞의 비율, 값 하나). 1회차 곡선이 평평해진 부분이 π입니다.",
       size=13.5, color=TEXT, leading=1.4)
    note(s, "'시간 비율' 해석이 실무 문장(가용도 90.9%)과 직결. 무관성은 26장에서 초기 marking을 바꿔 실습으로 확인.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "πQ = 0, Σπ = 1", "두 개의 방정식만 있으면 풀립니다")
    def_card(s, 0.55, 1.75, 6.3, 2.5, "평형 방정식",
        "장기적으로 상태별 유입과 유출이 같아야 합니다.\n"
        "π(벡터)·Q = 0 이 '모든 상태에서 유입=유출'을 한 번에 적은 것이고,\n확률의 합은 1입니다.",
        formula="πQ = 0  ·  Σπᵢ = 1")
    ctmc_chain(s, 6.9, 2.1, 5.7, 2.4,
               states=[("Up", 0.12, 0.5, False, True), ("Down", 0.88, 0.5, False, False)],
               arcs=[("Up", "Down", "0.01 (Fail)", 0.32), ("Down", "Up", "0.1 (Repair)", 0.32)], d=0.66)
    tx(s, 6.9, 4.6, 5.7, 0.4, "1회차 모델의 CTMC — 흡수 없는 순환", size=12.5,
       color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["식", "뜻", "오늘 모델에서"],
        ["π(Up)·0.01 = π(Down)·0.1", "Up 유출 = Down 유입", "Up에서 나가는 만큼 Down에서 들어옴"],
        ["π(Up) + π(Down) = 1", "확률 합", "두 상태뿐이므로"],
    ]
    tbl(s, 0.55, 4.55, 6.3, rows, col_w=[2.5,1.8,2.3], size=11.5, row_h=0.62, bold_col0=True)
    footer(s, "미지수 2개(π_Up, π_Down) · 식 2개 — 연립으로 풀립니다(14장)")
    note(s, "πQ=0의 행 하나가 평형식 하나. 일반적으로 n상태면 식 n개(독립 n−1개)+합 1개. 오늘은 2상태라 아주 짧음.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "두 가지 풀이 방법", "Mercury가 π를 구하는 두 경로")
    cards = [
        ("direct — GTH", "Grassmann–Taksar–Heyman 직접법",
         "소거(elimination)로 식을 정리해 한 번에 π를 계산.\n소규모 상태공간에 적합 — 정확도는\n기계 정밀도(부동소수) 수준.", TINT, PRIMARY),
        ("iterative — Gauss-Seidel", "반복법",
         "초기 추측에서 시작해 식을 반복 대입.\n큰 상태공간에 적합 — 허용오차에서\n멈추므로 오차가 10⁻¹⁴ 정도 남습니다.", GTINT, ACCENT),
    ]
    for i, (t, sub, d, tint, c) in enumerate(cards):
        x = 0.55 + i*6.35
        rect(s, x, 1.8, 5.9, 3.0, fill=tint, round_=0.06)
        tx(s, x+0.28, 2.02, 5.3, 0.4, t, size=17, bold=True, color=c)
        tx(s, x+0.28, 2.5, 5.3, 0.3, sub, size=11.5, color=MUTED, font=FM)
        tx(s, x+0.28, 2.95, 5.35, 1.7, d, size=13, color=TEXT, leading=1.4)
    rect(s, 0.55, 5.05, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.25, 11.7, 0.95,
       "오늘은 두 방법을 모두 실행해 같은 지표를 구하고 차이를 측정합니다(33–35장).\n"
       "2상태에서는 direct가 완전하지만, 상태가 수만 개인 실무 모델에서는 iterative가 현실적인 선택입니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "Mercury Stationary Analysis의 Solution Method 선택란 — 22–23장에서 화면으로")
    note(s, "GTH/Gauss-Seidel 이름은 '이런 이름이 있다' 수준으로. 핵심은 정확도-규모 트레이드오프 하나.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "정상상태 질문 vs 과도 질문", "어느 해석을 고를지도 모델링입니다")
    rows = [
        ["질문", "해석", "도구", "등장 회차"],
        ["“t시간에 작동하고 있을 확률?”", "과도(transient)", "transientAnalysis", "1·2·6회차"],
        ["“장기적으로 작동 비율은?”", "정상상태(stationary)", "stationaryAnalysis", "오늘"],
        ["“평균 작동 대수는?”", "정상상태 + 보상", "E{#Up}", "8회차"],
        ["“평균 가동시간(누적)?”", "과도 + 보상 적분", "적분 지표", "10회차"],
    ]
    tbl(s, 0.55, 1.95, 12.25, rows, col_w=[3.6,2.6,2.6,1.5], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.75, 12.2, 0.5,
       "구분 기준 — 시점을 물으면 과도, 비율·평균을 물으면 정상상태.",
       size=15, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 1.0,
       "실무에서 흔한 실수 — SLA가 “월 99% 가동”이면 정상상태 질문인데 transient 값으로 답하는 경우.\n"
       "질문을 해석 종류로 먼저 번역하는 습관이 이 표의 목적입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "과정 학습목표 4번의 핵심 표. 10회차(누적 보상)·8회차(보상)를 미리 질문 행으로 예고.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "π가 곧 가용도", "오늘의 지표에 이름을 붙입니다")
    def_card(s, 0.55, 1.75, 6.3, 2.35, "가용도 (availability)",
        "장기적으로 시스템이 작동해 있는 시간의 비율.\n"
        "1장비 모델에서는 π(Up)와 정확히 같은 수입니다.",
        formula="A = π(Up) = 0.909091 (수리 10h)")
    mets = [
        ("P{#Up=1}", "정상상태에서 Up에 있을 확률 = 가용도 — 오늘 metric 식", PRIMARY),
        ("MTBF / (MTBF+MTTR)", "평균 작동/(작동+수리) — 100/110 = 10/11과 같은 값", ACCENT),
        ("다운타임 비율", "1 − A = π(Down) = 1/11 ≈ 9.1% — 운영 관점의 같은 정보", AMBER),
    ]
    for i, (nm, d, c) in enumerate(mets):
        y = 1.95 + i*1.15
        rect(s, 6.9, y, 5.9, 1.0, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
        tx(s, 7.15, y+0.12, 3.4, 0.4, nm, size=14.5, bold=True, color=c, font=F)
        tx(s, 7.15, y+0.55, 5.4, 0.42, d, size=11.5, color=MUTED, leading=1.2)
    tx(s, 0.55, 4.05, 6.3, 1.1,
       "가용도는 신뢰성 공학의 대표 지표입니다.\n장비 2대·인력 1명 모델로 가면\n“한 대 이상 가동 확률” 같은 변형이 필요합니다\n— 그때 보상(8회차)이 쓰입니다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "MTBF=평균 고장 간격(100h), MTTR=평균 수리시간(10h) — 39장에서 공식 일반화")
    note(s, "MTBF/MTTR 공식은 39장에서 π 유도 결과와 일치함을 보여줌. '가용도'라는 이름이 8·9회차 설계 비교의 기준 언어.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 시스템 재정의", "1회차 모델 그대로 — 바꾸는 것은 수리 시간뿐")
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["상태", "Up", "작동 중", "—"],
        ["상태", "Down", "고장·수리 중", "—"],
        ["사건", "Fail", "작동 중 고장 발생", "평균 100h (고정)"],
        ["사건", "Repair", "수리 완료·복귀", "평균 10h ↔ 20h (오늘의 실험 변수)"],
        ["초기 marking", "(1, 0)", "작동 시작 (26장에서 (0,1)도 시도)", "—"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[1.3,1.3,2.7,3.0], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 9.15, 1.95, 3.65, 3.6, fill=ATINT, round_=0.05)
    tx(s, 9.4, 2.2, 3.2, 0.4, "실험 설계", size=13.5, bold=True, color=AMBER)
    tx(s, 9.4, 2.65, 3.25, 2.7,
       "기준: Repair 10h\n비교: Repair 20h\n고정: Fail 100h, 구조, 지표\n\n바꾸는 것 하나 —\n통제된 비교 원칙(2회차) 그대로.\n답은 이미 예약: 10/11 vs 5/6.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.35, 8.3, 0.8,
       "모델 파일은 두 벌(delay 10·20)과 곡선용 한 벌 — 28–29장에서 .mry 전문을 봅니다.",
       size=13, color=MUTED)
    note(s, "1회차 13장 표의 재인용 + 실험 변수 표시. '모델은 낡지 않았다 — 질문이 바뀌었을 뿐' 포인트.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "2상태 CTMC와 Q", "6회차 방법으로 오늘 모델의 Q를 씁니다")
    chip(s, 0.55, 1.62, "모식도")
    ctmc_chain(s, 0.7, 2.3, 5.4, 2.8,
               states=[("Up", 0.5, 0.14, False, True), ("Down", 0.5, 0.86, False, False)],
               arcs=[("Up", "Down", "0.01", 0.62), ("Down", "Up", "0.1", 0.62)], d=0.6)
    tx(s, 0.7, 5.35, 5.4, 0.4, "초기 상태 Up — 순환(흡수 없음)", size=12.5,
       color=MUTED, align=PP_ALIGN.CENTER)
    qm(s, 6.6, 2.5, [["−0.01", "0.01"], ["0.1", "−0.1"]],
       col_w=0.85, row_h=0.48, size=15, title="Q (행·열: Up, Down)")
    rows = [
        ["항", "값", "근거"],
        ["q(Up,Down)", "0.01", "Fail rate = 1/100"],
        ["q(Down,Up)", "0.1", "Repair rate = 1/10"],
        ["q(Up,Up)", "−0.01", "행합 0"],
        ["q(Down,Down)", "−0.1", "행합 0"],
    ]
    tbl(s, 6.6, 3.95, 6.2, rows, col_w=[1.6,1.0,3.0], size=12, row_h=0.4, bold_col0=True)
    tx(s, 0.55, 6.55, 12.2, 0.45,
       "행합 확인 — (−0.01+0.01)=0, (0.1−0.1)=0. 6회차 검증 관례(45장) 그대로 통과합니다.",
       size=13, bold=True, color=INK)
    note(s, "6회차 Q 작성 절차의 재사용 — 이제 흡수행 없이 두 행 모두 채워짐. 이 Q가 πQ=0의 재료.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "파라미터 환산표", "delay 두 벌을 rate로 미리 바꿔 둡니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "delay (기준)", "delay (비교)", "rate (기준)", "rate (비교)"],
        ["Fail", "100 h", "100 h", "0.01 h⁻¹", "0.01 h⁻¹ (고정)"],
        ["Repair", "10 h", "20 h", "0.1 h⁻¹", "0.05 h⁻¹ (변경)"],
        ["총율 (Up 체류)", "—", "—", "0.01", "0.01"],
        ["총율 (Down 체류)", "—", "—", "0.1", "0.05"],
    ]
    tbl(s, 0.55, 2.0, 9.0, rows, col_w=[1.2,1.6,1.6,1.8,2.4], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 9.85, 2.0, 2.95, 3.4, fill=TINT, round_=0.05)
    tx(s, 10.1, 2.25, 2.5, 0.4, "단위 규칙", size=13.5, bold=True, color=PRIMARY)
    tx(s, 10.1, 2.7, 2.55, 2.5,
       "시간 단위 h.\n\nrate는 h⁻¹.\n\n0.05 h⁻¹ =\n평균 20h마다\n수리 완료.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.6, 9.0, 0.9,
       "체류 시간 관점 — Up에서의 체류는 평균 1/0.01=100h, Down은 기준 1/0.1=10h · 비교 1/0.05=20h.\n"
       "“수리가 느려진다”는 rate가 작아진다는 뜻입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "rate 비교 열이 14·16장 유도의 입력. delay→rate 환산 실수(2회차 6장) 재점검 자리.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "손계산 ① — π 유도 (수리 10h)", "연립 두 줄로 끝납니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("평형식 (7장)", "π(Up)·0.01 = π(Down)·0.1\n→ π(Down) = 0.1·π(Up)"),
        ("합 조건", "π(Up) + π(Down) = 1\nπ(Up)·(1 + 0.1) = 1"),
        ("풀기", "π(Up) = 1/1.1 = 10/11\n= 0.909090909…"),
        ("짝", "π(Down) = 1/11 = 0.090909…"),
    ], gap=1.05)
    rect(s, 6.9, 2.15, 5.95, 1.85, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "같은 식, 비율로 읽으면", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.2, 2.85, 5.4, 1.0,
       "π(Up) : π(Down) = 수리율 : 고장율 = 0.1 : 0.01 = 10 : 1.\n"
       "10 대 1로 나눠 합 1 → 10/11, 1/11. 수리가 고장보다 10배 빠른 시스템.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 6.9, 4.25, 5.95, 1.55, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.45, 5.4, 1.2,
       "검산 — π(Up)+π(Down) = 10/11+1/11 = 1 ✓\n"
       "πQ = 0 첫 성분: 0.909091·(−0.01) + 0.090909·0.1 = 0 ✓\n(다음 장에서 Q·π를 눈으로 확인)",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "두 줄 연립이 전부 — '정상상태 = 어려운 수학'이라는 선입견을 이 장으로 걷어내기. 10:1 비율 읽기가 암기 포인트.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "Q와 π를 나란히", "방금 구한 값으로 πQ=0을 확인합니다")
    chip(s, 0.55, 1.62, "기준값")
    qm(s, 0.85, 2.4, [["−0.01", "0.01"], ["0.1", "−0.1"]],
       col_w=0.85, row_h=0.48, size=15, title="Q (Up, Down)")
    qm(s, 0.85, 4.15, [["10/11"], ["1/11"]],
       col_w=1.3, row_h=0.48, size=15, title="π (벡터)")
    rows = [
        ["식", "대입", "결과"],
        ["π(Up)·q(Up,Up) + π(Down)·q(Down,Up)", "(10/11)(−0.01) + (1/11)(0.1)", "0  ✓"],
        ["π(Up)·q(Up,Down) + π(Down)·q(Down,Down)", "(10/11)(0.01) + (1/11)(−0.1)", "0  ✓"],
        ["π(Up) + π(Down)", "10/11 + 1/11", "1  ✓"],
    ]
    tbl(s, 4.7, 2.3, 8.1, rows, col_w=[3.4,3.0,0.9], size=11.5, row_h=0.62, bold_col0=True)
    tx(s, 0.55, 5.55, 12.2, 0.8,
       "세 확인 전부 통과 — π=(10/11, 1/11)은 이 CTMC의 정상상태 분포가 맞습니다.\n"
       "실행값과의 대조는 33장, 이 표가 오늘의 '기준값 증명서'입니다.",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "πQ=0을 '식에 대입해 0 확인'으로 체험. 학생에게 두 번째 성분 계산을 시켜보면 10분 안에 끝.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "손계산 ② — 수리 20h이면", "같은 절차, rate 하나만 다릅니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("rate 변경", "Repair rate 0.1 → 0.05\n(= 1/20)"),
        ("평형식", "π(Up)·0.01 = π(Down)·0.05\n→ π(Down) = 0.2·π(Up)"),
        ("풀기", "π(Up)·(1+0.2) = 1\n→ π(Up) = 1/1.2 = 5/6"),
        ("짝", "π(Down) = 1/6 = 0.166667"),
    ], gap=1.05)
    qm(s, 6.9, 2.4, [["−0.01", "0.01"], ["0.05", "−0.05"]],
       col_w=0.9, row_h=0.48, size=14, title="Q′ (비교 모델)")
    qm(s, 6.9, 4.15, [["5/6"], ["1/6"]],
       col_w=1.2, row_h=0.48, size=14, title="π′ (벡터)")
    tx(s, 9.3, 2.5, 3.5, 2.6,
       "비율 읽기 —\n\nπ(Up) : π(Down)\n= 0.05 : 0.01 = 5 : 1\n\n수리율이 절반이니\n작동 비율도 내려가고\n(10/11→5/6)\n고장 비율은 오릅니다\n(1/11→1/6).",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 6.35, 12.2, 0.5,
       "검산 — 5/6 + 1/6 = 1 ✓, π′Q′ = 0 ✓ (14장과 같은 대입 확인).",
       size=13, bold=True, color=INK)
    note(s, "한 숫자(0.05)만 바뀌었는데 절차 전체가 재사용 — '공식이 아니라 절차를 익힌다' 포인트. 실측 대조는 34장.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "1회차 곡선과 잇기", "그때는 '수렴'만 봤습니다 — 이제 값 자체를 압니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["시점 t", "1회차 transient P{#Up=1}", "오늘의 π (10/11)", "차이"],
        ["50 h", "0.909462481", "0.909090909…", "+3.7×10⁻⁴ (아직 위)"],
        ["100 h", "0.909092477", "0.909090909…", "+1.6×10⁻⁶"],
        ["200 h", "0.909091003", "0.909090909…", "+9.4×10⁻⁸"],
    ]
    tbl(s, 0.55, 2.0, 8.3, rows, col_w=[1.2,3.0,2.2,2.2], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.7, 8.3, 1.0,
       "차이가 e^(−0.11t)꼴로 0에 접근 — 시정수 1/0.11 ≈ 9.1h이므로 200h이면 e^(−22) ≈ 2.8×10⁻¹⁰.\n"
       "실제 차이 9.4×10⁻⁸은 계산 정밀도(10⁻⁷)의 바닥에 닿은 값입니다.",
       size=13, color=TEXT, leading=1.35)
    rect(s, 9.15, 2.0, 3.65, 3.6, fill=TINT, round_=0.05)
    tx(s, 9.4, 2.25, 3.2, 0.4, "오늘의 반전", size=13.5, bold=True, color=PRIMARY)
    tx(s, 9.4, 2.7, 3.25, 2.7,
       "1회차(50·52장):\nt를 키워가며 수렴값\n추정 — 0.909091\n\n오늘: t 없이 πQ=0으로\n그 값을 바로 계산\n— 10/11 = 0.909090909…\n\n같은 수, 다른 경로.",
       size=12, color=TEXT, leading=1.4)
    footer(s, "1회차 transient 값은 results/curve_up_stdout.txt · 오늘 π는 33장 실행값과 대조")
    note(s, "'관찰로 추정 → 계산으로 확정' 서사 완성 장. 38장 대조표에서 다시 한 번 정리.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "예측 문제 — 수리가 2배 느려지면", "직감에 기대기 전에 계산합니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.0,
       "Q. 수리 시간을 10h에서 20h로 늘리면 장기 작동 비율(가용도)은?\n① 절반쯤 될까  ② 조금 내려갈까  ③ 그대로일까 — 계산해 보세요.",
       size=19, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.85, 12.2, 1.4, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.08, 11.6, 0.95,
       "힌트 — 16장 절차: 평형식에 rate 0.05를 넣어 π(Up)를 구해 보세요.\n"
       "내려가는 '크기'도 같이 예측해 두면 다음 장 해석이 쉬워집니다(몇 %포인트?).",
       size=14.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.7, 12.2, 0.8,
       "정답과 실제 실행값은 34장에서 확인합니다. 예측을 지금 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답 5/6=0.833333 — 7.6pp 하락. '절반'을 고르는 학생이 꼭 있음 — 수리시간이 작동시간의 절반쯤이라 착각.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "Mercury를 켜기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "수리 10h (기준)", "수리 20h (비교)"],
        ["rate", "Fail 0.01 · Repair 0.1", "Fail 0.01 · Repair 0.05"],
        ["Q", "[[−0.01, 0.01], [0.1, −0.1]]", "[[−0.01, 0.01], [0.05, −0.05]]"],
        ["π", "(10/11, 1/11)", "(5/6, 1/6)"],
        ["π 합", "1 ✓", "1 ✓"],
        ["πQ", "0 ✓", "0 ✓"],
    ]
    tbl(s, 0.55, 2.0, 8.3, rows, col_w=[1.3,3.4,3.4], size=12, row_h=0.52, bold_col0=True)
    rect(s, 9.15, 2.0, 3.65, 3.55, fill=GTINT, round_=0.05)
    tx(s, 9.4, 2.25, 3.2, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.4, 2.7, 3.25, 2.65,
       "[v] rate 환산 두 벌\n[v] Q 두 개 작성·행합 0\n[v] πQ=0 대입 확인\n[v] π 예약 — 10/11·5/6\n[v] 예측 적음(18장)\n[v] 질문 구분 확정(9장)",
       size=12.5, color=TEXT, font=F, leading=1.5)
    tx(s, 0.55, 5.5, 8.3, 0.9,
       "손계산 완료 — 남은 일은 Mercury가 같은 값을 내는지 확인하는 것뿐입니다.\n실행은 두 방법(direct·iterative)으로 합니다(20장~).",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "약 55분 지점. 여기서부터 Stationary Analysis 화면·실행. 9장 표가 질문 번역 습관의 점검 항목.")

# ---------- D. 설계 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "모델은 완성본 재사용 — 새 작업은 실행뿐")
    steps = [("모델 열기", "1회차 single_machine 구조\n(Up·Down, 100/10)", 21),
             ("metric 정의", "stationaryAnalysis\ndirect·iterative 2개", 21),
             ("Stationary 실행", "창에서 방법 선택·Run", 22),
             ("delay 변경", "Repair 10 → 20 (한 줄)", 25),
             ("재실행·비교", "같은 metric으로", 26)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*2.55
        rect(s, x, 2.3, 2.3, 1.85, fill=TINT, round_=0.08)
        badge(s, x+0.92, 2.5, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.08, 3.05, 2.14, 0.35, t, size=12.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.08, 3.4, 2.14, 0.7, d, size=9.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.15)
        if i < 4:
            arrow(s, x+2.32, 3.2, x+2.53, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.55, 12.2, 0.4,
       "새로 그리는 요소는 없습니다 — 오늘의 '만들기'는 metric 정의와 속성 한 줄 변경입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 0.9,
       "왼쪽 번호 = 이 덱의 해당 슬라이드. CLI에서는 같은 내용이 .mry 세 파일(28–29장)로 준비돼 있습니다.\n"
       "GUI로 30초 실험, CLI로 기록 남기기 — 두 경로 모두 오늘 사용합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "6회차까지 만든 모델을 재사용하는 첫 회차 — '설계'의 무게가 '해석 설계'로 옮겨감을 언급.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "metric 정의 — stationaryAnalysis", "transient와 다른 점은 time이 없다는 것")
    rows = [
        ["항목", "transient (6회차)", "stationary (오늘)"],
        ["함수", "transientAnalysis(time=…)", "stationaryAnalysis(method=…)"],
        ["시간", "관찰 시점 t 필요", "t 불필요 — 무한을 한 번에"],
        ["식", "P{#Up=1} (같음)", "P{#Up=1} (같음)"],
        ["추가 인자", "—", "method=\"direct\" / \"iterative\""],
    ]
    tbl(s, 0.55, 1.95, 8.9, rows, col_w=[1.3,3.4,4.0], size=12.5, row_h=0.56, bold_col0=True)
    code_block(s, 0.55, 5.0, 8.9, 1.35, [
        [(" metric availD = stationaryAnalysis(method=\"direct\",   expression=\"P{#Up=1}\");", "E8EDF2")],
        [(" metric availI = stationaryAnalysis(method=\"iterative\", expression=\"P{#Up=1}\");", "7FD1A8")],
    ], size=9.5, title=".mry의 metric 두 줄 (28장 전문)")
    rect(s, 9.7, 1.95, 3.1, 4.35, fill=ATINT, round_=0.05)
    tx(s, 9.95, 2.2, 2.6, 0.4, "왜 metric 2개?", size=13.5, bold=True, color=AMBER)
    tx(s, 9.95, 2.65, 2.65, 3.4,
       "같은 식을 두 방법으로\n풀어 비교하기 위함.\n\n• direct — 정확 but\n  큰 모델에서 비쌈\n• iterative — 큰 모델\n  적합 but 허용오차\n\n두 값의 차이가 곧\n방법 오차의 실측(35장).",
       size=12, color=TEXT, leading=1.4)
    note(s, "method 인자만으로 방법 선택 — GUI의 Solution Method 드롭다운과 동일(다음 장).")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "Stationary Analysis 창", "오늘의 핵심 화면 — 어디서 무엇을 고르나")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig88_stationary_window.png", 0.7, 2.0, 6.7, 4.35)
    tx(s, 0.7, 6.45, 6.7, 0.3, "Stationary Analysis 창 (공식 매뉴얼 Figure 88)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    zones = [
        ("Solution Method", "direct / iterative 선택 — 오늘 둘 다 실행"),
        ("Metric", "해석할 지표 선택 — P{#Up=1}"),
        ("Run", "실행 버튼 — 상태공간 만들고 π 계산"),
        ("결과 영역", "π에서 지표값을 계산해 표시 (24장)"),
    ]
    y = 2.15
    for t, d in zones:
        tx(s, 7.75, y, 5.05, 0.35, t, size=14, bold=True, color=PRIMARY)
        tx(s, 7.75, y+0.36, 5.05, 0.7, d, size=12, color=MUTED, leading=1.2)
        y += 1.1
    footer(s, "여는 법 — 분석 메뉴의 Stationary Analysis (Transient Analysis 옆)")
    note(s, "transient 창(2회차)과 나란히 기억: Time 칸이 사라지고 Method 칸이 생긴 것이 차이.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "iterative 선택 — Gauss-Seidel", "같은 창에서 방법만 바꿉니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig89_stationary_gauss_seidel.png", 0.7, 2.0, 6.7, 4.35)
    tx(s, 0.7, 6.45, 6.7, 0.3, "Solution Method = iterative(Gauss-Seidel) (매뉴얼 Figure 89)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["방법", "언제", "오차 성격"],
        ["direct (GTH)", "소규모 — 오늘 2상태", "기계 정밀도(≈10⁻¹⁶)"],
        ["iterative (Gauss-Seidel)", "대규모 — 실무 모델", "허용오차 도달 시 stop(≈10⁻¹⁴ 잔여)"],
    ]
    tbl(s, 7.75, 2.2, 5.05, rows, col_w=[1.9,1.7,1.5], size=11, row_h=0.72, bold_col0=True)
    tx(s, 7.75, 5.0, 5.05, 1.5,
       "실습 — 같은 metric을 direct로 한 번,\niterative로 한 번 실행해 결과를 소수\n16자리까지 복사해 둡니다.\n두 값의 차이를 35장에서 측정합니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "GUI에서 방법 바꾸는 것도 30초. CLI에서는 method= 문자열 하나 — 28장 .mry에 이미 둘 다 정의됨.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "해석 후 — metric 값 갱신", "결과가 모델 안에 저장됩니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig90_stationary_metric_updated.png", 0.7, 2.0, 6.7, 4.35)
    tx(s, 0.7, 6.45, 6.7, 0.3, "해석 후 Metric Properties의 Value 갱신 (매뉴얼 Figure 90)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.75, 2.15, 5.05, 3.5, [
        ("Value 필드", "실행 뒤 metric의 Value에 결과가 채워집니다"),
        ("해석 전 0", "실행 전에는 값이 비어 있거나 0 — 당황하지 않기"),
        ("저장의 의미", "모델 파일에 마지막 해석 결과가 남아 재현 기록이 됩니다"),
        ("주의", "delay를 바꾸면 다시 실행해야 Value가 따라옵니다(25장)"),
    ], size=12.5, gap=10)
    note(s, "학생이 자주 묻는 'Value가 0인데요?'의 예방 장. 8회차 metric 5개에서도 동일 규칙.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "delay 변경 — 한 줄 실험", "Repair 10h → 20h, Timed Transition Properties에서")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig44_timed_props.png", 0.7, 2.0, 5.4, 4.2)
    tx(s, 0.7, 6.3, 5.4, 0.3, "Timed Transition Properties — Delay 필드만 수정 (매뉴얼 Figure 44)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "기준", "비교"],
        ["Name", "Repair", "Repair (그대로)"],
        ["Distribution", "Exponential", "Exponential"],
        ["Delay", "10", "20  ← 이것만"],
    ]
    tbl(s, 6.5, 2.1, 6.3, rows, col_w=[1.7,1.9,2.5], size=13, row_h=0.62, bold_col0=True)
    tx(s, 6.5, 5.1, 6.3, 1.3,
       "절차 — ① Repair 더블클릭 ② Delay 10 → 20 ③ 확인 ④ Stationary Analysis 재실행.\n"
       "구조·marking·metric은 전혀 손대지 않습니다. 변경 기록은 스크린샷 또는\n.mry diff 한 줄로 남깁니다(29장).",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "'수리가 느려지면 가용도 하락' — 방향은 예측(18장), 크기는 실행으로(34장)")
    note(s, "GUI 30초 실험의 하이라이트. delay 20 입력 후 Value가 갱신되기까지 재실행 잊지 않게(24장 주의).")
