# -*- coding: utf-8 -*-
"""6회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # lecture06 루트
L03 = os.path.join(os.path.dirname(RUN), "lecture03")                       # 3회차 (branch_equal)

def _res(path):
    rows = []
    for ln in open(path):
        if ln.startswith("RESULT,"):
            f = ln.strip().split(",")
            rows.append((float(f[2]), *[float(v) for v in f[3:]]))
    return rows

# 실측 (results/branch_vs_direct_stdout.txt 원본) — (t, Branch P{#A=1}, Direct P{#A=1})
BVD = _res(os.path.join(RUN, "results", "branch_vs_direct_stdout.txt"))
# 3회차 실측 (lecture03/results/branch_equal_stdout.txt) — (t, P{#A=1}, P{#B=1}) 가중치 1:1
BE = _res(os.path.join(L03, "results", "branch_equal_stdout.txt"))

# Branch / Direct 모델 공통 그림 헬퍼
def _branch(s, x, y, w, h, place_d=0.6, size=11, arm_note=False):
    return pn_model(s, x, y, w, h,
        places=[("Ready", 0.08, 0.5, 1), ("Choice", 0.56, 0.5, 0),
                ("A", 0.95, 0.14, 0), ("B", 0.95, 0.86, 0)],
        transitions=[("Arm", 0.31, 0.5, "timed", "Arm\n1h"),
                     ("GoA", 0.77, 0.14, "imm", "GoA\nw=1"),
                     ("GoB", 0.77, 0.86, "imm", "GoB\nw=3")],
        arcs=[("Ready", "Arm", "io", None), ("Arm", "Choice", "io", None),
              ("Choice", "GoA", "io", None), ("GoA", "A", "io", None),
              ("Choice", "GoB", "io", None), ("GoB", "B", "io", None)],
        place_d=place_d, size=size)

def _direct(s, x, y, w, h, place_d=0.6, size=11):
    return pn_model(s, x, y, w, h,
        places=[("Ready", 0.08, 0.5, 1), ("A", 0.94, 0.14, 0), ("B", 0.94, 0.86, 0)],
        transitions=[("ToA", 0.5, 0.14, "timed", "ToA\n4h"),
                     ("ToB", 0.5, 0.86, "timed", "ToB\n4/3h")],
        arcs=[("Ready", "ToA", "io", None), ("ToA", "A", "io", None),
              ("Ready", "ToB", "io", None), ("ToB", "B", "io", None)],
        place_d=place_d, size=size)

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    GREY = RGBColor(0x3E, 0x5A, 0x72)
    # 모티프: 즉시 분기 SPN 조각 → 3상태 CTMC (유효 전이율)
    circle(s, 8.35, 2.9, 0.78, fill=INK, line=LIGHT, lw=2.0)
    circle(s, 8.35, 2.9, 0.16, fill=LGREEN, line=None)
    tx(s, 7.65, 3.42, 1.4, 0.3, "Ready", size=12, bold=True, color=LIGHT, align=PP_ALIGN.CENTER)
    arrow(s, 8.78, 2.9, 9.9, 2.9, color=GREY, w=2.2)
    rect(s, 9.92, 2.78, 0.2, 0.26, fill=LIGHT)   # 즉시 전이 막대
    tx(s, 9.62, 2.28, 0.9, 0.3, "w 1:3", size=10.5, bold=True, color=LGREEN, align=PP_ALIGN.CENTER)
    arrow(s, 10.16, 2.86, 11.55, 1.9, color=GREY, w=2.0)
    arrow(s, 10.16, 3.0, 11.55, 4.0, color=GREY, w=2.0)
    for cy, lab in [(1.72, "A"), (4.14, "B")]:
        circle(s, 11.95, cy+0.14, 0.72, fill=INK, line=LIGHT, lw=2.0)
        circle(s, 11.95, cy+0.14, 0.84, fill=None, line=GREY, lw=1.3)
        tx(s, 11.55, cy+0.66, 0.8, 0.3, lab, size=12, bold=True, color=LIGHT, align=PP_ALIGN.CENTER)
    tx(s, 10.35, 2.02, 1.15, 0.28, "0.25", size=11, bold=True, color=LGREEN, font=FM)
    tx(s, 10.35, 3.72, 1.15, 0.28, "0.75", size=11, bold=True, color=LGREEN, font=FM)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 6회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "SPN에서\nCTMC로", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.8,
       "즉시 전이가 만드는 시간 0의 상태를 치우고, 분기 가중치를 전이율에\n합성하면 하나의 CTMC가 남습니다. 같은 CTMC는 같은 확률을 냅니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "지금까지 5회차는 구조. 오늘부터 4개 회차(6–9)가 확률 계산 파트. 표지 오른쪽 그림이 오늘의 결론(유효 전이율 0.25·0.75)의 미리보기.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“시간 0에 가중치 1:3으로 갈라지는 SPN과,\n평균 4h·4/3h 두 전이가 경쟁하는 SPN —\n이 둘은 같은 확률을 낼까?”",
       size=25, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.95, 6.9, 2.4, [
        ("오늘의 산출물 ①", "유효 전이율 유도 — 분기 확률 1/4·3/4 × rate"),
        ("오늘의 산출물 ②", "생성행렬 Q — 두 모델이 같은 Q로 합쳐지는 확인"),
        ("오늘의 산출물 ③", "실제 Mercury 실행 — 두 모델 P{#A=1}이 소수 17자리까지 동일"),
    ], size=15.5, gap=12)
    _branch(s, 7.9, 2.1, 5.1, 4.0, place_d=0.56, size=10)
    tx(s, 7.9, 6.0, 5.1, 0.3, "왼쪽 모델(Branch) — 오른쪽 모델(Direct)은 5장에서", size=12,
       color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "학생 직관 투표: 같다/다르다. '즉시 분기'와 '시간 경쟁'은 전혀 다른 메커니즘으로 보이지만 오늘 증명. 답 공개는 35장.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("vanishing marking 식별", "머무는 시간이 0인 상태를 marking 열거에서 골라냅니다"),
        ("유효 전이율 합성", "분기 확률(가중치) × timed rate로 두 상태 간 전이율을 만듭니다"),
        ("생성행렬 Q 작성", "q_ij와 대각 항을 쓰고 각 행의 합이 0임을 확인합니다"),
        ("Mercury CTMC 확인", "CTMC View에서 SPN 뒤의 상태 그래프를 읽습니다"),
        ("동등성 실측 검증", "같은 Q를 가진 두 모델의 실행값이 일치함을 확인합니다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 “Q 행렬·오차표”는 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "과정 학습목표 2번(즉시 전이를 제거한 CTMC 구성)이 오늘 처음 완성되는 회차. 3·4번(과도·보상)은 7·8회차로 연결.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "2·3회차의 재료를 하나로 합칩니다")
    cols = [
        ("앞회차에서 가져온 것", PRIMARY, TINT, [
            ("delay ↔ rate 환산", "2회차 — rate = 1/delay, 단위 h⁻¹"),
            ("경쟁과 첫 발화 확률", "2회차 — λᵢ/Σλ로 이긴 전이 결정"),
            ("즉시 전이 가중치", "3회차 — w 1:3 → 분기 1/4·3/4"),
            ("marking 열거", "5회차 — 도달 가능 marking 직접 나열"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("CTMC", "상태 그래프 + 지수 전이율 — 6장에서 바로 시작"),
            ("vanishing marking", "머무는 시간 0 상태 — 7장"),
            ("유효 전이율", "분기 확률 × rate — 8장"),
            ("생성행렬 Q", "모든 확률 계산의 출발점 — 9장"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("정상상태 π", "7회차 — 오늘은 transient만"),
            ("보상 E{·}", "8회차"),
            ("행렬 지수 계산", "Mercury가 대신 합니다"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=13, gap=10, dot=c)
    note(s, "오늘은 앞 회차 재료의 '합체' 회차 — 새 개념 4개는 모두 그 합체를 위한 언어. 행렬 지수를 손으로 하지 않는다는 점 안심시키기.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델 미리 보기", "오늘 만들 두 모델 — 모양은 다르고 뜻은 같습니다")
    chip(s, 0.55, 1.62, "모식도")
    tx(s, 0.55, 2.02, 6.0, 0.35, "모델 ① Branch — 시간 후 즉시 분기", size=14, bold=True, color=PRIMARY)
    _branch(s, 0.55, 2.45, 6.0, 2.9, place_d=0.58, size=10.5)
    tx(s, 0.55, 5.5, 6.0, 0.7,
       "Ready →(Arm, 평균 1h)→ Choice →(즉시, w 1:3)→ A 또는 B.\nChoice는 시간 0에 지나갑니다(vanishing, 7장).",
       size=12, color=MUTED, leading=1.3)
    tx(s, 6.9, 2.02, 5.9, 0.35, "모델 ② Direct — 두 timed 전이 경쟁", size=14, bold=True, color=PRIMARY)
    _direct(s, 6.9, 2.45, 5.9, 2.9, place_d=0.58, size=10.5)
    tx(s, 6.9, 5.5, 5.9, 0.7,
       "Ready에서 ToA(평균 4h)·ToB(평균 4/3h)가 경쟁.\n먼저 발화한 쪽으로 흡수됩니다(2회차 구조).",
       size=12, color=MUTED, leading=1.3)
    tx(s, 0.55, 6.35, 12.2, 0.5,
       "관찰 지표는 하나 — P{#A=1}(t): t시간에 A에 도착해 있을 확률. 두 모델의 답이 같은지가 오늘의 실험입니다.",
       size=13.5, bold=True, color=INK)
    note(s, "두 모델을 나란히 두고 '같은 확률이 나올 것 같은가' 투표부터. 15–16장에서 두 모델의 Q가 같아지는 것으로 예측 근거 마련.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "CTMC란", "우리가 몰래 쓰고 있던 계산 기계의 이름")
    def_card(s, 0.55, 1.75, 6.3, 2.15, "CTMC (연속시간 마르코프 연쇄)",
        "상태들과 상태 사이를 지수분포 시간으로 이동하는 확률 과정입니다.\n"
        "무기억성(2회차) 덕분에 '현재 상태'만으로 다음 이동이 결정됩니다.",
        formula="상태 + 지수 전이율 = CTMC")
    bullets(s, 6.9, 1.95, 6.0, 2.0, [
        ("이미 만난 적 있다", "1회차 P{#Up=1} 곡선, 2회차 흡수 확률 — 전부 CTMC 계산이었습니다"),
        ("SPN과의 관계", "Mercury는 SPN을 해석할 때 내부에서 CTMC를 만들어 계산합니다"),
        ("오늘 할 일", "그 내부 과정을 손으로 한 번 밟아봅니다"),
    ], size=13.5, gap=10)
    rect(s, 0.55, 4.2, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.4, 11.7, 0.35, "CTMC를 정의하는 재료는 두 가지뿐", size=14, bold=True, color=PRIMARY)
    tx(s, 0.85, 4.82, 11.7, 0.75,
       "① 상태(그래프의 점) — 오늘은 SPN의 marking이 상태가 됩니다.\n"
       "② 전이율 q_ij(화살표의 무게) — 오늘은 timed 전이의 rate와 분기 가중치가 만듭니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "3회차에서 배운 '경쟁·분기'가 전부 rate로 통일되는 자리 — 그 통일된 그림이 CTMC입니다")
    note(s, "'몰래 쓰고 있던'이 포인트 — 새 도구가 아니라 지금까지 결과를 낸 엔진의 정체 공개. 27장 CTMC View에서 눈으로 확인.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "vanishing marking", "머무는 시간이 0인 상태 — CTMC에서 사라집니다")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "vanishing marking (소멸 상태)",
        "활성화된 전이 가운데 즉시(immediate) 전이가 있는 marking.\n"
        "즉시 전이는 시간 0에 발화하므로 이 상태에 머무는 시간이 0입니다.\n"
        "→ CTMC의 상태에서 제거됩니다.",
        formula="머무는 시간 = 0 → 상태에서 제외")
    ctmc = [("Ready", 0.14, 0.5, False, True), ("Choice", 0.52, 0.5, False, False),
            ("A", 0.9, 0.16, True, False), ("B", 0.9, 0.84, True, False)]
    pos = {}
    for nm, rx, ry, ab, ini in ctmc:
        pos[nm] = (0.55+rx*6.1, 4.55+ry*1.9)
    arrow(s, 1.67, 5.5, 3.52, 5.5, color=PRIMARY, w=1.8)
    tx(s, 2.10, 5.14, 1.0, 0.26, "rate 1",
       size=10.5, color=AMBER, bold=True, font=FM, align=PP_ALIGN.CENTER)
    arrow(s, 3.91, 5.45, 5.68, 4.95, color=MUTED, w=1.6)
    arrow(s, 3.91, 5.55, 5.68, 6.05, color=MUTED, w=1.6)
    tx(s, 4.45, 4.80, 0.7, 0.26, "1/4", size=10.5, color=AMBER, bold=True, font=FM)
    tx(s, 4.45, 5.88, 0.7, 0.26, "3/4", size=10.5, color=AMBER, bold=True, font=FM)
    for nm, rx, ry, ab, ini in ctmc:
        cx, cy = pos[nm]
        van = (nm == "Choice")
        circle(s, cx, cy, 0.5 if not van else 0.36, fill=WHITE,
               line=MUTED if van else PRIMARY, lw=1.6 if van else 2.0)
        if ini: circle(s, cx, cy, 0.14, fill=PRIMARY, line=None)
        if ab: circle(s, cx, cy, 0.62, fill=None, line=PRIMARY, lw=1.3)
        tx(s, cx-0.7, cy+0.34, 1.4, 0.5, nm + ("\n(vanishing)" if van else ""),
           size=10.5 if not van else 9.5, bold=True, color=MUTED if van else INK,
           align=PP_ALIGN.CENTER, leading=1.1)
    tx(s, 6.9, 4.5, 5.9, 2.1,
       "Branch 모델의 상태 그래프 — Choice만 회색.\n\n"
       "•  Ready·A·B: 시간이 흐르는 상태(tangible)\n"
       "•  Choice: 시간 0 — 지나가는 길목일 뿐\n\n"
       "vanishing을 지우고 화살표를 이으면 3상태 CTMC가 됩니다(15장).",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "tangible marking = 시간이 흐르는 상태(vanishing의 반대말) — CTMC의 상태가 됩니다")
    note(s, "'길목' 비유: 갈림목에서 멈추지 않고 곧바로 갈라짐. 12장 marking 열거에서 표로 재확인.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "유효 전이율", "분기 확률을 rate에 곱해 한 번에 건너뜁니다")
    def_card(s, 0.55, 1.75, 6.3, 2.15, "유효 전이율 (effective rate)",
        "vanishing을 사이에 둔 두 tangible 상태 사이의 합성 전이율.\n"
        "vanishing까지 가는 rate λ와 그 뒤 분기 확률 wᵢ/Σw의 곱입니다.",
        formula="유효 전이율 = λ · wᵢ / Σw")
    rows = [
        ("Arm (timed)", "delay 1h", "λ = 1"),
        ("GoA 가중치 1", "분기 1/(1+3) = 1/4", "유효율 Ready→A = 1·1/4 = 0.25"),
        ("GoB 가중치 3", "분기 3/(1+3) = 3/4", "유효율 Ready→B = 1·3/4 = 0.75"),
    ]
    y = 1.95
    for t, d, v in rows:
        rect(s, 6.9, y, 5.95, 0.85, fill=WHITE, line=LINE, lw=1.1, round_=0.06)
        tx(s, 7.15, y+0.12, 2.3, 0.3, t, size=12.5, bold=True, color=INK)
        tx(s, 7.15, y+0.45, 2.6, 0.3, d, size=11.5, color=MUTED, font=FM)
        tx(s, 9.6, y+0.28, 3.15, 0.35, v, size=12.5, bold=True, color=ACCENT, font=FM)
        y += 0.98
    rect(s, 6.9, 4.9, 5.95, 1.0, fill=GTINT, round_=0.05)
    tx(s, 7.15, 5.08, 5.5, 0.65,
       "검산 — 유효율의 합 0.25 + 0.75 = 1 = 원래 rate λ.\n합성해도 확률이 새로 생기거나 없어지지 않습니다.",
       size=12.5, color=TEXT, leading=1.3)
    tx(s, 0.55, 4.15, 6.3, 1.0,
       "왜 곱인가 — Ready를 떠나는 사건(rate λ)이 일어난 뒤,\n그 사건의 1/4이 A행, 3/4이 B행입니다.\n'사건률 × 방향 비율' = 방향별 사건률.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "Direct 모델은 이 곱셈을 경쟁(rate 비)으로 똑같이 실현합니다 — 16장")
    note(s, "'사건률 × 방향 비율' 직관이 핵심. 3회차 가중치(분기 확률)와 2회차 rate가 여기서 처음 만남.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "생성행렬 Q", "CTMC의 전부를 담는 표 — 행합은 언제나 0")
    def_card(s, 0.55, 1.75, 6.3, 2.15, "생성행렬 Q (generator)",
        "CTMC의 상태 전이율을 행렬로 적은 것.\n"
        "q_ij(i≠j) = i→j 전이율, 대각 q_ii = −(i에서 나가는 율의 합).",
        formula="각 행의 합 = 0  (확률 보존)")
    qm(s, 6.9, 2.35, [["q₁₁", "q₁₂", "q₁₃"],
                      ["q₂₁", "q₂₂", "q₂₃"],
                      ["q₃₁", "q₃₂", "q₃₃"]],
       col_w=0.62, row_h=0.42, title="상태 3개짜리 Q의 생김새")
    bullets(s, 0.55, 4.15, 6.3, 1.9, [
        ("비대각 항", "화살표 하나당 하나 — 오늘 모델은 0.25과 0.75 두 개"),
        ("대각 항", "나가는 화살표들의 합에 마이너스 — 오늘은 −1"),
        ("흡수 상태", "나가는 화살표가 없으면 행이 전부 0"),
    ], size=13.5, gap=10)
    tx(s, 6.9, 4.35, 5.95, 1.6,
       "왜 행합이 0인가 — 상태 i에 '있을' 확률은 다른 데서 들어오거나(i가 아닌 행의 q_ji)\n나가거나(−q_ii) 뿐입니다. 전체를 더하면 나가는 만큼 들어와야 합니다.\n\nQ가 정해지면 transient(오늘)·정상상태(7회차)가 모두 Q에서 나옵니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "행합 0은 검산 도구로 반복 사용 — 학생이 Q를 만들 때마다 행합 확인 습관. 오늘 모델의 구체적 숫자는 15장.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "SPN과 CTMC의 대응", "“SPN은 CTMC를 그리는 표기법”")
    rows = [
        ["SPN의 재료", "CTMC의 재료", "오늘 모델에서"],
        ["tangible marking", "상태(점)", "Ready, A, B — 3개"],
        ["timed transition의 rate", "전이율(화살표 무게)", "Arm의 λ = 1"],
        ["즉시 전이 + 가중치", "분기 확률 (곱해짐)", "GoA·GoB 1:3 → 1/4·3/4"],
        ["vanishing marking", "(제거됨)", "Choice — 상태가 아님"],
        ["초기 marking", "초기 상태", "Ready에 토큰 1개"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[2.6,2.6,3.1], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 9.15, 1.95, 3.65, 4.3, fill=TINT, round_=0.05)
    tx(s, 9.4, 2.2, 3.2, 0.4, "Mercury에서는", size=13.5, bold=True, color=PRIMARY)
    tx(s, 9.4, 2.68, 3.2, 3.4,
       "SPN을 그리면 Mercury가\n이 대응을 자동으로 수행해\nCTMC를 만듭니다.\n\n그 결과를 CTMC View에서\n볼 수 있습니다(27장).\n\n오늘은 그 자동 과정을\n손으로 재현해 봅니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 6.3, 8.3, 0.5,
       "역방향도 참 — CTMC를 직접 그려 계산할 수도 있습니다(28장). SPN이 표현이 편하고, CTMC가 계산의 실체입니다.",
       size=13, bold=True, color=INK)
    note(s, "이 표가 오늘 덱의 지도. 'SPN=표기법, CTMC=계산 대상' 프레임을 여기서 고정하고 C섹션에서 숫자로 채움.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 시스템 정의", "같은 질문에 답하는 두 모델")
    tx(s, 0.55, 1.8, 12.2, 0.4,
       "장비(토큰) 1개가 Ready에서 출발해 A 또는 B에 영구 정지합니다. 질문 — P{#A=1}(t).",
       size=14, bold=True, color=INK)
    rows = [
        ["구분", "Branch", "Direct"],
        ["place", "Ready, Choice, A, B (4개)", "Ready, A, B (3개)"],
        ["timed 전이", "Arm — delay 1h", "ToA — delay 4h / ToB — delay 4/3h"],
        ["즉시 전이", "GoA(w=1), GoB(w=3)", "없음"],
        ["초기 marking", "(1, 0, 0, 0)", "(1, 0, 0)"],
        ["분기 구현", "시간 후 가중치 분기", "두 timed 전이의 경쟁"],
    ]
    tbl(s, 0.55, 2.4, 8.9, rows, col_w=[1.5,3.4,4.0], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 9.7, 2.4, 3.1, 3.55, fill=ATINT, round_=0.05)
    tx(s, 9.95, 2.62, 2.6, 0.4, "왜 이 둘인가", size=13.5, bold=True, color=AMBER)
    tx(s, 9.95, 3.08, 2.65, 2.7,
       "Branch: 3회차 방식\n(즉시 분기)\n\nDirect: 2회차 방식\n(timed 경쟁)\n\n같은 확률이 나온다면\n두 방식은 동등하고,\n어떤 쪽이든 모델링\n편한 대로 쓰면 됩니다.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.75, 8.9, 0.7,
       "delay 4/3의 뜻 — 평균 4/3시간(≈1.333h). rate로는 3/4 = 0.75 h⁻¹. 4h는 rate 0.25 h⁻¹.",
       size=13, color=MUTED)
    footer(s, "이 표가 곧 모델 명세입니다. 20–26장에서 Mercury 입력으로 옮깁니다.")
    note(s, "두 모델이 '같은 시스템의 두 표기'임을 강조. A/B는 흡수 — 수리 없음(2회차와 같은 실험 설계).")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "Branch의 marking 열거", "4개 중 1개가 vanishing입니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["marking (#R,#C,#A,#B)", "활성 전이", "머무는 시간", "분류"],
        ["M0 = (1, 0, 0, 0)", "Arm (timed)", "지수, 평균 1h", "tangible"],
        ["M1 = (0, 1, 0, 0)", "GoA·GoB (즉시)", "0", "vanishing"],
        ["M2 = (0, 0, 1, 0)", "없음", "—", "흡수"],
        ["M3 = (0, 0, 0, 1)", "없음", "—", "흡수"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[2.6,2.0,1.6,1.4], size=12.5, row_h=0.52, bold_col0=True)
    _branch(s, 8.4, 2.1, 4.4, 2.8, place_d=0.5, size=9.5)
    tx(s, 8.4, 4.95, 4.4, 0.5, "M1 = Choice에 토큰 — 다음 순간 이미 A나 B",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    tx(s, 0.55, 5.15, 7.6, 1.1,
       "판정 기준 — 활성 전이에 '즉시 전이가 하나라도' 있으면 vanishing, 없으면 tangible(흡수 상태 포함).\n"
       "M0은 Arm(timed)이 활성이므로 시간이 흐르고, M1은 GoA·GoB(즉시)가 활성이므로 시간 0에 통과합니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "CTMC의 상태는 tangible 3개(M0, M2, M3) — 13장 Direct와 상태 수가 같아집니다")
    note(s, "5회차 marking 열거 기술의 재사용 + 새 분류 기준(vanishing/tangible). M1을 표에서 지우면 다음 장.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "Direct의 marking 열거", "3개 모두 tangible — 경쟁만 있을 뿐")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["marking (#R,#A,#B)", "활성 전이", "머무는 시간", "분류"],
        ["M0 = (1, 0, 0)", "ToA·ToB (timed 경쟁)", "지수, 총율 1h⁻¹", "tangible"],
        ["MA = (0, 1, 0)", "없음", "—", "흡수"],
        ["MB = (0, 0, 1)", "없음", "—", "흡수"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[2.4,2.2,1.7,1.3], size=12.5, row_h=0.52, bold_col0=True)
    _direct(s, 8.4, 2.1, 4.4, 2.8, place_d=0.5, size=9.5)
    tx(s, 8.4, 4.95, 4.4, 0.5, "즉시 전이가 없어 vanishing도 없습니다",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    rect(s, 0.55, 4.35, 7.6, 1.0, fill=TINT, round_=0.05)
    tx(s, 0.8, 4.55, 7.1, 0.7,
       "상태 수 비교 — Branch 4개(vanishing 1 포함) → CTMC 3상태.\nDirect 3개 → CTMC 3상태. 상태 수부터 같아졌습니다.",
       size=13, bold=True, color=INK, leading=1.3)
    tx(s, 0.55, 5.6, 7.6, 0.8,
       "남은 질문 — 상태 사이의 전이율까지 같은가? Branch는 유효 전이율(8장)로,\nDirect는 그냥 rate로 화살표를 매겨 15·16장에서 비교합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "'상태 수가 같다'는 필요조건일 뿐 — 전이율 비교가 본론. 다음 두 장에서 Q를 각각 만들어 겹쳐 봄.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "손계산 ① — Branch의 유효 전이율", "rate × 분기 확률")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("rate 환산", "Arm delay 1h\n→ λ = 1/1 = 1 h⁻¹"),
        ("분기 확률 (3회차)", "가중치 합 1+3 = 4\nP(GoA) = 1/4, P(GoB) = 3/4"),
        ("유효 전이율 (8장)", "Ready→A: 1 × 1/4 = 0.25\nReady→B: 1 × 3/4 = 0.75"),
        ("검산", "0.25 + 0.75 = 1 = λ\n합성 전후 확률 보존"),
    ], gap=1.05)
    rect(s, 6.9, 2.15, 5.95, 1.9, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "한 줄 요약", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.2, 2.85, 5.4, 1.05,
       "“시간 담당(Arm)과 방향 담당(가중치)을 분리해 그렸지만,\n확률 계산에는 곱해서 한 줄로 합친다.”",
       size=13.5, color=TEXT, leading=1.35)
    rect(s, 6.9, 4.3, 5.95, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.5, 5.4, 1.15,
       "vanishing이 사라지는 자리 — Choice에서 갈라지던 1/4·3/4가\nReady에서 출발하는 화살표의 무게 0.25·0.75로 바뀌었습니다.\n상태 그래프에서 Choice를 지우면 끝.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "3회차 '가중치→분기 확률' + 2회차 'rate'의 곱. 학생에게 0.25+0.75=1 검산을 직접 시키기.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "손계산 ② — Branch의 Q", "상태 (Ready, A, B) 순서로 씁니다")
    chip(s, 0.55, 1.62, "기준값")
    qm(s, 0.85, 2.5, [["−1", "0.25", "0.75"],
                      ["0", "0", "0"],
                      ["0", "0", "0"]],
       col_w=0.7, row_h=0.48, size=14, title="Q (행·열 순서: Ready, A, B)")
    ctmc_chain(s, 5.2, 2.05, 3.2, 2.6,
               states=[("Ready", 0.14, 0.5, False, True),
                       ("A", 0.86, 0.15, True, False),
                       ("B", 0.86, 0.85, True, False)],
               arcs=[("Ready", "A", "0.25", 0.24), ("Ready", "B", "0.75", -0.24)], d=0.6)
    rows = [
        ["행(출발)", "항", "값", "근거"],
        ["Ready", "q(R,A)", "0.25", "유효 전이율 1×1/4"],
        ["Ready", "q(R,B)", "0.75", "유효 전이율 1×3/4"],
        ["Ready", "q(R,R)", "−1", "−(0.25+0.75) — 행합 0"],
        ["A", "행 전체", "0, 0, 0", "흡수 — 나가는 화살표 없음"],
        ["B", "행 전체", "0, 0, 0", "흡수 — 나가는 화살표 없음"],
    ]
    tbl(s, 8.95, 2.1, 3.9, rows, col_w=[1.0,0.9,0.9,1.35], size=10.5, row_h=0.5, bold_col0=True)
    rect(s, 0.55, 5.15, 7.9, 1.15, fill=GTINT, round_=0.05)
    tx(s, 0.8, 5.35, 7.4, 0.8,
       "검산 — 각 행의 합: (−1+0.25+0.75) = 0, 흡수 행 0+0+0 = 0. ✓\n9장 규칙(행합 0)이 그대로 성립합니다.",
       size=13, bold=True, color=INK, leading=1.3)
    note(s, "Q와 상태 그래프가 같은 정보 — 왼쪽 표, 가운데 그림. 학생에게 그림→행렬 순서로 만들어보게 함.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "손계산 ③ — Direct의 Q", "환산만 하면 똑같은 행렬이 나옵니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("rate 환산", "ToA delay 4h → 1/4 = 0.25\nToB delay 4/3h → 3/4 = 0.75"),
        ("경쟁 구조 (2회차)", "M0에서 ToA·ToB 동시 활성\n총율 0.25+0.75 = 1 h⁻¹"),
        ("Q 작성", "[[−1, 0.25, 0.75],\n [0, 0, 0], [0, 0, 0]]"),
        ("비교", "15장 Branch의 Q와\n항 하나하나까지 동일"),
    ], gap=1.05)
    qm(s, 6.9, 2.5, [["−1", "0.25", "0.75"],
                     ["0", "0", "0"],
                     ["0", "0", "0"]],
       col_w=0.7, row_h=0.48, size=14, title="Q (Ready, A, B)")
    rect(s, 6.9, 4.55, 5.95, 1.25, fill=ATINT, round_=0.05)
    tx(s, 7.2, 4.75, 5.4, 0.9,
       "예측의 근거 확보 — 두 모델의 Q가 같으므로\n같은 CTMC이고, 같은 CTMC는 같은 확률을 냅니다.\n(2회차 경쟁의 1/4:3/4 = 3회차 가중치 1:3)",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "Direct의 첫 발화 비 0.25:0.75 = 1:3 — 2회차 λ비 공식과 3회차 가중치가 같은 수를 주는 것을 눈여겨보게 함.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "손계산 ④ — P{#A=1}(t) 미리 계산", "탈출 확률 × 비율 (2회차와 같은 구조)")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("Ready 탈출", "총율 1 h⁻¹ →\nP(아직 Ready, t) = e^(−t)"),
        ("탈출한 가운데", "A행 1/4, B행 3/4\n(유효 전이율의 비)"),
        ("결과 식", "P(A, t) = (1/4)(1 − e^(−t))\nP(B, t) = (3/4)(1 − e^(−t))"),
        ("극한", "t→∞: 1/4, 3/4 —\n가중치 비가 그대로 흡수 확률"),
    ], gap=1.05)
    rows = [["t (h)", "e^(−t)", "P(A,t) 기준값", "P(B,t) 기준값"],
            ["1", "0.367879", "0.15803014", "0.47409042"],
            ["2", "0.135335", "0.21616618", "0.64849855"],
            ["5", "0.006738", "0.24831551", "0.74494654"],
            ["10", "0.000045", "0.24998865", "0.74996595"]]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[1.0,1.5,1.75,1.75], size=12.5, row_h=0.5, bold_col0=True)
    tx(s, 6.9, 4.9, 5.95, 1.0,
       "기준값(손계산)을 8–9자리로 적어 두었습니다.\n실행값과의 대조는 37장 — Mercury 정밀도(10⁻⁷)\n안에서 일치해야 합니다.",
       size=12.5, color=MUTED, leading=1.3)
    footer(s, "이 식은 두 모델에 공통 — Q가 같으므로 transient 해도 같습니다")
    note(s, "2회차 (k/3)(1−e^(−Λt)) 골격의 재등장(Λ=1). e^(−t) 값은 계산기·표 값 사용. 37장 대조 전 이 표가 '예약 답'.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "예측 문제 — 몇 자리까지 같을까", "실행해 보기 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. 두 모델을 각각 실행해 P{#A=1}(t=1,2,5,10)을 구하면\n두 열의 값은 어디까지 같을까? (소수 몇 자리?)",
       size=20, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.85, 12.2, 1.45, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.08, 11.6, 1.0,
       "힌트 — 두 모델의 Q는 15·16장에서 항까지 같았습니다. Mercury는 두 모델을 같은 CTMC로 바꿔 계산합니다.\n"
       "그렇다면 계산 결과는 몇 자리가 같아야 할까요?",
       size=14.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.7, 12.2, 0.8,
       "정답과 실제 실행값은 35–36장에서 확인합니다. 예측을 지금 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답: 전부(17자리) — 부동소수 double로 같은 연산을 하면 같은 비트가 나옴. '반올림 자리'가 아니라 '완전히 같음'이 포인트.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "Mercury로 만들기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "Branch", "Direct"],
        ["tangible 상태", "Ready, A, B (3)", "Ready, A, B (3) — 일치"],
        ["vanishing", "Choice 1개 (제거)", "없음"],
        ["유효 전이율", "0.25 / 0.75", "rate 0.25 / 0.75 — 일치"],
        ["Q", "[[−1,.25,.75],[0,0,0],[0,0,0]]", "동일 — 일치"],
        ["행합", "0 / 0 / 0 ✓", "0 / 0 / 0 ✓"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.8,3.0,2.8], size=12, row_h=0.52, bold_col0=True)
    rect(s, 8.5, 2.0, 4.3, 3.3, fill=GTINT, round_=0.05)
    tx(s, 8.75, 2.25, 3.8, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.75, 2.72, 3.85, 2.4,
       "[v] marking 열거·vanishing 식별\n[v] 분기 확률 1/4·3/4 유도\n[v] 유효 전이율 0.25·0.75\n[v] Q 작성 — 행합 0 확인\n[v] P(A,t) 식으로 기준값 예약\n[v] 동등성 예측 적음(18장)",
       size=12.5, color=TEXT, font=F, leading=1.5)
    tx(s, 0.55, 5.5, 7.6, 0.9,
       "여기까지 손계산 완료 — 종이만으로 “같은 CTMC” 결론에 도달했습니다.\n이제 Mercury에서 두 모델을 만들고 실행으로 확인합니다(20장~).",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "약 55분 지점. 이후 Mercury 조작·실행. 예측(18장) 회수는 35장.")

# ---------- D. 설계 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "모델 두 개를 나란히 만듭니다")
    steps = [("place 배치", "Branch 4개 / Direct 3개", 21),
             ("timed 전이", "Arm 1h / ToA 4h·ToB 4/3h", 22),
             ("즉시 전이+가중치", "GoA w=1, GoB w=3 (Branch만)", 23),
             ("속성 확인·저장", "파라미터 표 대조", 25)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.75, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.1, 2.7, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.55, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.1)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.55, 12.2, 0.4,
       "조작 자체는 1–3회차에서 전부 배웠습니다 — 새로운 것은 즉시 전이 배치(23장)뿐입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 0.9,
       "완성 뒤 확인 경로 — SPN View(26장) → CTMC View로 뒤의 상태 그래프 확인(27–28장) → 실행(30장~).\n"
       "같은 그림을 두 번 그리는 셈이지만, '같은 CTMC'가 눈으로 보이는 것이 오늘 실험의 핵심 관찰입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "왼쪽 번호 = 이 덱의 해당 슬라이드. 두 모델을 만들 때 학생 화면 배치를 통일하기 위해 좌표 안내.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "place 설계", "상태의 그릇 — 두 모델 공통 Ready·A·B")
    rows = [
        ["place", "Branch", "Direct", "초기값"],
        ["Ready", "O", "O", "1"],
        ["Choice", "O (vanishing 자리)", "— (만들지 않음)", "0"],
        ["A", "O", "O", "0"],
        ["B", "O", "O", "0"],
    ]
    tbl(s, 0.55, 1.95, 7.5, rows, col_w=[1.0,2.4,2.4,1.0], size=12.5, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 4.6, 7.4, 1.6, [
        ("marking 순서 고정", "Branch는 (Ready, Choice, A, B), Direct는 (Ready, A, B)로 덱 전체에서 통일"),
        ("Choice의 역할", "토큰이 '머무르지 않는' 길목 — 12장 표의 M1"),
        ("Direct가 Choice가 없는 이유", "경쟁하는 두 timed 전이가 방향을 정합니다"),
    ], size=13, gap=9)
    img_h(s, f"{FIG}/fig49_place_props.png", 8.4, 2.1, 4.3, 2.9)
    tx(s, 8.4, 5.15, 4.3, 0.5, "Place Properties — Ready의 Marking=1 입력 (매뉴얼 Figure 49)\n나머지 place는 0(기본값 그대로)",
       size=11, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    note(s, "두 모델의 place 배치를 같은 좌표에 두면 26장 병치 화면이 깔끔. Ready 왼쪽, A·B 오른쪽 위·아래.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "timed transition 설계", "delay가 다르면 rate가 다릅니다")
    rows = [
        ["전이", "모델", "입력 → 출력", "Delay", "rate"],
        ["Arm", "Branch", "Ready → Choice", "1 h", "1 h⁻¹"],
        ["ToA", "Direct", "Ready → A", "4 h", "0.25 h⁻¹"],
        ["ToB", "Direct", "Ready → B", "4/3 h", "0.75 h⁻¹"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.0,1.2,2.0,1.1,1.2], size=13, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.5, 7.9, 1.6, fill=ATINT, round_=0.05)
    tx(s, 0.8, 4.7, 7.4, 0.35, "delay 4/3 입력하기", size=13.5, bold=True, color=AMBER)
    tx(s, 0.8, 5.1, 7.4, 0.9,
       "GUI의 Delay 칸에는 소수를 적습니다 — 1.333333 (또는 Definition으로 4/3 정의, 8회차).\n"
       "CLI 파일에는 1.3333333333333333로 적혀 있습니다(32–33장). 셋 다 같은 뜻입니다.",
       size=12.5, color=TEXT, leading=1.3)
    img_h(s, f"{FIG}/fig44_timed_props.png", 8.75, 2.1, 4.0, 4.0)
    tx(s, 8.75, 6.2, 4.0, 0.3, "Timed Transition Properties (매뉴얼 Figure 44)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "delay→rate 환산은 14장 유도의 입력값. 'GUI는 소수, CLI는 전체 자릿수, 뜻은 4/3' 세 표기가 같음을 확인.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "immediate transition 설계", "Branch의 다른 재료 — 시간 0의 분기")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["전이", "종류", "입력 → 출력", "Weight", "Priority"],
        ["GoA", "immediate", "Choice → A", "1", "1 (기본)"],
        ["GoB", "immediate", "Choice → B", "3", "1 (기본)"],
    ]
    tbl(s, 0.55, 2.0, 7.4, rows, col_w=[1.0,1.4,1.8,1.0,1.2], size=13, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.25, 7.3, 1.9, [
        ("배치", "툴바 [Immediate Transition] 버튼(4번) — 검은(채워진) 막대로 그려짐"),
        ("Weight", "같은 우선순위에서 분기 확률의 비 — w 1:3 → 1/4·3/4 (3회차)"),
        ("Priority", "둘 다 1(기본) — 우선순위가 같으므로 가중치가 결정합니다"),
        ("Direct에는 없음", "즉시 전이가 없으므로 Weight 입력 자체가 없습니다"),
    ], size=13, gap=9)
    pn_model(s, 8.5, 2.15, 4.3, 2.6,
             places=[("Choice", 0.1, 0.5, 1), ("A", 0.92, 0.15, 0), ("B", 0.92, 0.85, 0)],
             transitions=[("GoA", 0.5, 0.15, "imm", "w=1"), ("GoB", 0.5, 0.85, "imm", "w=3")],
             arcs=[("Choice", "GoA", "io", None), ("GoA", "A", "io", None),
                   ("Choice", "GoB", "io", None), ("GoB", "B", "io", None)],
             place_d=0.5, size=10)
    tx(s, 8.5, 4.85, 4.3, 0.5, "검은 막대 = immediate — Choice 조각만 확대",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "3회차에서 배운 가중치의 재사용. 이 조각이 Ready 뒤에 붙으면 Branch 완성. Weight 입력 화면은 다음 장.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "Immediate Transition Properties", "무엇을 넣는가 — Name·Priority·Weight")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig48_immediate_props.png", 0.7, 2.0, 5.6, 3.6)
    tx(s, 0.7, 5.7, 5.6, 0.3, "Properties of Immediate Transitions (공식 매뉴얼 Figure 48)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "값", "의미"],
        ["Name", "GoA / GoB", "알파벳 시작·영숫자·밑줄"],
        ["Priority", "1 (기본)", "같아야 가중치 경쟁 — 하나라도 높으면 독식(3회차)"],
        ["Weight", "1 / 3", "분기 확률의 비 1:3 → 1/4·3/4"],
        ["Guard", "(비움)", "조건 분기 — 15·16회차"],
    ]
    tbl(s, 6.6, 2.1, 6.25, rows, col_w=[1.3,1.5,3.4], size=12, row_h=0.6, bold_col0=True)
    tx(s, 6.6, 5.35, 6.25, 0.85,
       "여는 법 — 막대 더블클릭 또는 우클릭 → Properties. 1회차 관례와 같습니다.\n"
       "timed 창(Figure 44)과의 차이 — Delay·Distribution이 없는 대신 Weight가 있습니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "timed와 immediate 속성 창의 차이를 나란히 기억시키기: timed=Delay, immediate=Weight. 우선순위는 둘 다.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "파라미터 확정", "이 표 하나가 두 모델 입력값의 전부입니다")
    rows = [
        ["항목", "값", "입력 위치", "비고"],
        ["Ready 초기 marking", "1", "Place Properties → Marking", "두 모델 공통"],
        ["Arm delay (Branch)", "1", "Timed Transition Properties", "rate 1"],
        ["GoA·GoB weight (Branch)", "1 / 3", "Immediate Transition Properties", "Priority 1 기본"],
        ["ToA·ToB delay (Direct)", "4 / 1.333333", "Timed Transition Properties", "rate 0.25 / 0.75"],
        ["지표", "P{#A=1}", "Metric Properties (식만)", "t = 1, 2, 5, 10"],
    ]
    tbl(s, 0.55, 1.95, 9.2, rows, col_w=[2.6,1.7,3.3,1.7], size=12, row_h=0.52, bold_col0=True)
    rect(s, 10.0, 1.95, 2.8, 3.6, fill=TINT, round_=0.05)
    tx(s, 10.25, 2.2, 2.35, 0.4, "관찰 계획", size=13.5, bold=True, color=PRIMARY)
    tx(s, 10.25, 2.65, 2.4, 2.7,
       "두 모델 모두\nP{#A=1}을\nt = 1, 2, 5, 10h에서.\n\n기준값은 17장 표,\nQ는 15·16장.",
       size=12, color=TEXT, leading=1.35)
    footer(s, "강사용 검산 기준(계획서): 유효 전이율 λ/4·3λ/4 — 오늘은 λ=1이므로 0.25·0.75, 각 행 합 0 확인")
    note(s, "검산 기준이 계획서 그대로임을 슬라이드에 명시. Direct의 1.333333은 4/3의 소수 표기(22장).")

# 아래 s26–s50은 slides_b.py
