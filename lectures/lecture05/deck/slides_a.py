# -*- coding: utf-8 -*-
"""5회차 슬라이드 1–25번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GREEN_D = RGBColor(0x14, 0x6A, 0x3A)

def _shared_net(s, x, y, w, h, up=2, down=0, rm=1, broken=False, labels=True,
                place_d=0.6, size=11):
    """4회차 shared2 net. broken=True면 Repair→Repairman 반환 arc를 뺀다."""
    arcs = [("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
            ("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
            ("Repairman", "Repair", "io", None)]
    if not broken:
        arcs.append(("Repair", "Repairman", "io", None))
    return pn_model(s, x, y, w, h,
        places=[("Up", 0.15, 0.38, up), ("Down", 0.85, 0.38, down), ("Repairman", 0.50, 0.90, rm)],
        transitions=[("Fail", 0.35, 0.08, "timed", "Fail" if labels else None),
                     ("Repair", 0.65, 0.70, "timed", "Repair" if labels else None)],
        arcs=arcs, place_d=place_d, size=size)

def _ctmc_dark(s, x, y, w, h, states, arcs, d=0.66, size=12,
               c_line=None, c_txt=None, c_lab=None, c_tok=None):
    """다크 배경용 ctmc_chain — deck_lib.ctmc_chain과 동일 기하, 밝은 색상만 지정."""
    c_line = c_line or RGBColor(0xC7, 0xD3, 0xDE); c_txt = c_txt or WHITE
    c_lab = c_lab or AMBER; c_tok = c_tok or RGBColor(0x7F, 0xD1, 0xA8)
    pos = {}
    for nm, rx, ry, _ab, _ini in states:
        pos[nm] = (x + rx*w, y + ry*h)
    for src, dst, lab, off in arcs:
        (x1, y1), (x2, y2) = pos[src], pos[dst]
        dx, dy = x2-x1, y2-y1
        L = math.hypot(dx, dy) or 1e-6
        ux, uy = dx/L, dy/L
        nx, ny = -uy, ux
        cx, cy = (x1+x2)/2 + nx*off, (y1+y2)/2 + ny*off
        dx2, dy2 = x2-cx, y2-cy
        L2 = math.hypot(dx2, dy2) or 1e-6
        sx, sy = cx - dx2/L2*(d/2+0.02), cy - dy2/L2*(d/2+0.02)
        ex, ey = cx + dx2/L2*(d/2+0.02), cy + dy2/L2*(d/2+0.02)
        arrow(s, sx, sy, ex, ey, color=c_line, w=1.8)
        if lab:
            tx(s, cx-0.6, cy-0.42, 1.2, 0.26, lab, size=size-1, color=c_lab,
               bold=True, font=FM, align=PP_ALIGN.CENTER)
    for nm, _rx, _ry, ab, ini in states:
        cx, cy = pos[nm]
        circle(s, cx, cy, d, fill=WHITE, line=c_line, lw=2.0)
        if ab:
            circle(s, cx, cy, d+0.12, fill=None, line=c_line, lw=1.4)
        if ini:
            circle(s, cx, cy, 0.16, fill=c_tok, line=None)
        tx(s, cx-0.8, cy+d/2+0.04, 1.6, 0.28, nm, size=size, bold=True,
           color=c_txt, align=PP_ALIGN.CENTER)
    return pos

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    rect(s, 7.15, 1.6, 5.75, 4.7, fill=RGBColor(0x16, 0x28, 0x3C), round_=0.04)
    _ctmc_dark(s, 7.35, 1.85, 5.35, 4.2,
               states=[("(2,0,1)", 0.12, 0.5, False, True),
                       ("(1,1,1)", 0.5, 0.5, False, False),
                       ("(0,2,1)", 0.88, 0.5, False, False)],
               arcs=[("(2,0,1)", "(1,1,1)", "Fail", 0.28),
                     ("(1,1,1)", "(2,0,1)", "Repair", -0.28),
                     ("(1,1,1)", "(0,2,1)", "Fail", 0.28),
                     ("(0,2,1)", "(1,1,1)", "Repair", -0.28)], d=0.78, size=12,
               c_line=LIGHT, c_txt=WHITE, c_tok=LGREEN)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 5회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "도달 가능 marking과\n불변량", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.85,
       "모델이 '돌아간다'는 것과 '옳다'는 것은 다른 문제입니다.\n모델이 갈 수 있는 상태를 전부 세고, 절대 깨지지 않는 법칙으로 검증합니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "표지 그림 = 오늘의 핵심 산출물(도달 marking 그래프). 4회차 shared2를 새 모델 없이 재사용 — 구조 검증 회차.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“수리가 끝나도 인력을 돌려주지 않는 모델(그런데 문법은 완전히 맞는)은\n어디까지 갈 수 있을까?\n그 모델의 장기 가용도는 얼마일까?”",
       size=24, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.95, 6.9, 2.4, [
        ("오늘의 산출물 ①", "정상 net의 도달 marking 열거 — 3종 (12–13장 표)"),
        ("오늘의 산출물 ②", "오류 net(인력 미반환)의 열거 — 6종, 흡수 발견 (17장 표)"),
        ("오늘의 산출물 ③", "실행 대조 — 가용도 0.983607 vs 0, 감쇠 곡선 실측"),
    ], size=15, gap=12)
    ctmc_chain(s, 7.95, 2.2, 4.95, 3.3,
               states=[("(2,0,1)", 0.5, 0.12, False, True),
                       ("(1,1,1)", 0.14, 0.55, False, False),
                       ("(0,2,1)", 0.86, 0.55, False, False),
                       ("(2,0,0)", 0.5, 0.55, False, False),
                       ("(0,2,0)", 0.5, 0.95, True, False)],
               arcs=[("(2,0,1)", "(1,1,1)", "", 0.0), ("(1,1,1)", "(0,2,1)", "", 0.0),
                     ("(0,2,1)", "(0,2,0)", "", 0.0), ("(2,0,0)", "(0,2,0)", "", 0.0)],
               d=0.55, size=10)
    tx(s, 7.95, 5.75, 4.95, 0.55, "오류 net이 갈 수 있는 상태들 — 이중 원(0,2,0)이 흡수.\n(완전한 그래프는 18장)",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
    note(s, "'문법이 맞는데 어딘가 이상한' 모델 — 오늘의 적. 실행은 오류 없이 돌아가고 결과만 완전히 달라짐을 보여주는 회차.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("도달 가능 marking", "초기 marking에서 발화로 갈 수 있는 상태 전체를 빠짐없이 열거한다"),
        ("P-불변량", "#Up+#Down=2, #Repairman=1 같은 보존 법칙을 발화별로 확인한다"),
        ("incidence 행렬", "C = O − I의 정의를 이해하고 GUI에서 읽는다"),
        ("오류 모델 해부", "인력 미반환 net의 열거로 흡수 상태를 찾아낸다"),
        ("검증 관행", "불변량→열거→Token Game 3단 검증으로 실행 전에 오류를 잡는다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 'marking 열거표'는 오늘 12·17장 표가 그대로 양식입니다.",
       size=12.5, color=MUTED)
    note(s, "목표 5(검증)이 이 회차의 정체. 계획서 학습목표 5번(검증)의 대표 회차.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "4회차에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("4회차에서 가져온 것", PRIMARY, TINT, [
            ("shared2 net", "Up·Down·Repairman, (2,0,1) — 오늘도 이 모델"),
            ("활성·발화 규칙", "입력 토큰 ≥ multiplicity, 소비·생성"),
            ("Token Game", "활성 전이 초록 확인 (28–29장 경험)"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("도달 가능 marking", "갈 수 있는 상태 전체 — 6장"),
            ("P-불변량", "모든 발화에서 보존 — 7장"),
            ("incidence 행렬", "C = O − I — 8장"),
            ("siphon·trap", "구조적 교착 뷰 — 9장 한 줄"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("CTMC 계산", "6회차 — 오늘은 상태 '목록'까지만"),
            ("민감도 분석", "16회차 — 오류 진단 회차와 연결"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=13, gap=10, dot=c)
    note(s, "새 모델 제작 없음 — 4회차 파일을 열어 바로 시작. '검증 도구 배우기'에 시간을 다 쓰는 회차.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "오늘의 산출물 미리 보기", "숫자 두 줄이 오늘의 전부입니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["모델", "도달 marking", "흡수", "장기 가용도", "평균 작동"],
        ["shared2 (정상)", "3종", "없음", "0.9836065…", "1.8032786…"],
        ["shared2_broken", "6종", "(0,2,0)", "0", "0"],
    ]
    tbl(s, 0.55, 2.05, 7.6, rows, col_w=[1.9,1.5,1.1,1.7,1.5], size=12.5, row_h=0.6, bold_col0=True)
    rect(s, 0.55, 4.1, 7.6, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.8, 4.3, 7.1, 0.4, "같은 그림처럼 생겼는데 — ", size=14, bold=True, color=AMBER)
    tx(s, 0.8, 4.75, 7.15, 0.65,
       "차이는 arc 하나(수리 시 인력 반환). 실행 파일 둘 다 오류 없이 돌아갑니다.\n결과는 0.983607과 0 — 어느 쪽이 진짜 설계 의도였는지는 모델이 말해주지 않습니다.",
       size=12.5, color=TEXT, leading=1.3)
    ctmc_chain(s, 8.6, 2.15, 4.2, 2.4,
               states=[("(2,0,1)", 0.15, 0.5, False, True), ("(1,1,1)", 0.5, 0.5, False, False),
                       ("(0,2,1)", 0.85, 0.5, False, False)],
               arcs=[("(2,0,1)", "(1,1,1)", "", 0.22), ("(1,1,1)", "(2,0,1)", "", -0.22),
                     ("(1,1,1)", "(0,2,1)", "", 0.22), ("(0,2,1)", "(1,1,1)", "", -0.22)],
               d=0.5, size=9.5)
    ctmc_chain(s, 8.6, 4.6, 4.2, 1.7,
               states=[("(2,0,1)", 0.5, 0.1, False, True), ("(0,2,0)", 0.5, 0.85, True, False)],
               arcs=[("(2,0,1)", "(0,2,0)", "…", 0.0)], d=0.5, size=9.5)
    tx(s, 8.6, 6.65, 4.2, 0.35, "위: 정상(3종 순환) · 아래: 오류(흡수로 빨려듦)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "표의 값은 실측(shared2·shared2_broken stdout 원본 6자리 미만 표기 — 전체는 30·31장). 도달 그래프 두 그림이 요약.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "도달 가능 marking이란", "모델이 갈 수 있는 상태의 전체 목록")
    def_card(s, 0.55, 1.75, 6.4, 2.1, "도달 가능 marking (reachable marking)",
             "초기 marking에서 발화를 한 번 이상 반복해 도달할 수 있는 marking 전체의 집합입니다.\n"
             "이 집합이 모델의 상태공간(state space)입니다 — 여기 없는 상태는 그 모델에서 일어날 수 없습니다.",
             formula="RS = { M : M0 →* M }  (발화 0회 이상)")
    rows = [
        ["질문", "도달 marking이 답하는가"],
        ["“토큰 3개가 Up에 몰린 적 있나?”", "없음 — (3,0,1)은 도달 불가"],
        ["“인력이 사라진 적 있나?”", "정상 net: 없음 — #R=1 불변"],
        ["“모델이 멈출 수 있나?”", "활성 전이 0인 marking이 있는지"],
    ]
    tbl(s, 7.25, 1.95, 5.6, rows, col_w=[3.0,2.6], size=11.5, row_h=0.62, bold_col0=True)
    rect(s, 0.55, 4.15, 6.4, 1.85, fill=TINT, round_=0.06)
    tx(s, 0.85, 4.35, 5.9, 0.4, "왜 직접 세는가", size=14.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 4.8, 5.95, 1.1,
       "Mercury는 실행 시 도달 그래프를 자동으로 만듭니다. 그래도 손으로 쓰는 이유는 —\n"
       "설계 의도(가야 할 곳/가선 안 되는 곳)와 비교할 수 있는 눈을 기르는 것입니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "열거 절차는 12장 — 방금 본 marking에서 활성 전이를 전부 시도해 새 marking을 모읍니다")
    note(s, "상태폭발(state explosion) 언급은 45장에서. 오늘 net은 3·6개라 손으로 충분.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "P-불변량", "어떤 발화를 해도 절대 보존되는 법칙")
    def_card(s, 0.55, 1.75, 6.4, 2.1, "P-불변량 (place invariant)",
             "place들의 토큰 수 합이 모든 발화에서 보존되는 식입니다. 입력·출력 arc가 정확히 맞물리면 성립합니다.\n"
             "오늘 net의 두 법칙: 장비는 사라지지 않고, 인력도 사라지지 않습니다.",
             formula="#Up + #Down = 2 ,   #Repairman = 1")
    rows = [
        ["불변량", "뜻", "위반 예"],
        ["#Up + #Down = 2", "장비 2대 보존", "(1,0,1) 도달 — 장비 소실"],
        ["#Repairman = 1", "인력 1명 보존", "#R=0 상태 도달 — 인력 소실"],
        ["(구조)", "두 식을 만족 못 하는 marking은 정상 net에 없음", ""],
    ]
    tbl(s, 7.25, 1.95, 5.6, rows, col_w=[1.9,2.0,1.7], size=11.5, row_h=0.62, bold_col0=True)
    rect(s, 0.55, 4.15, 6.4, 1.85, fill=GTINT, round_=0.06)
    tx(s, 0.85, 4.35, 5.9, 0.4, "불변량의 용도", size=14.5, bold=True, color=GREEN_D)
    tx(s, 0.85, 4.8, 5.95, 1.1,
       "① 실행 전 검증 — arc를 잘못 그리면 불변량이 깨지므로 모델 오류를 즉시 발견\n"
       "② 상태공간 축소 — 법칙을 어기는 marking은 열거할 필요도 없습니다",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "행렬로 증명하는 도구(Structural Analysis)는 21–23장 — 오늘은 발화별 표로 확인(15장)")
    note(s, "'인력 소실'이 오늘 오류 모델의 정확한 병리 — 불변량 #R=1이 깨진 것. 17장에서 실제로 관찰.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "incidence 행렬 C = O − I", "모든 발화의 효과를 한 장의 표로")
    def_card(s, 0.55, 1.75, 6.4, 2.55, "incidence 행렬",
             "전이 하나가 marking에 더하는 순효과의 행렬 — O에서 I를 뺀 것.\n"
             "xᵀC = 0을 만족하는 벡터 x가 P-불변량입니다.\n"
             "계산은 Mercury가 — 오늘은 읽는 법만.",
             formula="C = O − I ,   xᵀC = 0 → x는 불변량")
    tx(s, 0.85, 4.45, 5.1, 0.3, "오늘 net의 C (행: Up·Down·R, 열: Fail·Repair)",
       size=13, bold=True, color=PRIMARY)
    qm(s, 0.85, 4.8, [["-1", "+1"], ["+1", "-1"], ["0", "0"]],
       col_w=0.8, row_h=0.42, size=13)
    tx(s, 4.1, 4.85, 3.0, 1.7,
       "읽는 법\n\n•  Fail열: Up −1, Down +1\n•  Repair열: Up +1, Down −1\n•  R행이 전부 0 — Repair가\n    인력을 소비·생성하지 않음\n    (순효과 0 = 보존)",
       size=12, color=TEXT, leading=1.35)
    tx(s, 7.25, 4.15, 5.6, 1.9,
       "검산 예 — x = (1,1,0)ᵀ:\nFail열 (−1)(1)+(+1)(1) = 0 ✓\nRepair열 (+1)(1)+(−1)(1) = 0 ✓\n→ #Up+#Down 불변. GUI의 Matrix 탭에서\n이 표를 그대로 볼 수 있습니다(22장).",
       size=12.5, color=TEXT, font=F, leading=1.4)
    footer(s, "행렬 곱 계산은 6회차에 정식 — 오늘은 'C가 모든 발화의 순효과 목록'이라는 읽기만")
    note(s, "qm 렌더의 C는 shared2 실제 구조로부터 직접 계산한 값. broken 버전(Repairman 행 0,−1)은 24장에서 대조.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "siphon과 trap — 한 줄 소개", "구조가 저절로 말리는지 보는 눈")
    rect(s, 0.55, 1.8, 6.35, 1.9, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.02, 5.8, 0.4, "siphon (사이펀)", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.5, 5.85, 1.05,
       "한번 비기 시작하면 다시 찰 수 없는 place 묶음입니다.\n발화할수록 토큰이 빠져나가 교착(데드락)으로 이어질 수 있는 구조 신호입니다.",
       size=12.5, color=TEXT, leading=1.3)
    rect(s, 7.15, 1.8, 5.65, 1.9, fill=GTINT, round_=0.05)
    tx(s, 7.45, 2.02, 5.1, 0.4, "trap (트랩)", size=15, bold=True, color=GREEN_D)
    tx(s, 7.45, 2.5, 5.15, 1.05,
       "한번 차면 절대 완전히 비지 않는 place 묶음입니다.\n토큰 순환 구조(오늘 Up↔Down)가 전형적인 trap입니다.",
       size=12.5, color=TEXT, leading=1.3)
    tx(s, 0.55, 4.05, 12.2, 0.4,
       "오늘 net에서 — {Repairman}은 siphon이면서 trap입니다(Repair가 쓴 만큼 돌려줍니다). 오류 모델에서는 돌려주지 않아 siphon이기만 합니다.",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 4.6, 12.2, 1.3,
       "Mercury의 Structural Analysis 창에는 이 검사 결과가 Siphons/Traps 탭으로 들어 있습니다(22장).\n"
       "오늘은 '이런 관점이 있다'는 것만 — 정식 취급은 구조 검증 심화(16회차 오류 진단)에서.\n"
       "이미 배운 불변량이 구조 검증의 주력이고, siphon·trap은 보조 렌즈라고 이해하면 충분합니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "'한 줄 소개' 원칙 — 정의 두 줄과 오늘 net에서의 위치만. 탭 이름 정도만 기억시키고 넘어감.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "'돌아가는데 옳지 않은' 모델", "오늘의 적을 소개합니다")
    rect(s, 0.55, 1.75, 6.0, 2.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.8, 1.95, 5.5, 0.4, "2회차·3회차의 흡수", size=14.5, bold=True, color=PRIMARY)
    tx(s, 0.8, 2.45, 5.55, 1.5,
       "•  흡수 상태 = 들어오기만 하고 나가는 발화가 없는 marking\n•  그때는 '설계된 끝'(경쟁·분기의 종착점)이었습니다\n•  도달 marking을 세면 흡수가 보였습니다",
       size=12.5, color=TEXT, leading=1.4)
    rect(s, 6.8, 1.75, 6.0, 2.3, fill=ATINT, round_=0.05)
    tx(s, 7.05, 1.95, 5.5, 0.4, "오늘의 흡수는 '사고'", size=14.5, bold=True, color=AMBER)
    tx(s, 7.05, 2.45, 5.55, 1.5,
       "•  의도하지 않은 marking (0,2,0) 에서 모든 전이가 죽습니다\n•  문법 검사 통과, 실행 오류 없음, warning 없음\n•  결과만 조용히 달라집니다 — 장기 가용도 0",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.4, 12.2, 0.5,
       "교훈 — “모델은 돌아가지만 결론이 완전히 다를 수 있습니다.” 실행 결과만 믿는 사람은 이 차이를 영영 모릅니다.",
       size=15, bold=True, color=INK)
    tx(s, 0.55, 5.0, 12.2, 1.2,
       "그래서 오늘은 실행 '전'에 쓰는 검증 도구 셋을 배웁니다 — 불변량(7장), 도달 marking 열거(12·17장),\n"
       "Token Game 발화 재현(26–27장). 이 셋이 16회차 '오류 진단'의 기본 장비가 됩니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "B섹션 마무리 — 오늘 회차의 문제의식을 한 장으로 정리. 4회차 47장 티저의 회수이기도 함.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 — 4회차 net 그대로", "새 모델 없음, shared2.mry를 다시 엽니다")
    chip(s, 0.55, 1.62, "모식도")
    _shared_net(s, 0.6, 2.05, 6.2, 4.15, place_d=0.66, size=12)
    rows = [
        ["요소", "설정", "비고"],
        ["place Up·Down·Repairman", "(2, 0, 1)", "4회차와 동일"],
        ["Fail", "Exponential 100h, ISS", "총 고장률 #Up·λ"],
        ["Repair", "Exponential 10h, ISS", "입력 [Down, Repairman]"],
        ["인력 반환 arc", "Repair → Repairman", "오늘의 관전 포인트"],
    ]
    tbl(s, 7.1, 2.05, 5.75, rows, col_w=[2.5,1.9,1.8], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 7.1, 4.75, 5.75, 1.4,
       "marking 표기 — M = ( #Up, #Down, #Repairman )으로 고정.\n"
       "4회차 14장에서 본 대로 정상 net의 marking은 세 종류이고,\n"
       "이번엔 그 주장을 발화 하나하나로 증명합니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "동일 파일 재사용 — '구조 검증은 모델 변경 없이도 할 수 있는 작업'임을 몸으로 보여주는 회차.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "열거 ① — 발화로 넓혀 가기", "빠뜨림 없이, 한 바퀴씩")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["단계", "현재 marking", "활성 전이", "발화 선택", "도달 marking", "판정"],
        ["0", "(2,0,1)", "Fail", "Fail", "(1,1,1)", "신규"],
        ["1", "(1,1,1)", "Fail, Repair", "Fail", "(0,2,1)", "신규"],
        ["2", "(1,1,1)", "Fail, Repair", "Repair", "(2,0,1)", "재방문"],
        ["3", "(0,2,1)", "Repair", "Repair", "(1,1,1)", "재방문"],
        ["—", "(0,2,1)의 다른 활성 전이 없음 → 새 marking이 더 나오지 않음", "", "", "열거 종료", ""],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[0.8,1.9,1.9,1.4,1.9,1.2], size=12, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.15, 7.6, 1.0,
       "절차 — 알려진 marking마다 활성 전이를 '전부' 시도해 새 marking을 목록에 추가합니다.\n"
       "재방문만 나오면 종료. 이 네 발화가 정상 net에서 가능한 전부입니다.",
       size=12.5, color=MUTED, leading=1.35)
    rect(s, 8.45, 5.15, 4.35, 1.15, fill=GTINT, round_=0.05)
    tx(s, 8.7, 5.32, 3.85, 0.85,
       "결과 — 도달 marking 3종.\n활성 전이 0인 marking 없음\n→ 흡수 없음, 모델은 영원히 순환합니다.",
       size=12, bold=True, color=GREEN_D, leading=1.3)
    note(s, "핵심 산출물의 '과정' 표. (1,1,1)에서 갈림길 두 개(Fail·Repair)를 모두 시도하는 것이 빠뜨림 없는 열거의 요령.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "열거 ② — 정상 net의 상태공간", "세 종류가 전부입니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["marking", "#Up", "#Down", "#Repairman", "활성 전이", "상태 뜻"],
        ["(2,0,1)", "2", "0", "1", "Fail", "둘 다 작동"],
        ["(1,1,1)", "1", "1", "1", "Fail, Repair", "한 대 수리 중 + 한 대 작동"],
        ["(0,2,1)", "0", "2", "1", "Repair", "한 대 수리 중 + 한 대 대기"],
    ]
    tbl(s, 0.55, 2.0, 8.6, rows, col_w=[1.3,0.8,0.9,1.3,1.5,2.7], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.75, 8.6, 1.55, fill=ATINT, round_=0.05)
    tx(s, 0.8, 4.95, 8.1, 0.4, "주의 — '수리 중'과 '대기'를 구분하는 상태는 없습니다", size=13.5, bold=True, color=AMBER)
    tx(s, 0.8, 5.4, 8.15, 0.85,
       "(1,1,1)과 (0,2,1) 모두에서 Repair가 활성입니다(수리 진행 중). Repair가 활성인지와 무관하게 marking은\n같은 세 종류 — '활성 여부'는 marking이 아니라 marking에서 할 수 있는 일의 목록입니다.",
       size=12.5, color=TEXT, leading=1.3)
    rect(s, 9.35, 2.0, 3.45, 3.1, fill=TINT, round_=0.05)
    tx(s, 9.6, 2.22, 2.95, 0.4, "불변량 교차 검증", size=13, bold=True, color=PRIMARY)
    tx(s, 9.6, 2.66, 3.0, 2.3,
       "세 marking 모두\n\n#Up + #Down = 2 ✓\n#Repairman = 1 ✓\n\n→ 7장 두 법칙과 모순 없음.\n(1,0,1) 같은 marking은 법칙 위반 —\n애초에 열거에 나올 수 없습니다.",
       size=12, color=TEXT, leading=1.4)
    footer(s, "이 표가 오늘의 첫 번째 핵심 산출물 — 과제 'marking 열거표'의 양식")
    note(s, "집계 모델의 함의 재확인(4회차 14장). 'Repair 활성 ≠ 별도 marking' — 5회차 학생이 가장 자주 혼동하는 지점.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "발화 그래프 — 정상 net", "세 상태가 도는 바퀴")
    chip(s, 0.55, 1.62, "기준값")
    ctmc_chain(s, 0.7, 2.3, 7.4, 3.1,
               states=[("(2,0,1)", 0.08, 0.5, False, True),
                       ("(1,1,1)", 0.5, 0.5, False, False),
                       ("(0,2,1)", 0.92, 0.5, False, False)],
               arcs=[("(2,0,1)", "(1,1,1)", "2λ = 0.02", 0.3),
                     ("(1,1,1)", "(2,0,1)", "μ = 0.1", -0.3),
                     ("(1,1,1)", "(0,2,1)", "λ = 0.01", 0.3),
                     ("(0,2,1)", "(1,1,1)", "μ = 0.1", -0.3)], d=0.85, size=13)
    tx(s, 0.7, 5.45, 7.4, 0.35, "초록 없음 — 이중 원(흡수)이 하나도 없는 강결합 순환",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 8.5, 2.25, 4.3, 3.5, [
        ("나가는 화살표", "모든 상태에 있음 → 어디에도 갇히지 않음"),
        ("확률 흐름", "장기적으로 세 상태에 π = (0.8197, 0.1639, 0.0164) 체류(4회차 18장)"),
        ("6회차 예고", "이 그래프가 곧 CTMC — 화살표 값들이 생성행렬 Q의 재료"),
    ], size=13, gap=11)
    footer(s, "라벨은 4회차 15장 환산표와 동일 — 새 계산 없음")
    note(s, "정상 그래프를 먼저 못 박아 두어야 broken 그래프(18장)의 차이가 선명하게 보임.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "불변량 확인 — 발화별 변화", "두 법칙이 매 발화에서 성립하는지")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["발화", "#Up", "#Down", "#Repairman", "#Up+#Down", "#R"],
        ["Fail", "−1", "+1", "0", "2 → 2 (보존)", "1 → 1"],
        ["Repair", "+1", "−1", "0 (소비 후 즉시 반환)", "2 → 2 (보존)", "1 → 1"],
    ]
    tbl(s, 0.55, 2.0, 8.3, rows, col_w=[1.2,0.9,1.0,2.3,1.7,1.0], size=12.5, row_h=0.6, bold_col0=True)
    bullets(s, 0.62, 3.95, 8.2, 2.3, [
        ("Fail", "Up→Down 이동뿐 — 장비 합 보존, 인력 무관"),
        ("Repair (정상)", "입력 [Down, R] 소비 + 출력 [Up, R] 생성 — 순효과로 인력 제로, 장비는 Down→Up"),
        ("결론", "가능한 두 발화 모두에서 두 법칙 보존 → 불변량 증명(모든 도달 marking은 두 식을 만족)"),
    ], size=13, gap=10)
    rect(s, 9.1, 2.0, 3.7, 3.9, fill=GTINT, round_=0.05)
    tx(s, 9.35, 2.22, 3.2, 0.4, "증명의 논리", size=13.5, bold=True, color=GREEN_D)
    tx(s, 9.35, 2.66, 3.25, 3.1,
       "① 초기 marking (2,0,1)은\n    두 식을 만족\n② 모든 발화가 식을 보존\n③ 열거로 만나는 marking은\n    발화열의 도착점\n\n∴ 도달 marking 전부가\n    두 법칙을 만족\n(수학적 귀납과 같은 구조)",
       size=12, color=TEXT, leading=1.4)
    footer(s, "이 표 하나가 정상 net의 구조 검증 전부 — 실행이 필요 없는 증명입니다")
    note(s, "'실행 없이 증명'이 구조 검증의 미덕이라는 메시지. 23장 GUI 결과가 이 표와 일치함을 확인.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "오류 모델 소개 — 인력 미반환", "shared2_broken: arc 하나가 사라진 net")
    chip(s, 0.55, 1.62, "모식도")
    _shared_net(s, 0.6, 2.05, 6.2, 4.15, broken=True, place_d=0.66, size=12)
    rows = [
        ["", "정상 (4회차)", "broken (오늘)"],
        ["Repair 입력", "[Down, Repairman]", "[Down, Repairman] (동일)"],
        ["Repair 출력", "[Up, Repairman]", "[Up] — 인력 없음!"],
        ["발화 순효과", "Down−1, Up+1, R±0", "Down−1, Up+1, R−1"],
        ["문법 검사", "통과", "통과 (오류 아님)"],
    ]
    tbl(s, 7.1, 2.05, 5.75, rows, col_w=[1.4,2.2,2.5], size=11.5, row_h=0.56, bold_col0=True)
    rect(s, 7.1, 5.05, 5.75, 1.15, fill=ATINT, round_=0.05)
    tx(s, 7.35, 5.22, 5.25, 0.85,
       "실수 시나리오 — arc를 지우고 다시 그리다 출력 쪽만 빠뜨림(4회차 47장).\n인력이 수리마다 한 명씩 '소진'되는 모델이 되었습니다.",
       size=12, color=TEXT, leading=1.3)
    note(s, "빨간 화살표는 없지만 그림에서 Repair→Repairman arc 부재를 눈으로 확인시키기. diff는 28장 코드로.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "열거 — 오류 net의 상태공간", "6종, 그리고 흡수 (0,2,0)")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["marking", "활성 전이", "처음 도달한 경로", "뜻"],
        ["(2,0,1)", "Fail", "초기", "정상과 동일"],
        ["(1,1,1)", "Fail, Repair", "Fail", "정상과 동일"],
        ["(0,2,1)", "Repair", "Fail, Fail", "정상과 동일"],
        ["(2,0,0)", "Fail", "Repair (인력 소진 후 복귀)", "첫 번째 신규 상태"],
        ["(1,1,0)", "Fail", "(2,0,0)에서 Fail", "수리 불가 상태"],
        ["(0,2,0)", "없음 — 흡수!", "(1,1,0)에서 Fail", "모든 전이 사망"],
    ]
    tbl(s, 0.55, 2.0, 8.9, rows, col_w=[1.3,1.5,2.9,2.6], size=11.5, row_h=0.52, bold_col0=True)
    rect(s, 9.65, 2.0, 3.15, 2.85, fill=ATINT, round_=0.05)
    tx(s, 9.9, 2.22, 2.65, 0.4, "무슨 일인가", size=13, bold=True, color=AMBER)
    tx(s, 9.9, 2.66, 2.7, 2.1,
       "Repair 발화마다\n인력이 한 명씩 사라짐\n\n인력은 유한(1명) →\n언젠가 (x,x,0) 상태로\n\n거기서 Fail만 반복하다\n(0,2,0)에서 완전 정지",
       size=12, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.8, 8.9, 1.1,
       "불변량 대조 — #Up+#Down=2는 여전히 보존(장비는 그대로). 깨진 것은 #Repairman=1.\n"
       "불변량 하나가 사라지자 도달 marking이 3→6으로 늘고 흡수가 생겼습니다. 12장 절차를 이 net에 그대로 적용한 결과입니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "이 표가 오늘의 두 번째 핵심 산출물 — 6행 전부를 학생이 직접 채우는 종이 연습으로도 씁니다")
    note(s, "핵심 산출물 2. (2,0,0)을 빠뜨리는 학생 많음 — (1,1,1)에서 Repair를 '먼저' 발화하는 경로를 놓치기 때문.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "발화 그래프 — 오류 net", "순환이 배수구로 바뀝니다")
    chip(s, 0.55, 1.62, "기준값")
    ctmc_chain(s, 0.55, 2.15, 12.25, 3.3,
               states=[("(2,0,1)", 0.06, 0.30, False, True),
                       ("(1,1,1)", 0.38, 0.30, False, False),
                       ("(0,2,1)", 0.72, 0.30, False, False),
                       ("(2,0,0)", 0.38, 0.85, False, False),
                       ("(1,1,0)", 0.66, 0.85, False, False),
                       ("(0,2,0)", 0.92, 0.85, True, False)],
               arcs=[("(2,0,1)", "(1,1,1)", "2λ", 0.24),
                     ("(1,1,1)", "(0,2,1)", "λ", 0.24),
                     ("(1,1,1)", "(2,0,0)", "μ", 0.3),
                     ("(0,2,1)", "(1,1,0)", "μ", 0.3),
                     ("(2,0,0)", "(1,1,0)", "2λ", -0.22),
                     ("(1,1,0)", "(0,2,0)", "λ", -0.22)], d=0.72, size=12)
    tx(s, 0.55, 5.85, 7.8, 0.4, "이중 원 (0,2,0) = 흡수 — 들어오는 화살표만 있고 나가는 발화가 없음",
       size=12.5, bold=True, color=AMBER)
    bullets(s, 8.6, 5.8, 4.2, 1.3, [
        ("정상(14장)과 비교", "복귀 화살표(→위)가 사라지고 아래층으로 흘러감"),
        ("주의", "위 3상태는 정상과 같은 모양 — 초기엔 멀쩡해 보입니다"),
    ], size=12, gap=8)
    footer(s, "라벨: 2λ=0.02, λ=0.01, μ=0.1 — broken net의 실제 전이율")
    note(s, "B→A 복귀가 없음: (1,1,1)의 Repair는 (2,0,0)으로만 감. '위 3상태가 같아 보여서' 발견이 늦어지는 사고.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "예측 문제 — 오류 net의 장기 가용도", "실행 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. shared2_broken을 아주 오래(사실상 무한히) 실행하면 P{#Up>0}는 어떻게 될까요?\n① 0.98 근처로 안정  ② 0으로 수렴  ③ 0과 0.98 사이 어딘가",
       size=19, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.85, 12.2, 1.4, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.07, 11.6, 1.0,
       "힌트 — 18장 그래프에서 (0,2,0)의 나가는 화살표를 보세요. 유한 개의 상태를 도는 모델에서\n흡수 상태에 한 번 들어가면 어떻게 되는가? 그리고 '한 번' 들어갈 확률은 시간이 지나면?",
       size=14, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.65, 12.2, 0.8,
       "답과 실측 곡선은 31–35장에서 확인합니다. 예측 ①②③과 이유를 지금 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답 ② — 흡수 도달 확률이 1이므로 장기 가용도 0. '시간이 지나면 반드시 한 번은 (0,2,0)'이 핵심 논리.")

# ---------- D. 설계·모델 만들기 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "오늘의 설계 로드맵", "만들지 않고 검증합니다 — Evaluate 메뉴 중심")
    steps = [("파일 열기", "shared2.mry (.xml)", 11),
             ("Structural Analysis", "Evaluate 메뉴 → 행렬·불변량", 21),
             ("Invariant 읽기", "P-불변량 두 개 확인", 23),
             ("Token Game", "오류 발화 순서 재현", 26),
             ("CLI 대조 실행", "정상 vs broken", 29)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*2.55
        rect(s, x, 2.3, 2.3, 1.75, fill=GTINT if i == 1 else TINT, round_=0.08)
        badge(s, x+0.93, 2.55, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.15, 2.1, 0.35, t, size=13, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.5, 2.1, 0.55, d, size=10, color=MUTED, align=PP_ALIGN.CENTER, leading=1.1)
        if i < 4:
            arrow(s, x+2.32, 3.2, x+2.54, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.5, 12.2, 0.4,
       "새로 만드는 모델은 없습니다 — 정상 shared2와, 4회차 47장에서 본 broken(28장 코드) 두 개를 검증 도구로 해부합니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.05, 12.2, 0.9,
       "배울 화면은 하나 — Evaluate → SPN Evaluation → Structural Analysis (21–24장).\n"
       "이 메뉴가 도달 그래프 생성 없이 구조만으로 모델을 검사하는 Mercury의 정식 도구입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "회차 성격상 D/E 구분이 느슨함 — '조작'은 Structural Analysis 창 읽기가 전부.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "Structural Analysis 여는 법", "Evaluate 메뉴의 세 번째 관문")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig95_structural_function.png", 0.7, 2.1, 5.6, 3.3)
    tx(s, 0.7, 5.5, 5.6, 0.3, "Structural Analysis 함수 (공식 매뉴얼 Figure 95)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["단계", "조작"],
        ["1", "모델(.xml)을 연다 — 오늘은 shared2"],
        ["2", "메뉴 Evaluate → SPN Evaluation →\n     Structural Analysis"],
        ["3", "분석 완료 → 결과 창이 탭으로 열림"],
    ]
    tbl(s, 6.8, 2.1, 6.05, rows, col_w=[0.8,5.0], size=12.5, row_h=0.66, bold_col0=True)
    tx(s, 6.8, 5.0, 6.05, 1.4,
       "무엇을 주는가 — 도달 그래프를 만들지 않고 구조만으로 증명 가능한 성질\n(불변량·siphon/trap·행렬)을 계산해 줍니다.\n실행 전 검증, 즉 '해석 돌리기 전에 오류 잡기'의 관문입니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "매뉴얼: “allows to prove some properties of a SPN model using invariants and traps techniques”")
    note(s, "CLI 모델(.mry)로도 동일 분석이 개념적으로 대응됨(28장 diff) — 화면은 GUI 기준으로 진행.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "Structural Analysis 창", "일곱 개의 탭 — 오늘 쓸 것 네 개")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig96_structural_window.png", 0.6, 2.05, 7.6, 4.3)
    tx(s, 0.6, 6.42, 7.6, 0.3, "Structural Analysis Window (공식 매뉴얼 Figure 96)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    tabs = [
        ("Matrix O / I", "출력·입력 행렬 — arc를 표로"),
        ("Matrix C", "incidence C = O − I (8장 정의)"),
        ("Matrix H", "inhibitor 행렬 (오늘은 없음)"),
        ("Classification", "전이·상태 분류"),
        ("Invariant Analysis", "P-불변량 목록 — 23장 핵심"),
        ("Siphons/Traps", "9장의 주제 — 한 줄"),
        ("Save to file", "결과 텍스트 저장(기록용)"),
    ]
    y = 2.1
    for t, d in tabs:
        hi = t in ("Matrix C", "Invariant Analysis")
        rect(s, 8.5, y, 4.3, 0.56, fill=GTINT if hi else WHITE, line=LINE, lw=1.0)
        tx(s, 8.7, y+0.07, 1.9, 0.4, t, size=11, bold=True, color=GREEN_D if hi else PRIMARY)
        tx(s, 10.5, y+0.09, 2.3, 0.4, d, size=9.5, color=MUTED, leading=1.05)
        y += 0.63
    note(s, "핵심 캡처 장 — 탭 이름을 영문 그대로 읽고 한국어 설명을 붙이는 관례(계획서 화면 규칙).")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "Invariant 탭 읽기", "불변량이 두 줄로 돌아옵니다")
    chip(s, 0.55, 1.62, "화면")
    rows = [
        ["결과(불변량 벡터 x)", "읽는 법", "15장 검증과"],
        ["x = (1, 1, 0)", "1·#Up + 1·#Down = 보존 → #Up+#Down = 2", "일치"],
        ["x = (0, 0, 1)", "1·#Repairman = 보존 → #R = 1", "일치"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[2.1,3.9,1.2], size=12.5, row_h=0.62, bold_col0=True)
    tx(s, 0.55, 4.0, 7.6, 1.5,
       "벡터 읽기 — 성분은 place 순서(Up, Down, Repairman)의 계수입니다.\n"
       "(1,1,0)은 'Up 한 개 + Down 한 개의 합이 불변'이라는 뜻입니다.\n"
       "손계산(15장 발화별 표)과 GUI 증명이 같은 결론 — 두 경로가 서로를 확인합니다.",
       size=13, color=TEXT, leading=1.4)
    rect(s, 8.4, 2.0, 4.4, 3.0, fill=ATINT, round_=0.05)
    tx(s, 8.65, 2.22, 3.9, 0.4, "broken 모델에서는", size=13.5, bold=True, color=AMBER)
    tx(s, 8.65, 2.66, 3.95, 2.2,
       "같은 탭을 열면 (1,1,0)만 돌아오고\n(0,0,1)은 사라져 있습니다.\n\n#Repairman 불변량이 소실 —\nGUI가 오류를 '실행 전에' 보고하는\n순간입니다. (행렬 근거는 다음 장)",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "Save to file 버튼으로 불변량 결과를 텍스트로 남기면 실행 기록의 '구조 검증' 증빙이 됩니다")
    note(s, "실제 GUI 출력 형식은 버전에 따라 표기 차이 가능 — 벡터의 '뜻'을 읽는 것이 학습 목표라고 안내.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "Matrix C 탭 — 두 모델 나란히", "행렬 한 칸 차이가 불변량을 지웁니다")
    chip(s, 0.55, 1.62, "기준값")
    qm(s, 0.9, 2.35, [["-1", "+1"], ["+1", "-1"], ["0", "0"]],
       col_w=0.85, row_h=0.45, size=14, title="정상 shared2 의 C")
    qm(s, 5.1, 2.35, [["-1", "+1"], ["+1", "-1"], ["0", "-1"]],
       col_w=0.85, row_h=0.45, size=14, title="broken 의 C — Repair 열 R행 = −1")
    rows = [
        ["모델", "C에서의 차이", "불변량", "뜻"],
        ["정상", "R행 = (0, 0)", "(1,1,0), (0,0,1)", "인력 보존"],
        ["broken", "R행 = (0, −1)", "(1,1,0)만", "Repair마다 R −1 → 소진"],
    ]
    tbl(s, 0.55, 4.35, 7.8, rows, col_w=[1.0,1.9,2.0,2.6], size=12, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 6.05, 7.8, 0.5, "행 순서 (Up, Down, Repairman) × 열 (Fail, Repair) — 8장 정의의 C를 GUI 탭에서 확인",
       size=12, color=MUTED)
    tx(s, 8.7, 2.5, 4.1, 3.4,
       "읽는 법\n\n•  두 행렬의 차이는 단 한 칸 —\n    R행 Repair열: 0 → −1\n•  x=(0,0,1) 검산: 정상 1·0 = 0 ✓\n    broken 1·(−1) = −1 ≠ 0 ✗\n\n→ 불변량 소실이 행렬 한 칸으로\n    추적됩니다. 'arc 하나 = 행렬 한 칸'",
       size=12, color=TEXT, leading=1.4)
    note(s, "8장 qm과 동일 행렬 — broken은 Repair 출력에서 R이 빠져 R행이 (0,−1). '한 칸의 차이' 시각화가 이 장의 목적.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "Cx=0 풀기 — 불변량으로 오류 판별", "정상은 두 줄, 오류 모델은 한 줄")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.2, 5.7, [
        ("정상 모델", "x=(1,1,0) → #Up+#Down 보존\nx=(0,0,1) → #Repairman 보존"),
        ("오류 모델", "Repair 행이 [0,-1] → x_Rep=0 강제\n인력 불변량이 사라짐"),
        ("귀결", "인력 토큰 감소 허용 → (0,2,0) 도달\n그곳은 활성 전이 없는 흡수"),
    ], gap=1.15)
    rows = [
        ["불변량", "정상 모델", "오류 모델"],
        ["#Up + #Down = 2", "있음", "있음"],
        ["#Repairman = 1", "있음", "없음 (소실)"],
        ["marking (0,2,0)", "도달 불가", "도달 가능 — 흡수"],
    ]
    tbl(s, 6.6, 2.25, 6.25, rows, col_w=[2.2,1.9,2.2], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 6.6, 4.55, 6.25, 1.0,
       "행렬 한 칸(Repair의 Repairman 출력)이 불변량 하나를 지우고\n도달 상태 하나를 열었습니다 — 구조 해석의 힘.",
       size=13, bold=True, color=INK, leading=1.3)
    tx(s, 0.55, 5.85, 12.2, 0.7,
       "이제 이 '불가능해진 보존'을 눈으로 확인합니다 — Token Game에서 세 번의 발화로 (0,2,0)에 도달해 봅니다(26장).",
       size=13.5, color=MUTED, leading=1.3)
    note(s, "Cx=0 풀이는 가이드: 정상의 해 두 줄 제시하고 broken에서 x_Rep=0이 강제되는 논리만 손으로. 5회차 제출물 '불변량으로 반례 잡기'의 완성 장.")

