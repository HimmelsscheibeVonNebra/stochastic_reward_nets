# -*- coding: utf-8 -*-
"""3회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GREEN_D = RGBColor(0x14, 0x6A, 0x3A)

def _branch_net(s, x, y, w, h, ready=1, choice=0, a=0, b=0, labels=True,
                place_d=0.62, size=11, c_txt=None, c_place=None, c_tok=None):
    """오늘의 분기 net 표준 배치(표지·미리보기·완성 확인 공용).
    전이 라벨은 수평 arc와 겹치지 않게 막대 위(Arm)·arc 상하(GoA·GoB)에 따로 그린다."""
    pos = pn_model(s, x, y, w, h,
        places=[("Ready", 0.06, 0.5, ready), ("Choice", 0.40, 0.5, choice),
                ("A", 0.93, 0.15, a), ("B", 0.93, 0.85, b)],
        transitions=[("Arm", 0.23, 0.5, "timed", None),
                     ("GoA", 0.66, 0.15, "imm", None),
                     ("GoB", 0.66, 0.85, "imm", None)],
        arcs=[("Ready", "Arm", "io", None), ("Arm", "Choice", "io", None),
              ("Choice", "GoA", "io", None), ("GoA", "A", "io", None),
              ("Choice", "GoB", "io", None), ("GoB", "B", "io", None)],
        place_d=place_d, size=size, c_txt=c_txt, c_place=c_place, c_tok=c_tok)
    if labels:
        lc = c_txt or INK
        ax, ay, _t, _r = pos["Arm"]
        tx(s, ax-0.65, ay-0.60, 1.3, 0.28, "Arm 1h", size=size, bold=True,
           color=lc, align=PP_ALIGN.CENTER)
        gx, gy, _t, _r = pos["GoA"]
        tx(s, gx+0.16, gy-0.34, 1.3, 0.26, "GoA w=1", size=size-0.5, bold=True, color=lc)
        bx, by, _t, _r = pos["GoB"]
        tx(s, bx+0.16, by+0.10, 1.3, 0.26, "GoB w=3", size=size-0.5, bold=True, color=lc)
    return pos

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    rect(s, 7.15, 1.55, 5.75, 4.75, fill=RGBColor(0x16, 0x28, 0x3C), round_=0.04)
    pos = _branch_net(s, 7.3, 1.7, 5.45, 4.45, labels=False, place_d=0.56, size=10,
                      c_txt=WHITE, c_place=LIGHT, c_tok=LGREEN)
    for nm in ("GoA", "GoB"):   # 검은 immediate 막대를 밝은 색으로 덧칠
        cx, cy, _k, _r = pos[nm]
        rect(s, cx-0.11, cy-0.31, 0.22, 0.62, fill=LGREEN)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 3회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "즉시 전이의\n가중치와 우선순위", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.85,
       "시간이 걸리지 않는 갈림길(즉시 전이)에서 어느 쪽으로 갈지를\n가중치와 우선순위로 정하고, 분기 확률을 실행으로 읽습니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "2회차가 '시간의 경쟁(timed vs timed)'이었다면 오늘은 '정책의 분기(immediate)'. "
            "표지 그림의 초록 막대 두 개(GoA·GoB)가 오늘의 새 재료.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“고장 뒤 복구를 기다리는 게 아니라, 정책에 따라\n두 갈래 중 하나로 즉시 보내야 한다면 —\n그 비율을 모델에 어떻게 넣을까?”",
       size=25, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.95, 6.9, 2.4, [
        ("오늘의 산출물 ①", "분기 모델 — timed 1개(Arm) + immediate 2개(GoA·GoB)"),
        ("오늘의 산출물 ②", "분기 확률 유도 — 1/4·3/4, 1/2·1/2, priority 독식"),
        ("오늘의 산출물 ③", "실제 Mercury 실행 — t=20에서 세 값 모두 기준값에 수렴"),
    ], size=15.5, gap=12)
    _branch_net(s, 7.9, 2.1, 5.1, 4.1)
    tx(s, 7.9, 6.05, 5.1, 0.3, "오늘 완성할 모델의 전부입니다", size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "'즉시' = 시간 0. 비율은 weight, 순서는 priority — 두 필드가 오늘의 주인공.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("immediate transition", "시간 0에 발화하는 전이의 정의와 검은 막대 표기를 말한다"),
        ("weight 분기 확률", "같은 우선순위에서 가중치 비율을 정규화해 확률을 계산한다"),
        ("priority 규칙", "높은 우선순위의 독식과 'immediate는 timed보다 항상 우선'을 적용한다"),
        ("tangible·vanishing", "즉시 전이가 있는 marking은 머무르지 않는다는 것을 구분한다"),
        ("Mercury 실행·대조", "transient 결과(t=20)에서 분기 확률을 읽고 손계산과 대조한다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 '분기 확률 예상표'는 오늘 손계산이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 2는 2회차 '비율→정규화' 골격의 재사용, 5는 검증 목표(기준값 대조) 연습.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "2회차에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("앞회차에서 가져온 것", PRIMARY, TINT, [
            ("rate = 1/delay", "평균을 전이율로 환산 — Arm의 1h → 1 h⁻¹"),
            ("비율→정규화", "λ₁/(λ₁+λ₂) 골격 — 오늘 weight가 같은 자리"),
            ("transient 값 읽기", "RESULT 행에서 시점별 확률을 읽은 경험"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("immediate transition", "시간 0에 발화 — 6장에서 바로 시작"),
            ("weight", "같은 우선순위끼리의 분기 비율"),
            ("priority", "높으면 독식 — 8장"),
            ("tangible·vanishing", "머무는 상태 vs 스쳐 가는 상태 — 9장"),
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
    note(s, "2회차 경쟁 모델이 '시간이 걸리는 선택'이었다면 오늘은 '즉시 선택'. 골격(비율 정규화)은 동일하다는 점을 16장에서 회수.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델 미리 보기", "오늘 만들 모델의 전체 모습")
    chip(s, 0.55, 1.62, "모식도")
    _branch_net(s, 0.7, 2.2, 6.1, 3.6, place_d=0.66, size=12)
    tx(s, 0.7, 5.6, 6.1, 0.6,
       "토큰은 Ready에서 출발해 Arm(평균 1h)으로 Choice에 도착하고,\n그 순간 GoA 또는 GoB가 즉시 발화해 A나 B로 갑니다.",
       size=13, color=MUTED, leading=1.25)
    rows = [
        ["구성요소", "이름", "값/의미", "개수"],
        ["place", "Ready / Choice / A / B", "대기 / 분기점(vanishing) / 흡수 / 흡수", "4"],
        ["timed transition", "Arm", "평균 지연 1h (지수분포)", "1"],
        ["immediate transition", "GoA / GoB", "weight 1 / 3, priority 1(기본)", "2"],
        ["arc", "Ready→Arm→Choice→Go→A·B", "화살표 6개, multiplicity 1", "6"],
        ["초기 marking", "(1, 0, 0, 0)", "Ready에서 시작", "토큰 1"],
    ]
    tbl(s, 7.0, 1.95, 5.85, rows, col_w=[1.9,2.4,2.7,0.7], size=11.5, row_h=0.52, bold_col0=True)
    tx(s, 7.0, 5.35, 5.85, 0.6, "되돌아오는 arc가 없습니다 — GoA·GoB 발화 한 번이면 끝(흡수).",
       size=13, bold=True, color=INK)
    note(s, "2회차 구조(Fail1·Fail2 경쟁)에 Arm이 하나 끼어 있고 경쟁 전이가 immediate로 바뀐 것이 차이 전부.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "immediate transition이란", "시간이 걸리지 않는 사건 — 오늘의 첫 새 재료")
    def_card(s, 0.55, 1.75, 6.4, 2.75, "immediate transition (즉시 전이)",
             "활성되는 순간 시간 0에 발화하는 전이입니다. Mercury에서는 채워진 검은 얇은 막대로 그립니다.\n"
             "지연이 없으므로 delay·확률분포 입력이 아예 없습니다 — 대신 weight와 priority를 가집니다.",
             formula="활성 → 즉시 발화 (지연 0)")
    rows = [
        ["항목", "timed (1·2회차)", "immediate (오늘)"],
        ["발화 시각", "확률분포 표본(평균 delay)", "활성되면 시간 0"],
        ["그림", "빈 사각 막대", "검은(채워진) 막대"],
        ["속성", "Delay, Priority, Server Type", "Weight, Priority, Guard"],
        ["쓸 때", "고장·수리처럼 '시간이 걸리는' 사건", "분류·정책처럼 '즉시 판정'하는 사건"],
    ]
    tbl(s, 7.25, 1.95, 5.6, rows, col_w=[1.0,2.3,2.3], size=11.5, row_h=0.6, bold_col0=True)
    rect(s, 0.55, 4.6, 6.4, 1.75, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.78, 5.9, 0.35, "막대 모양으로 종류를 구분합니다", size=13.5, bold=True, color=PRIMARY)
    rect(s, 1.15, 5.1, 0.26, 0.8, fill=WHITE, line=PRIM_D, lw=1.6)
    tx(s, 1.55, 5.32, 2.2, 0.4, "timed — 빈 사각형", size=12.5, color=TEXT)
    rect(s, 4.25, 5.1, 0.26, 0.8, fill=INK)
    tx(s, 4.65, 5.32, 2.3, 0.4, "immediate — 검은 막대", size=12.5, color=TEXT)
    footer(s, "Mercury 매뉴얼: timed는 확률분포를, immediate는 weight·priority를 파라미터로 가진다")
    note(s, "1회차 22장에서 'immediate는 3회차에 도입'이라 예고한 것의 회수. 툴바의 Immediate Transition 버튼(4번)은 23장.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "weight — 분기 비율", "같은 우선순위의 immediate 전이끼리 나누는 몫")
    def_card(s, 0.55, 1.75, 6.4, 2.7, "weight (가중치)",
             "같은 marking에서 동시에 활성인 immediate 전이들 사이에서, 각 전이가 선택될 비율을 정하는 숫자입니다.\n"
             "우선순위가 같을 때만 효력이 있습니다 — weight의 절대값은 뜻이 없고 비율만 뜻이 있습니다.",
             formula="P(GoA 선택) = w_A / (w_A + w_B) = 1/(1+3) = 1/4")
    rows = [
        ["가중치 설정", "비율", "분기 확률", "읽는 법"],
        ["w_A : w_B = 1 : 3", "1 : 3", "1/4 · 3/4", "B쪽이 3배 자주"],
        ["w_A : w_B = 1 : 1", "1 : 1", "1/2 · 1/2", "동등 분기"],
        ["w_A : w_B = 9 : 1", "9 : 1", "9/10 · 1/10", "45장 예측 문제"],
    ]
    tbl(s, 7.25, 1.95, 5.6, rows, col_w=[1.9,0.9,1.4,1.4], size=12, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.6, 6.4, 1.55, fill=GTINT, round_=0.06)
    tx(s, 0.85, 4.8, 5.9, 0.4, "2회차와 같은 골격", size=14.5, bold=True, color=GREEN_D)
    tx(s, 0.85, 5.25, 5.9, 0.8,
       "timed 경쟁의 λ₁/(λ₁+λ₂)나 immediate 분기의 w_A/(w_A+w_B)나\n'활성 후보의 몫을 정규화한다'는 계산은 동일합니다.",
       size=12.5, color=TEXT, leading=1.3)
    tx(s, 7.25, 4.4, 5.6, 1.55,
       "주의 — weight는 '시간'과 무관합니다.\nGoB가 weight 3이라고 더 빨리 발화하는 게 아니라,\n같은 순간의 선택에서 3배 자주 뽑힌다는 뜻입니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "검산 규칙: 같은 우선순위 그룹의 분기 확률 합은 1 — 1/4 + 3/4 = 1")
    note(s, "'비율만 뜻이 있다' 강조: 100:300도 1:3과 동일 모델. 9:1 예측은 45장에서 회수.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "priority — 발화 순위", "높으면 독식, 같을 때만 weight가 작동")
    def_card(s, 0.55, 1.75, 6.4, 2.45, "priority (우선순위)",
             "활성된 전이 중 priority가 가장 높은 것만 발화 후보가 됩니다. 낮은 전이는 후보에서 제외됩니다.\n"
             "후보가 둘 이상 남아야(우선순위가 같아야) weight 비율이 작동합니다.",
             formula="후보 = 활성 전이 중 priority 최대 그룹")
    rules = [
        ("규칙 1 — 독식", "priority가 다르면 weight와 무관하게 높은 쪽이 항상 이깁니다"),
        ("규칙 2 — 같으면 비율", "같은 priority 안에서만 weight 비율로 분기합니다"),
        ("규칙 3 — immediate 우선", "immediate 전이는 timed 전이보다 항상 먼저 발화합니다(매뉴얼 규칙)"),
    ]
    y = 2.0
    for t, d in rules:
        rect(s, 7.25, y, 5.6, 1.12, fill=TINT if t != "규칙 3 — immediate 우선" else ATINT, round_=0.05)
        tx(s, 7.5, y+0.12, 5.1, 0.35, t, size=13.5, bold=True, color=PRIMARY)
        tx(s, 7.5, y+0.5, 5.15, 0.55, d, size=12, color=TEXT, leading=1.2)
        y += 1.24
    rect(s, 0.55, 4.35, 6.4, 1.85, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.55, 5.9, 0.35, "오늘 예제에서는", size=13.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 4.95, 5.95, 1.1,
       "GoA·GoB 모두 priority 1(기본) → weight 1:3으로 1/4·3/4.\n"
       "GoB만 priority 2로 올리면? GoA는 후보 탈락 — weight 1:3은 무시되고\nGoB가 항상 발화합니다(결정적). 실측은 36장.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "Mercury 매뉴얼: “the higher the priority, the higher the priority in firing … immediate transitions always have priority over timed transitions”")
    note(s, "규칙 3은 오늘 모델에 직접 등장하진 않음(Arm과 Go는 같은 marking에서 동시 활성 아님) — 개념으로 확정만. 6회차 vanishing 제거 때 실전 등장.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "tangible·vanishing marking", "즉시 전이가 있는 상태는 '머무르지' 않습니다")
    def_card(s, 0.55, 1.75, 6.4, 2.45, "tangible / vanishing marking",
             "즉시 전이가 활성된 marking을 vanishing(소멸 상태)이라고 합니다. 시간 0에 지나쳐 버려 시간이 흐르지 않습니다.\n"
             "시간이 흐르는 marking을 tangible(실재 상태)라고 합니다.",
             formula="즉시 전이 활성 marking → vanishing (체류 시간 0)")
    # 흐름 도식: Ready → Arm → Choice → (즉시) → A/B
    boxes = [("Ready", "tangible", TINT, PRIMARY), ("Choice", "vanishing", RGBColor(0xE9,0xE9,0xEC), MUTED),
             ("A / B", "tangible(흡수)", TINT, PRIMARY)]
    for i, (nm, tag, tint, c) in enumerate(boxes):
        x = 0.75 + i*2.15
        rect(s, x, 4.6, 1.75, 1.05, fill=tint, line=c, lw=1.3, round_=0.08)
        tx(s, x+0.08, 4.78, 1.6, 0.4, nm, size=14.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.08, 5.18, 1.6, 0.35, tag, size=10.5, color=c, align=PP_ALIGN.CENTER)
        if i < 2:
            arrow(s, x+1.78, 5.12, x+2.13, 5.12, color=MUTED, w=2.0)
    tx(s, 0.75, 5.85, 6.2, 0.4, "Arm = 평균 1h (시간 소요)   ·   GoA·GoB = 즉시 (체류 0)",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.25, 2.0, 5.6, 3.6, [
        ("오늘 모델의 분류", "Ready·A·B = tangible, Choice(=GoA·GoB 활성) = vanishing"),
        ("왜 중요한가", "시간이 흐르는 상태만 확률계산의 재료 — 6회차 CTMC에서 vanishing은 제거됩니다"),
        ("Token Game에서는", "클릭 순서를 우리가 고르므로 Choice에 토큰이 '보이긴' 합니다(28장)"),
    ], size=13, gap=11)
    footer(s, "vanishing marking은 머무르지 않으므로 'Choice에 있을 확률'은 항상 0 — 38장 실측으로 확인")
    note(s, "tangible/vanishing 구분은 6회차(SPN→CTMC)의 핵심 준비 개념. 오늘은 'Choice는 시계가 안 도는 상태'라는 감각만.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "언제 immediate를 쓰는가", "경쟁(2회차)과 분기(오늘)는 다른 질문입니다")
    rows = [
        ["구분", "timed 경쟁 (2회차)", "immediate 분기 (오늘)"],
        ["질문", "어느 사건이 먼저 일어나나?", "어느 쪽으로 보낼까?"],
        ["결정 주체", "각 전이의 시간 표본(확률)", "정책 — weight·priority"],
        ["시간", "경쟁하는 동안 시간이 흐름", "분기 자체는 시간 0"],
        ["확률식", "λᵢ / Σλⱼ", "wᵢ / Σwⱼ"],
        ["같은 점", "활성 후보의 비율을 정규화", "활성 후보의 비율을 정규화"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.1,2.9,2.9], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.45, 1.95, 4.35, 2.5, fill=GTINT, round_=0.05)
    tx(s, 8.7, 2.18, 3.85, 0.4, "실무의 즉시 분기", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.7, 2.62, 3.9, 1.7,
       "•  장애 등급 분류 — 치명/일반 라우팅\n•  메뉴·버튼 선택의 모델 표현\n•  정책 fallback — primary 장애 시\n    예비 경로로 즉시 전환\n\n전부 '시간이 걸리는 판단'이 아닌 것들.",
       size=12, color=TEXT, leading=1.35)
    rect(s, 8.45, 4.65, 4.35, 1.65, fill=ATINT, round_=0.05)
    tx(s, 8.7, 4.85, 3.85, 0.4, "기본 2단 패턴", size=13.5, bold=True, color=AMBER)
    tx(s, 8.7, 5.28, 3.9, 0.95,
       "timed로 도달한 뒤(오늘은 Arm)\nimmediate로 갈라지는 구조 —\n실무 SRN에서 가장 흔한 모양입니다.",
       size=12, color=TEXT, leading=1.3)
    tx(s, 0.55, 5.85, 7.6, 0.75,
       "정리 — '시간의 경쟁'은 timed끼리, '정책의 분기'는 immediate로 적습니다.\n한 모델 안에 둘 다 들어가는 것이 보통이고, 오늘 모델이 그 첫 예입니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "'timed 다음 immediate' 2단 패턴은 6회차 CTMC 유도의 기본형 — 미리 눈에 익혀두라는 안내.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 시스템 정의", "준비 1시간, 그 뒤 즉시 갈라지는 작업")
    rect(s, 0.55, 1.8, 4.3, 3.3, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "시나리오", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 3.75, 2.4,
       "작업 하나가 접수되어(Ready)\n평균 1시간 준비를 거친 뒤(Arm),\n\n처리 창구 A 또는 B로\n정책 비율대로 즉시 배정됩니다.\n\n창구에 도착하면 처리는 계속\n되지만 오늘은 배정 결과(A/B)만\n관찰합니다.",
       size=12.5, color=TEXT, leading=1.4)
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["상태", "Ready", "접수·대기 중", "—"],
        ["상태", "Choice", "분기점(즉시 통과)", "—"],
        ["상태", "A / B", "배정 완료(흡수)", "—"],
        ["사건", "Arm", "준비 완료", "평균 1h (timed)"],
        ["사건", "GoA / GoB", "창구 배정", "즉시 (immediate)"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[0.8,1.8,3.0,2.1], size=12.5, row_h=0.5, bold_col0=True)
    tx(s, 5.3, 5.15, 7.4, 0.6,
       "왜 이런 시나리오인가 — '시간이 걸리는 단계'와 '즉시 판정되는 단계'를 한 모델에 담기 위한\n가장 작은 예제입니다. 수리·복귀가 없는 것은 2회차와 같은 이유(질문을 좁히기)입니다.",
       size=12.5, color=MUTED, leading=1.3)
    footer(s, "이 표가 곧 모델 명세입니다. 21–25장에서 이 표를 그림으로 옮깁니다.")
    note(s, "실무 유비: 티켓 분류, 요청 라우팅. '창구 처리 시간'까지 넣으면 4회차 이후 확장 과제.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "marking 상태", "4개뿐 — 그중 하나는 스쳐 지나갑니다")
    chip(s, 0.55, 1.62, "모식도")
    marks = [("M0 = (1,0,0,0)", "Ready — 출발 (tangible)", 1, 0, 0, 0),
             ("Mv = (0,1,0,0)", "Choice — 분기점 (vanishing)", 0, 1, 0, 0),
             ("MA = (0,0,1,0)", "A 배정 — 흡수", 0, 0, 1, 0),
             ("MB = (0,0,0,1)", "B 배정 — 흡수", 0, 0, 0, 1)]
    for i, (cap, sub, r, c, a, b) in enumerate(marks):
        x = 0.55 + (i % 2)*6.25; y = 1.95 + (i//2)*2.35
        _branch_net(s, x+0.35, y, 5.3, 1.55, ready=r, choice=c, a=a, b=b,
                    labels=False, place_d=0.44, size=9)
        tx(s, x+0.1, y+1.75, 2.6, 0.3, cap, size=12.5, bold=True, color=PRIMARY)
        tx(s, x+2.75, y+1.75, 3.3, 0.3, sub, size=11.5, color=MUTED)
    tx(s, 0.55, 6.45, 12.2, 0.5,
       "marking 순서는 ( #Ready, #Choice, #A, #B )로 고정합니다. Mv는 GoA·GoB가 즉시 활성인 vanishing 상태 — 시간이 흐르지 않습니다.",
       size=13, color=TEXT)
    note(s, "1·2회차 표기의 확장. vanishing 표기에 v를 붙여 구분. 흡수 2개(MA·MB)는 2회차와 동일 구조.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "파라미터 확정", "이 표 하나가 오늘 계산의 전부입니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "종류", "입력 → 출력", "Mercury 입력", "환산/의미"],
        ["Arm", "timed (지수)", "Ready → Choice", "delay = 1", "rate = 1 h⁻¹"],
        ["GoA", "immediate", "Choice → A", "weight = 1", "기본 priority 1"],
        ["GoB", "immediate", "Choice → B", "weight = 3", "기본 priority 1"],
    ]
    tbl(s, 0.55, 2.0, 7.5, rows, col_w=[0.9,1.5,2.0,1.6,1.8], size=12.5, row_h=0.55, bold_col0=True)
    rect(s, 8.35, 2.0, 4.45, 2.4, fill=ATINT, round_=0.05)
    tx(s, 8.6, 2.22, 3.95, 0.4, "오늘의 비교 3형제", size=13.5, bold=True, color=AMBER)
    tx(s, 8.6, 2.66, 4.0, 1.6,
       "① branch_weight — w 1:3 (기본형)\n② branch_equal — w 1:1\n③ branch_priority — GoB priority 2\n\n같은 그림, 속성 한 곳씩만 다른 세 모델로\n분기 규칙의 효과를 분리해 봅니다.",
       size=12, color=TEXT, leading=1.35)
    tx(s, 0.55, 4.85, 7.5, 1.0,
       "검산 — 같은 우선순위이므로 weight 비율이 그대로 분기 확률: 1/(1+3) = 1/4, 3/4.\n"
       "timed는 Arm 하나뿐이라 경쟁 상대가 없습니다 — Arm의 시간 표본이 곧 다음 사건 시각입니다.",
       size=13, bold=True, color=INK, leading=1.35)
    footer(s, "Mercury 입력 위치: weight·priority는 Immediate Transition Properties(24장), delay는 Timed Transition Properties")
    note(s, "'경쟁 상대가 없는 timed' — 2회차와 대비되는 점. Arm이 발화하면 무조건 Choice 도달.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "손계산 ① — 분기 확률", "Mercury를 켜기 전에 숫자를 예약합니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("활성 확인", "Choice에 토큰 도착 (#Choice=1)\nGoA·GoB 모두 활성"),
        ("우선순위 확인", "둘 다 priority 1 (같음)\n→ weight 비율 적용"),
        ("비율", "w_A : w_B = 1 : 3"),
        ("정규화", "1/(1+3) = 1/4 = 0.25\n3/(1+3) = 3/4 = 0.75"),
    ], gap=1.05)
    rect(s, 6.9, 2.15, 5.95, 1.9, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "이 숫자의 의미", size=14.5, bold=True, color=GREEN_D)
    tx(s, 7.2, 2.85, 5.4, 1.1,
       "작업 100건이 Choice에 도착하면 약 25건은 A로, 75건은 B로 배정됩니다.\n"
       "배정은 '즉시' — 대기시간 0이고, 반복의 비율이 1/4·3/4입니다.",
       size=13, color=TEXT, leading=1.3)
    rect(s, 6.9, 4.3, 5.95, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.5, 5.4, 1.15,
       "예약 — 1/4·3/4는 't→∞의 배정 비율'입니다.\n유한 시각 t에는 아직 Arm도 발화 전인 경우가 남습니다(다음 장).\n실측 대조 시 이 구분을 반드시 씁니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "2회차 14장과 동일한 '예약' 절차. 남은 확률 개념은 다음 장의 e^(−t).")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "손계산 ② — 시간이 지나면", "Arm이 timed이므로 남은 확률이 e^(−t)로 줄어듭니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("아직 Arm 전", "P(Ready에 있음, t) = e^(−t)\nArm rate = 1 h⁻¹"),
        ("배정 완료", "1 − e^(−t) — 시간이 지나면 1로 감"),
        ("분기 반영", "완료된 가운데 A 비중 1/4,\nB 비중 3/4"),
        ("결과 식", "P(A, t) = (1/4)(1−e^(−t))\nP(B, t) = (3/4)(1−e^(−t))"),
    ], gap=1.05)
    rows = [
        ["t (h)", "e^(−t)  (아직)", "P(A, t)", "P(B, t)"],
        ["1", "0.367879", "0.158030", "0.474090"],
        ["5", "0.006738", "0.248316", "0.744947"],
        ["20", "0.000000", "0.250000", "0.750000"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[1.0,1.85,1.5,1.5], size=13, row_h=0.5, bold_col0=True)
    tx(s, 6.9, 4.4, 5.95, 1.3,
       "유도 표(기준값, 6자리) — 2회차의 (1−e^(−Λt)) 구조에서\nΛ가 Arm 하나의 rate 1로 바뀐 형태입니다.\n이 값들이 32–33장 실측과의 대조 기준입니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "e^(−t) 유도(적분)는 6회차 — 오늘은 '남은 확률 × 분기 비율' 구조로 사용")
    note(s, "t=20에서 e^(−20)≈2×10⁻⁹ — 사실상 수렴. 그래서 실측 관찰도 t=20까지(34장 관례와 연결).")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "가중치가 같으면 — 1:1", "2회차 예상 문제의 immediate 버전")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("설정", "w_A = w_B = 1\n(priority 둘 다 1)"),
        ("비율", "1 : 1"),
        ("정규화", "1/2 · 1/2"),
        ("결과 식", "P(A,t) = (1/2)(1−e^(−t))\n양쪽 같은 값"),
    ], gap=1.0)
    rows = [
        ["t (h)", "P(A, t) = P(B, t)"],
        ["1", "0.316030"],
        ["5", "0.496631"],
        ["20", "0.500000"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[1.3,2.6], size=13, row_h=0.52, bold_col0=True)
    rect(s, 6.9, 4.35, 5.95, 1.5, fill=GTINT, round_=0.05)
    tx(s, 7.2, 4.55, 5.4, 0.4, "2회차와 정확히 같은 결론", size=13.5, bold=True, color=GREEN_D)
    tx(s, 7.2, 4.98, 5.45, 0.8,
       "2회차 종이 연습 질문 1 — 'delay가 같은 두 전이의 첫 발화 확률'도 1/2·1/2이었습니다.\nrate가 같든 weight가 같든, 비율이 같으면 균등 분기입니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "실측(branch_equal)은 35장 — t=20에서 0.499999999로 수렴 확인")
    note(s, "2회차 17장 질문 1의 회수. '같은 골격' 메시지의 실측 근거가 35장.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "우선순위를 올리면 — 결정적", "weight가 무시되는 순간")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("설정 변경", "GoB만 priority = 2\n(GoA는 1, weight는 1:3 그대로)"),
        ("후보 선정", "활성 둘 중 최고 priority 그룹\n= GoB만 남음"),
        ("weight 무시", "후보가 하나 → 비율 계산 없음\nw는 아무 영향 없음"),
        ("결과", "P(A,t) = 0\nP(B,t) = 1 − e^(−t)"),
    ], gap=1.05)
    rows = [
        ["t (h)", "P(A, t)", "P(B, t)"],
        ["1", "0", "0.632121"],
        ["5", "0", "0.993262"],
        ["20", "0", "1.000000"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[1.3,1.6,1.6], size=13, row_h=0.52, bold_col0=True)
    rect(s, 6.9, 4.35, 5.95, 1.5, fill=ATINT, round_=0.05)
    tx(s, 7.2, 4.55, 5.4, 0.4, "확률이 사라진다", size=13.5, bold=True, color=AMBER)
    tx(s, 7.2, 4.98, 5.45, 0.8,
       "priority가 다르면 모델이 결정적(deterministic)이 됩니다. 확률적 분기가 필요한 자리에\npriority를 잘못 넣으면 '아무리 실행해도 한쪽만 나오는' 모델이 됩니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "실측(branch_priority)은 36장 — P{#A=1}은 모든 시점에서 0")
    note(s, "실무 오류 사례와 직결: '왜 항상 B로만 가지요?' → priority 확인이 첫 번째 체크. 44장에서 재정리.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "종이 연습 — 발화 시나리오", "빈칸을 채우며 흐름을 확인합니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["단계", "활성 전이", "선택 규칙", "발화 후 marking"],
        ["0 (시작)", "—", "—", "(1, 0, 0, 0)"],
        ["1", "Arm (timed)", "경쟁 상대 없음", "(0, 1, 0, 0)"],
        ["2", "GoA·GoB 동시", "( ＿ ) : ( ＿ ) = 1/4 : 3/4", "(0, 1, 0, 0) 유지"],
        ["3-a", "( ＿ ) 승리", "— (흡수)", "( ＿ )"],
        ["3-b", "( ＿ ) 승리", "— (흡수)", "( ＿ )"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[1.1,2.1,2.0,2.1], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.15, 7.2, 0.8,
       "정답 — 2단계: 1:3 = 1/4:3/4. 3-a: GoA → (0,0,1,0). 3-b: GoB → (0,0,0,1).\n"
       "단계 2의 marking이 단계 1과 같은 것에 주목 — GoA·GoB 발화 전에 시간이 흐르는 단계가 없습니다.",
       size=12.5, color=MUTED, leading=1.3)
    rect(s, 8.15, 2.0, 4.65, 3.4, fill=WHITE, line=LINE, lw=1.2, round_=0.04)
    tx(s, 8.4, 2.25, 4.15, 0.4, "강의 중 발화 — 질문 2개", size=14, bold=True, color=PRIMARY)
    tx(s, 8.4, 2.75, 4.2, 2.5,
       "질문 1 — M0=(1,0,0,0)에서 GoA를 직접 발화시킬 수 있는가?\n\n질문 2 — A에 도착한 뒤 다시 Ready로 올 방법이 있는가?\n\n(답은 28–29장 Token Game에서 확인)",
       size=13, color=TEXT, leading=1.4)
    note(s, "답: 1 불가(GoA 입력은 Choice, #Choice=0) / 2 없음(되돌리는 arc 없음 — 흡수). vanishing '체류 0'을 2단계 표가 보여줌.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "Mercury로 만들기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "입력(소비)", "출력(생성)", "종류"],
        ["Arm", "Ready 1개", "Choice 1개", "timed, delay 1"],
        ["GoA", "Choice 1개", "A 1개", "immediate, w=1"],
        ["GoB", "Choice 1개", "B 1개", "immediate, w=3"],
    ]
    tbl(s, 0.55, 2.0, 6.7, rows, col_w=[0.9,1.6,1.6,2.0], size=12.5, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 4.0, 6.6, 2.2, [
        ("토큰 보존", "어느 발화에서도 #Ready+#Choice+#A+#B = 1 (소비=생성)"),
        ("상태공간", "도달 marking = {(1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1)}"),
        ("흡수 점검", "MA·MB에서 활성 전이 0개 — 배정은 되돌아오지 않음"),
        ("준비 완료", "이제 Mercury 입력으로 옮깁니다 (20장~)"),
    ], size=13.5, gap=9)
    rect(s, 7.5, 2.0, 5.3, 3.3, fill=GTINT, round_=0.05)
    tx(s, 7.75, 2.25, 4.8, 0.4, "체크리스트 요약", size=13.5, bold=True, color=GREEN_D)
    tx(s, 7.75, 2.72, 4.85, 2.4,
       "[v] place 4개 이름·의미 확정\n[v] timed 1개(delay 1)·immediate 2개(w 1:3)\n[v] priority는 세 모델 계획 확정(1:1:1 / 1:1:1 / 1:1:2)\n[v] 초기 marking (1,0,0,0)\n[v] 분기 확률 1/4·3/4 유도·보존 확인",
       size=12.5, color=TEXT, font=F, leading=1.5)
    note(s, "여기까지 약 55분. 이후 절반은 Mercury 조작·실행.")

# ---------- D. 설계·모델 만들기 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "새로운 조작은 딱 하나 — immediate 배치")
    steps = [("place 배치", "Ready·Choice·A·B 4개", 21),
             ("timed Arm", "delay=1 입력 (2회차 복습)", 22),
             ("immediate 2개", "툴바 4번 — 오늘의 새 버튼", 23),
             ("weight·priority", "속성 창에서 w=1·3 입력", 24),
             ("arc 6개·저장", "분기 구조 완성", 27)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*2.55
        rect(s, x, 2.3, 2.3, 1.75, fill=GTINT if i == 2 else TINT, round_=0.08)
        badge(s, x+0.93, 2.55, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.15, 2.1, 0.35, t, size=13, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.5, 2.1, 0.55, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.1)
        if i < 4:
            arrow(s, x+2.32, 3.2, x+2.54, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.5, 12.2, 0.4,
       "place·timed·arc 조작은 1·2회차에서 전부 배웠습니다 — 오늘 처음 하는 클릭은 [Immediate Transition] 버튼 하나입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.05, 12.2, 0.9,
       "입력할 속성도 적습니다 — Arm: delay 1. GoA: weight 1. GoB: weight 3 (priority는 모두 기본 1).\n"
       "3형제 모델 중 branch_weight을 먼저 완성하고, equal·priority는 속성값만 바꿔 복사해 만듭니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "25장의 3형제 파라미터 표와 이 로드맵이 대응. 복제 접근(File→Save As)이 실습 시간 절약 포인트.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "place 설계", "상태 4개 — 이번엔 marking 전부 0과 1")
    rows = [
        ["place", "뜻", "토큰 1개의 의미", "초기값"],
        ["Ready", "접수·대기", "작업 1건이 준비 전", "1"],
        ["Choice", "분기점", "작업이 배정 직전 상태", "0"],
        ["A / B", "배정 완료(흡수)", "작업이 창구에 도착", "0"],
    ]
    tbl(s, 0.55, 1.95, 7.5, rows, col_w=[1.2,1.9,2.9,1.0], size=13, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.5, 7.4, 1.7, [
        ("입력 위치", "Place Properties → Marking — 1회차에서 쓴 것과 같은 창"),
        ("이름 규칙", "알파벳 시작·영숫자·밑줄 — Ready·Choice·A·B 모두 준수"),
        ("초기 토큰은 Ready 1개", "A·B·Choice는 기본값 0 그대로"),
    ], size=13.5, gap=10)
    pn_model(s, 8.5, 2.2, 4.3, 3.4,
             places=[("Ready", 0.06, 0.5, 1), ("Choice", 0.40, 0.5, 0),
                     ("A", 0.93, 0.15, 0), ("B", 0.93, 0.85, 0)],
             transitions=[], arcs=[], place_d=0.6, size=11)
    tx(s, 8.5, 5.75, 4.3, 0.5, "이 시점 상태 — place 4개만 있는 그림",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "원 4개 배치 간격은 오른쪽 위처럼 넓게 — 뒤에 전이 3개와 arc 6개가 들어감.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "timed transition 설계", "Arm 하나 — 2회차와 같은 창, 값만 1")
    rows = [
        ["필드", "입력값", "의미"],
        ["Name", "Arm", "준비 완료 전이"],
        ["Probability Distribution", "Exponential", "지수분포 (수치해석 가능)"],
        ["Delay", "1", "평균 준비시간 1h"],
        ["Priority / Server Type", "1 / SSS (기본)", "경쟁 상대가 없어 무의미"],
    ]
    tbl(s, 0.55, 1.95, 7.5, rows, col_w=[2.5,2.2,2.8], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.95, 7.5, 1.35, fill=TINT, round_=0.05)
    tx(s, 0.8, 5.15, 7.0, 0.35, "환산 확인", size=13.5, bold=True, color=PRIMARY)
    tx(s, 0.8, 5.55, 7.05, 0.7,
       "delay 1 h → rate = 1/1 = 1 h⁻¹. 남은 확률 e^(−t)의 t가 그대로 시간 단위가 됩니다(15장 유도와 연결).",
       size=12.5, color=TEXT, leading=1.3)
    pn_model(s, 8.5, 2.2, 4.3, 3.4,
             places=[("Ready", 0.06, 0.5, 1), ("Choice", 0.93, 0.5, 0)],
             transitions=[("Arm", 0.5, 0.5, "timed", None)],
             arcs=[("Ready", "Arm", "io", None), ("Arm", "Choice", "io", None)],
             place_d=0.6, size=11)
    # 'Arm' 라벨은 수평 arc 위쪽에 따로 (arc가 라벨을 관통하지 않게)
    tx(s, 8.5+0.5*4.3-0.6, 2.2+1.7-0.58, 1.2, 0.28, "Arm", size=11, bold=True,
       color=INK, align=PP_ALIGN.CENTER)
    tx(s, 8.5, 5.75, 4.3, 0.5, "timed는 빈 사각 막대 — 6장 표기 그대로",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "입력 창 구조는 2회차와 동일 — 새 캡처 없이 표로 진행. Server Type은 4회차 주제.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "immediate transition 배치", "오늘의 새 조작 — 툴바 4번 버튼")
    chip(s, 0.55, 1.62, "화면")
    rows = [
        ["순서", "조작", "결과"],
        ["1", "툴바 [Immediate Transition] 클릭", "버튼 활성 상태"],
        ["2", "Choice 오른쪽 위쪽 클릭", "검은 막대 1개 (GoA 자리)"],
        ["3", "Choice 오른쪽 아래쪽 클릭", "검은 막대 1개 추가 (GoB 자리)"],
        ["4", "[Selection]으로 복귀 후 위치 조정", "위 GoA·아래 GoB 배치"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[0.7,3.4,2.9], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.15, 7.3, 1.1,
       "1회차에서 안내한 툴바 지도의 4번 버튼입니다(6번 Exponential 옆). 만들어지는 모양은\n채워진 검은 막대 — '시간이 걸리지 않는다'는 뜻의 표기이고, 속성 창은 다음 장입니다.",
       size=12.5, color=MUTED, leading=1.3)
    pn_model(s, 8.35, 2.2, 4.5, 3.5,
             places=[("Choice", 0.05, 0.5, 1), ("A", 0.95, 0.15, 0), ("B", 0.95, 0.85, 0)],
             transitions=[("GoA", 0.55, 0.15, "imm", "GoA"), ("GoB", 0.55, 0.85, "imm", "GoB")],
             arcs=[("Choice", "GoA", "io", None), ("GoA", "A", "io", None),
                   ("Choice", "GoB", "io", None), ("GoB", "B", "io", None)],
             place_d=0.6, size=11)
    tx(s, 8.35, 5.85, 4.5, 0.5, "이 시점 상태 — Choice에서 A·B로 갈라지는 뼈대",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "arc는 아직 없어도 그림에 미리 그려 둔 것은 배치 가이드용. 실제 조작 순서는 막대 배치 → 속성 → arc(27장).")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "Immediate Transition Properties", "필드는 5개 — 오늘 입력은 Name과 Weight")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig48_immediate_props.png", 0.55, 2.0, 5.5, 3.6)
    tx(s, 0.55, 5.68, 5.5, 0.3, "Properties of Immediate Transitions (공식 매뉴얼 Figure 48)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "GoA 입력값", "GoB 입력값", "의미"],
        ["Name", "GoA", "GoB", "식별자 (규칙 동일)"],
        ["Priority", "1 (기본)", "1 (기본)", "우선순위 — 8장 규칙"],
        ["Weight", "1", "3", "분기 비율 1:3"],
        ["Guard Expression", "(비움)", "(비움)", "4회차에 도입"],
        ["Description", "(비움)", "(비움)", "사람용 메모"],
    ]
    tbl(s, 6.35, 2.0, 6.5, rows, col_w=[1.9,1.3,1.3,2.6], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 6.35, 5.6, 6.5, 0.9,
       "timed 창(Figure 44)과 비교하면 Delay·Server Type이 없고 Weight가 있습니다.\n"
       "여는 법은 동일 — 더블클릭, 우클릭 → Properties, 좌측 목록 더블클릭 셋 다 가능합니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "핵심 캡처 장. 'Weight=3'을 GoB에 넣는 순간 모델이 완성되는 순간 — 25장 표의 branch_weight 행.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "세 모델의 파라미터 확정", "같은 그림, 속성 한 곳씩만 다릅니다")
    rows = [
        ["모델 파일", "GoA", "GoB", "예상 분기(t→∞)"],
        ["branch_weight", "w=1, p=1", "w=3, p=1", "1/4 · 3/4"],
        ["branch_equal", "w=1, p=1", "w=1, p=1", "1/2 · 1/2"],
        ["branch_priority", "w=1, p=1", "w=3, p=2", "0 · 1 (독식)"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[2.1,1.6,1.6,2.3], size=13, row_h=0.56, bold_col0=True)
    rect(s, 8.45, 2.0, 4.35, 2.75, fill=ATINT, round_=0.05)
    tx(s, 8.7, 2.22, 3.85, 0.4, "한 번에 한 요인씩", size=13.5, bold=True, color=AMBER)
    tx(s, 8.7, 2.66, 3.9, 1.9,
       "weight 형제(1:3 vs 1:1) — weight 효과만 분리\n\npriority형 — priority 효과만 분리\n(weight 1:3은 그대로 둔 채)\n\n비교 실험 설계의 기본 규칙입니다.",
       size=12, color=TEXT, leading=1.35)
    tx(s, 0.55, 4.95, 7.6, 1.0,
       "GUI에서 만들 때 — branch_weight.xml을 먼저 완성해 저장하고, Save As로 복사한 뒤\n속성 창에서 해당 필드 하나만 고쳐 branch_equal.xml·branch_priority.xml을 만듭니다.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "이 표의 세 파일이 31장 이하 CLI 전문·실행과 1:1 대응합니다 (실행 결과 32·35·36장)")
    note(s, "실습 시간 배분: weight 완성 10분, 복사 변형 5분. 예상 열은 학생이 손으로 채우게 한 뒤 공개.")
