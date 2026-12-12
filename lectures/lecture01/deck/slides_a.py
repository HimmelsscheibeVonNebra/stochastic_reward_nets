# -*- coding: utf-8 -*-
"""1회차 슬라이드 1–30번(B: SRN 개념 섹션 6–10장 포함)."""
import math, os
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from deck_lib import *

_DECK = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(_DECK, "figs")
REPO = os.path.dirname(os.path.dirname(os.path.dirname(_DECK)))   # 저장소 루트
FIGSRN = os.path.join(REPO, "src", "srn_model", "mercury", "recovery_srn.png")

UP = [(1,0.99053038),(2,0.982047172),(5,0.961540912),(10,0.939351948),
      (20,0.919163968),(50,0.909462481),(100,0.909092477),(200,0.909091003)]
DOWN = [(1,0.094696233),(2,0.179528351),(5,0.384591053),(10,0.606480812),
        (20,0.808360788),(50,0.905375708),(100,0.909075775),(200,0.909090912)]

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    # 오른쪽 모티프: 어두운 배경 위 밝은 스트로크의 네트
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    draw_pn(s, 7.7, 2.05, s=0.84, up=1, down=0,
            c_place=LIGHT, c_bar=RGBColor(0x3E,0x5A,0x72), c_hl=LGREEN,
            c_txt=WHITE, c_tok=LGREEN)
    # 모티프용으로 선/채우기 색을 밝게 덧칠하진 않고, 라이브러리 기본(페트롤/그린) 사용 — 다크 위에서 대비 확인됨
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 1회차",
       size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 1.85, 6.6, 2.1, "첫 Petri net:\n장비 한 대를\nMercury로 모델링", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.8,
       "장비 한 대의 작동·고장 상태를 place와 transition으로 그리고,\n초기 토큰을 넣어 Token Game으로 움직임을 확인합니다.",
       size=14.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "첫 회차. 도구 설치는 사전 완료 가정. 오늘 목표는 '그림 하나로 장비 상태 표현하기'와 Mercury 편집 화면 익히기.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 55장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“장비 한 대가 작동하다 고장 나고,\n수리되어 다시 작동하는 일을\n그림 하나로 표현할 수 있을까?”",
       size=27, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.85, 6.9, 2.4, [
        ("오늘의 산출물 ①", "완성 모델 — place 2개, timed transition 2개, arc 4개, 초기 토큰 1개"),
        ("오늘의 산출물 ②", "Token Game으로 검증한 발화 순서와 marking 표"),
        ("오늘의 산출물 ③", "실제 Mercury 실행 결과 — 작동 시작과 고장 시작의 비교"),
    ], size=15.5, gap=12)
    draw_pn(s, 7.9, 2.0, s=0.82, up=1, down=0, names=True)
    tx(s, 7.9, 4.95, 5.0, 0.3, "오늘 완성할 모델의 전부입니다", size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "질문을 먼저 던지고 5장에서 완성형을 보여준다. '그림 하나' = Petri net.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 5개 중 오늘 다루는 것")
    goals = [
        ("SRN의 계보와 보상", "Petri net → SPN → SRN이 각각 무엇을 더하는지 설명한다"),
        ("상태·사건을 그림으로", "장비의 작동/고장을 place, transition, arc, marking으로 표현한다"),
        ("발화 규칙 적용", "활성화 조건을 확인하고 발화 전후 marking 변화를 추적한다"),
        ("Mercury 기본 조작", "SPN View·SPN Toolbar·Place Properties에서 모델을 만든다"),
        ("Token Game 검증", "발화 순서와 marking을 대응시키고 토큰 합 보존(항상 1)을 확인한다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제 1의 “상태·이벤트 표”와 “실행 기록”은 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 1(B섹션)은 과정 학습목표 2·3의 첫 인상, 2·3은 목표 1번, 5는 5번(검증)에 해당. 손계산은 CTMC 전이율 환산 전 단계까지만.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "없는 것부터 새로 배웁니다")
    cols = [
        ("이미 아는 것", PRIMARY, TINT, [
            ("확률변수·지수분포", "평균 하나로 결정되는 분포 — 오늘은 평균값만 씁니다"),
            ("조건부 확률 기초", "사건이 일어날 조건을 읽는 눈"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("SRN·보상", "과정 이름의 뜻 — 이어지는 6–10장에서 설명"),
            ("Petri net", "상태와 사건을 그리는 표기법 — 7장에서 바로 시작"),
            ("Mercury 6.2", "모델을 그리고 해석하는 도구 — 29장부터 직접 조작"),
            ("marking·발화(firing)", "토큰의 위치와 그 이동 규칙"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("CTMC·생성행렬", "6회차에 배웁니다"),
            ("행렬 연산·시뮬레이션", "각각 6회차·12회차부터"),
        ]),
    ]
    xw = [(0.55, 3.95), (4.75, 4.35), (9.3, 3.5)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=16, bold=True, color=c)
        bullets(s, x+0.25, 2.55, w-0.45, 3.5, items, size=13.5, gap=10, dot=c)
    note(s, "지수분포의 수식은 오늘 필요 없음. '평균 100시간'이라는 값만 사용.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델 미리 보기", "오늘 만들 모델의 전체 모습")
    chip(s, 0.55, 1.62, "모식도")
    draw_pn(s, 0.85, 2.3, s=1.0, up=1, down=0,
            note_up="초기 토큰 1개", note_down="초기 토큰 0개")
    rows = [
        ["구성요소", "이름", "값/의미", "개수"],
        ["place", "Up / Down", "작동 중 / 고장·수리 중", "2"],
        ["timed transition", "Fail / Repair", "평균 지연 100h / 10h (지수분포)", "2"],
        ["arc", "Up→Fail→Down 등", "화살표 4개, multiplicity 1", "4"],
        ["초기 marking", "M0 = (1, 0)", "장비가 작동 상태에서 시작", "토큰 1"],
    ]
    tbl(s, 7.35, 1.95, 5.5, rows, col_w=[2.1,2.0,3.4,0.9], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.85, 6.15, 5.4, 0.6,
       "장비 토큰 1개가 Up과 Down 사이를 계속 오갑니다.\n#Up + #Down = 1 이 항상 성립합니다.",
       size=13, color=MUTED, leading=1.2)
    note(s, "이 그림 하나가 오늘의 전부. 20장부터 이 그림을 단계적으로 만든다.")

# ---------- B. SRN이란 무엇인가 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "왜 확률로 시스템을 말하는가", "SRN의 출발점 — 때는 예측할 수 없지만 셀 수는 있습니다")
    rect(s, 0.55, 1.75, 6.35, 2.05, fill=TINT, round_=0.05)
    tx(s, 0.85, 1.96, 5.8, 0.95,
       "“이 장비가 지금부터 10시간 뒤에도\n작동하고 있을 확률은 얼마일까?”",
       size=19, bold=True, color=INK, leading=1.3)
    tx(s, 0.85, 2.98, 5.85, 0.62,
       "고장 시점을 미리 아는 방법은 없습니다. 그런데 같은 장비를 충분히 오래 관찰하면\n숫자로 셀 수 있는 규칙이 나옵니다.",
       size=12.5, color=MUTED, leading=1.3)
    obs = [("평균 작동시간", "100 h", "고장이 나기까지", PRIMARY),
           ("평균 수리시간", "10 h", "고장에서 복구까지", ACCENT)]
    for i, (t, v, d, c) in enumerate(obs):
        x = 7.15 + i*2.9
        rect(s, x, 1.75, 2.75, 2.05, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
        tx(s, x+0.22, 2.0, 2.3, 0.35, t, size=13, bold=True, color=MUTED)
        tx(s, x+0.22, 2.38, 2.3, 0.6, v, size=29, bold=True, color=c, font=F)
        tx(s, x+0.22, 3.18, 2.35, 0.35, d, size=11.5, color=MUTED)
    rect(s, 0.55, 4.15, 12.25, 1.6, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.35, 8.0, 0.4, "모델(model) = 질문에 필요한 것만 남긴 단순화", size=14.5, bold=True, color=PRIMARY)
    keep = [("상태", "작동 중 / 고장·수리 중 — 둘 중 하나"),
            ("사건", "Fail(고장 발생) / Repair(수리 완료)"),
            ("불확실한 시간", "언제 일어나나? → 확률(평균 100h·10h)로")]
    for i, (t, d) in enumerate(keep):
        x = 0.85 + i*4.0
        tx(s, x, 4.9, 1.5, 0.35, t, size=13, bold=True, color=INK)
        tx(s, x, 5.25, 3.8, 0.45, d, size=11.5, color=MUTED, leading=1.2)
    tx(s, 0.55, 6.1, 12.2, 0.7,
       "5장에서 미리 본 그림이 정확히 이 세 가지를 담은 모델입니다 — 상태(Up·Down), 사건(Fail·Repair), 시간(평균 100h·10h).\n이 수업 전체가 하나의 질문, “그림으로 확률을 계산할 수 있는가?”에 대한 답 만들기입니다.",
       size=13, color=TEXT, leading=1.3)
    footer(s, "확률적 모델링 = 불확실성을 버리지 않고 숫자로 넣는 것. 그 계산을 가능하게 하는 그림 표기가 다음 장의 Petri net입니다.")
    note(s, "관측 데이터가 평균 두 개로 요약되는 과정(타임스탬프→평균)은 5회차 보정 실습의 주제. 오늘은 '평균 100h·10h가 주어졌다'에서 시작.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "Petri net이란", "1962년에 나온, 상태와 사건을 그리는 표기법")
    chip(s, 0.55, 1.62, "모식도")
    tx(s, 0.55, 2.1, 6.2, 0.75,
       "Carl Adam Petri의 1962년 박사논문에서 시작된 표기법으로,\n통신 프로토콜·제어·업무 흐름의 검증에 널리 쓰입니다.",
       size=13, color=MUTED, leading=1.3)
    ideas = [("상태 = 토큰이 어디에 있는가", "place의 점유 여부로 “지금 어떤 상황인가”를 말합니다"),
             ("사건 = 토큰을 어디로 옮기는가", "transition의 발화로 “무슨 일이 일어나는가”를 말합니다")]
    for i, (t, d) in enumerate(ideas):
        y = 3.1 + i*1.15
        rect(s, 0.55, y, 6.2, 1.0, fill=TINT if i == 0 else GTINT, round_=0.06)
        tx(s, 0.82, y+0.15, 5.7, 0.4, t, size=15, bold=True, color=INK)
        tx(s, 0.82, y+0.55, 5.7, 0.4, d, size=12, color=MUTED)
    draw_pn(s, 7.55, 2.35, s=0.92, up=1, down=0, names=True)
    tx(s, 7.2, 5.2, 5.6, 0.55, "장비 한 대 모델 = Petri net\n상태 2개(Up·Down) · 사건 2개(Fail·Repair)",
       size=12, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
    why = [("구조가 눈에 보인다", "조건과 사건의 연결을 그림 하나로 점검"),
           ("규칙이 단순하다", "컴퓨터가 그대로 실행 — Token Game(42장)"),
           ("검증할 수 있다", "토큰 보존·도달 상태 같은 구조 검사(18장)")]
    for i, (t, d) in enumerate(why):
        x = 0.55 + i*4.15
        rect(s, x, 5.9, 3.95, 0.95, fill=WHITE, line=LINE, lw=1.1, round_=0.06)
        tx(s, x+0.2, 6.02, 3.6, 0.35, t, size=12.5, bold=True, color=PRIMARY)
        tx(s, x+0.2, 6.38, 3.65, 0.4, d, size=10.5, color=MUTED)
    footer(s, "Petri net = 상태(place)와 사건(transition)을 토큰(token)의 이동 규칙으로 연결한 그래프 표기법")
    note(s, "'그래프 표기법'은 '점과 화살표로 적는 약속' 정도로 풀어 말한다. 42장=Token Game 시작, 18장=토큰 보존 검증.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "Petri net에서 SRN까지", "구조에 시간을 더하고, 보상을 더합니다")
    cards = [
        ("Petri net", "1962", "무엇이 가능한가",
         "상태·사건의 구조와\n발화 순서를 표현", "예 — Token Game으로\n순서 확인(오늘)", TINT, PRIMARY),
        ("SPN", "1980년대", "언제, 어느 확률로",
         "timed transition에\n지수분포 시간을 부여", "예 — 100h 뒤 작동 확률\n계산(6회차 CTMC)", GTINT, ACCENT),
        ("SRN", "1990년대", "그래서 품질 지표는",
         "marking마다 보상(점수)을\n대응시켜 지표를 정의", "예 — 평균 작동 대수\nE{#Up}(8회차)", ATINT, AMBER),
    ]
    for i, (nm, era, q, d, ex, tint, c) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 1.8, 3.8, 2.95, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.0, 2.4, 0.45, nm, size=19, bold=True, color=c)
        tx(s, x+2.45, 2.14, 1.1, 0.3, era, size=11, color=MUTED, align=PP_ALIGN.RIGHT)
        tx(s, x+0.25, 2.52, 3.4, 0.4, "“" + q + "”", size=14, bold=True, color=INK)
        tx(s, x+0.25, 3.0, 3.4, 0.75, d, size=12, color=TEXT, leading=1.25)
        tx(s, x+0.25, 3.9, 3.45, 0.7, ex, size=11, color=MUTED, leading=1.25, font=F)
        if i < 2:
            arrow(s, x+3.85, 3.25, x+4.15, 3.25, color=MUTED, w=2.2)
    rect(s, 0.55, 5.05, 12.25, 1.2, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.2, 8.0, 0.35, "오늘의 위치 — 세 단계를 골고루 밟습니다", size=13, bold=True, color=PRIMARY)
    tx(s, 0.85, 5.58, 11.7, 0.6,
       "구조 만들기는 11–19장, 시간 입력(delay 100/10)은 14장, 지표 미리보기 P{#Up=1}는 49장에서 이미 실행합니다.\n“SPN을 만들어 SRN의 지표를 읽는다”가 오늘의 한 줄 요약입니다.",
       size=12, color=MUTED, leading=1.3)
    footer(s, "과정 이름의 뜻 — SRN(확률적 보상망, Stochastic Reward Net)을 Mercury 6.2로 만들고 해석하는 실습")
    note(s, "SPN은 Molloy(1982) 등, SRN은 Ciardo·Muppala·Trivedi(1993) 등의 계보. 연도·인명은 '어떤 질문이 더해졌는지' 이해용 부가 정보로만 전달. Mercury 매뉴얼은 SPN이라 부르지만 P{·}·E{·} 지표까지 갖추면 SRN 범주다.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "보상(reward) — SRN의 R", "marking에 점수를 매기면 확률이 지표가 됩니다")
    tx(s, 0.55, 2.1, 6.15, 0.85,
       "각 marking M에 점수 r(M)를 대응시키면 “지금 얼마나 좋은 상태인가”를\n모델에 물을 수 있습니다. 이 점수를 보상(reward)이라고 합니다.",
       size=13.5, color=TEXT, leading=1.35)
    rows = [
        ["marking", "뜻", "보상 예  r(M) = #Up"],
        ["M0 = (1, 0)", "작동 중", "1"],
        ["M1 = (0, 1)", "고장·수리 중", "0"],
    ]
    tbl(s, 0.55, 3.15, 6.15, rows, col_w=[1.85, 1.7, 2.6], size=13, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 4.95, 6.15, 0.85,
       "점수를 붙이면 확률 질문이 품질 질문으로 바뀝니다 —\n“작동 marking에 있을 확률”, “평균 작동 대수”처럼요.",
       size=13, color=MUTED, leading=1.3)
    mets = [
        ("P{#Up=1}", "작동 marking에 있을 확률 — 오늘 49장부터 계산해 읽습니다", PRIMARY),
        ("E{#Up}", "기대 보상 = 평균 작동 대수 — Metric 지표식으로 직접 씁니다(8회차)", ACCENT),
        ("가용도·SLA", "장기 작동 비율, 기한 내 복구확률 — 모두 보상으로 정의되는 지표입니다", AMBER),
    ]
    for i, (nm, d, c) in enumerate(mets):
        y = 2.1 + i*1.18
        rect(s, 7.05, y, 5.75, 1.0, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
        tx(s, 7.3, y+0.13, 2.2, 0.4, nm, size=15.5, bold=True, color=c, font=F)
        tx(s, 7.3, y+0.55, 5.3, 0.42, d, size=11.5, color=MUTED, leading=1.2)
    rect(s, 7.05, 5.72, 5.75, 0.95, fill=ATINT, round_=0.05)
    tx(s, 7.3, 5.87, 5.3, 0.65,
       "Mercury Metric Properties — 지표식 입력란에 P{…}, E{…}를 직접\n적습니다. 오늘 CLI 모델에 이미 들어 있습니다(49장).",
       size=11.5, color=TEXT, leading=1.25)
    footer(s, "보상 = 확률 모델과 품질 질문을 잇는 다리. 연구 사례의 SLA 복구 지표(I-COA)도 보상의 적분으로 정의됩니다")
    note(s, "오늘 실행하는 P{#Up=1}을 '작동 확률'로만 읽지 말고 '지시 보상이 붙은 marking의 확률'이라는 관점을 이 장에서 심는다. E{#Up}는 8회차, 가용도는 7회차에 정식 등장.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "이 과정이 가는 곳", "오늘 만든 두 개의 원이 자라는 모양")
    road = [
        ("1–5회차", "Petri net 기초", "장비·공유 자원·구조 검증 — 오늘이 그 첫 걸음"),
        ("6–9회차", "CTMC와 보상", "확률 계산·정상상태·설계 비교"),
        ("10–14회차", "과도해석·시뮬레이션", "시간에 따른 지표, 신뢰구간, 분포 선택"),
        ("15–16회차", "대기열·민감도", "용량 설계와 오류 진단"),
        ("17–18회차", "종합 설계", "빈 모델에서 설계 답까지 스스로 완성"),
    ]
    for i, (rng, t, d) in enumerate(road):
        y = 1.85 + i*1.03
        badge(s, 0.55, y+0.08, i+1, fill=PRIMARY, size=13, d=0.36)
        tx(s, 1.15, y+0.02, 1.55, 0.35, rng, size=12, bold=True, color=MUTED, font=F)
        tx(s, 2.75, y-0.02, 4.2, 0.4, t, size=15, bold=True, color=INK)
        tx(s, 1.15, y+0.42, 5.8, 0.45, d, size=11.5, color=MUTED)
    px, py, iw, ih = img_h(s, FIGSRN, 7.3, 1.95, 5.5, 3.5)
    tx(s, 7.3, 5.7, 5.5, 0.85,
       "실제 연구에서 만든 SRN — 엣지 장애 복구 모델의 흐름도입니다.\n같은 재료(place·transition·arc·token)로 만들었습니다.\n과정이 끝나면 이 그림을 읽을 수 있습니다.",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.3)
    footer(s, "그림 출처 — 패키지 내 연구 자산 src/srn_model/mercury/recovery_srn.png (Mercury 모델 재구성 도식)")
    note(s, "로드맵은 slide_making_plan의 18회 구성. 오늘 모델이 2–4회차(경쟁·분기·자원)와 6·7·10회차(CTMC·과도)의 기준 모델로 계속 재사용된다는 점을 강조.")

# ---------- C. Petri net 기초 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "Petri net의 재료 4가지")
    chip(s, 0.55, 1.62, "모식도")
    # 왼쪽: 재료별 미니 그림
    y0 = 2.25
    labels = [("place", "상태를 담는 그릇 (원)"), ("transition", "사건·변화 (사각 막대)"),
              ("arc", "방향 있는 화살표"), ("token", "그릇에 담기는 점 (marking)")]
    for i, (nm, d) in enumerate(labels):
        y = y0 + i*1.12
        tx(s, 0.6, y+0.06, 1.7, 0.4, nm, size=15, bold=True, color=PRIMARY, font=F)
        tx(s, 0.6, y+0.42, 2.5, 0.4, d, size=12, color=MUTED)
        gx = 3.35
        if i == 0:
            circle(s, gx+0.4, y+0.35, 0.7)
        elif i == 1:
            rect(s, gx+0.22, y+0.0, 0.32, 0.7, fill=PRIM_D)
        elif i == 2:
            arrow(s, gx, y+0.35, gx+0.95, y+0.35)
        else:
            circle(s, gx+0.4, y+0.35, 0.3, fill=INK, line=None)
    # 오른쪽: 조합 예
    tx(s, 4.85, 2.15, 3.0, 0.35, "조합하면", size=13, color=MUTED)
    draw_pn(s, 8.0, 2.6, s=0.9, up=1, down=0, names=True)
    rows = [
        ["재료", "오늘 모델에서"],
        ["place", "Up(작동), Down(고장)"],
        ["transition", "Fail(고장 발생), Repair(수리 완료)"],
        ["arc", "Up→Fail→Down, Down→Repair→Up"],
        ["token", "장비 1개 = 점 1개"],
    ]
    tbl(s, 4.85, 3.4, 3.0+0.0, rows, col_w=[1.2,2.6], size=11.5, row_h=0.42, bold_col0=True)
    footer(s, "Petri net = 상태(place)와 사건(transition)을 토큰(token)의 이동으로 표현하는 그래프 표기법")
    note(s, "네 재료 이름을 이 장에서 확정. 이후 회차 내내 같은 어휘를 쓴다.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "발화(firing) 규칙", "transition이 켜지고 토큰이 움직이는 규칙")
    chip(s, 0.55, 1.62, "모식도")
    steps = [
        ("활성화 확인", "입력 place의 토큰 수 ≥ arc의 multiplicity(기본 1)이면 transition이 활성(enabled)"),
        ("발화", "활성된 transition을 발화하면 입력 place에서 토큰을 소비하고 출력 place에 토큰을 생성"),
        ("새 marking", "토큰 위치가 바뀐 상태가 새 marking — 다시 1번부터"),
    ]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*4.35
        rect(s, x, 1.95, 4.0, 1.5, fill=TINT, round_=0.06)
        badge(s, x+0.22, 2.15, i+1, fill=PRIMARY, size=13, d=0.36)
        tx(s, x+0.7, 2.12, 3.1, 0.4, t, size=15.5, bold=True, color=INK)
        tx(s, x+0.24, 2.62, 3.55, 0.8, d, size=12, color=MUTED, leading=1.15)
    # before → after 미니 예
    tx(s, 0.55, 3.85, 4.0, 0.3, "예 — Fail이 활성인 경우", size=13, bold=True, color=PRIMARY)
    draw_pn(s, 0.6, 4.3, s=0.62, up=1, down=0, hl="Fail", names=True)
    tx(s, 4.35, 5.45, 0.7, 0.4, "발화 →", size=14, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    draw_pn(s, 5.15, 4.3, s=0.62, up=0, down=1, hl="Repair", names=True)
    tx(s, 9.35, 4.25, 3.5, 2.2,
       "활성 조건 확인\n\n•  Fail 입력 place = Up\n    #Up = 1 ≥ 1 → 활성\n•  Repair 입력 place = Down\n    #Down = 0 < 1 → 비활성\n•  Fail 발화 후에는 반대",
       size=12.5, color=TEXT, leading=1.25)
    note(s, "발화 = firing. Mercury Token Game에서 활성 전이가 초록으로 보이는 것이 이 규칙의 시각화.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "실습 대상 시스템 정의", "장비 한 대 — 상태·사건·파라미터")
    rect(s, 0.55, 1.8, 4.3, 3.3, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "시스템", size=15, bold=True, color=PRIMARY)
    rect(s, 1.5, 2.6, 2.4, 1.1, fill=WHITE, line=PRIMARY, lw=1.5)
    tx(s, 1.5, 2.85, 2.4, 0.5, "장비 1대", size=17, bold=True, color=INK, align=PP_ALIGN.CENTER)
    tx(s, 0.85, 3.95, 3.7, 1.0,
       "쓰다 보면 고장이 나고,\n수리하면 다시 씁니다.\n수리 인력은 항상 즉시 available하다고 가정합니다.",
       size=12.5, color=MUTED, leading=1.25)
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["상태", "작동 (Up)", "장비가 서비스 중", "—"],
        ["상태", "고장 (Down)", "고장 나서 수리 중", "—"],
        ["사건", "Fail", "작동 중 고장 발생", "평균 100h마다"],
        ["사건", "Repair", "수리 완료·복귀", "평균 10h마다"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[0.9,1.7,2.9,1.7], size=13, row_h=0.5, bold_col0=True)
    tx(s, 5.3, 4.85, 7.4, 0.9,
       "수치의 의미 — 평균 작동시간 100시간은 “잘 작동하다 고장까지 평균 100시간 걸린다”,\n평균 수리시간 10시간은 “수리를 시작부터 끝까지 평균 10시간 걸린다”는 뜻입니다.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "이 표가 곧 모델 명세입니다. 20–24장에서 이 표를 그림으로 옮깁니다.")
    note(s, "4회차에 수리 인력 제약이 들어가고, 9회차에 인력 수 비교. 오늘은 인력 무한 가정.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "timed transition과 시간", "Mercury는 '평균 지연(Delay)'을 입력받습니다")
    cards = [
        ("Fail", "Delay = 100", "시간 단위 h", "고장까지 평균 대기 100시간 — 지수분포", PRIM_D),
        ("Repair", "Delay = 10", "시간 단위 h", "수리 완료까지 평균 10시간 — 지수분포", PRIMARY),
    ]
    for i, (nm, d1, u, d2, c) in enumerate(cards):
        x = 0.55 + i*4.3
        rect(s, x, 1.85, 3.95, 2.15, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
        tx(s, x+0.3, 2.1, 3.3, 0.45, nm, size=18, bold=True, color=c)
        tx(s, x+0.3, 2.6, 3.3, 0.55, d1 + "   " + u, size=20, bold=True, color=ACCENT, font=F)
        tx(s, x+0.3, 3.25, 3.4, 0.65, d2, size=12.5, color=MUTED, leading=1.2)
    rect(s, 9.0, 1.85, 3.8, 2.15, fill=ATINT, round_=0.05)
    tx(s, 9.25, 2.1, 3.3, 0.4, "다음 회차 예고", size=13, bold=True, color=AMBER)
    tx(s, 9.25, 2.55, 3.35, 1.3,
       "전이율(rate) = 1/평균\nFail 0.01/h, Repair 0.1/h로 환산해\n경쟁 관계를 계산합니다.",
       size=12.5, color=TEXT, leading=1.3)
    tx(s, 0.55, 4.5, 12.2, 0.4, "왜 지수분포인가 — 메모리리스 성질 덕분에 모델 전체를 마르코프 연쇄로 풀 수 있습니다(6회차).",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 5.0, 12.2, 0.8,
       "Mercury의 Timed Transition Properties 창에서 Probability Distribution = Exponential, Delay에 평균을 입력합니다.\n단위를 맞추려면 프로젝트 전체에서 하나의 시간 단위(오늘은 h)를 유지해야 합니다.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "Mercury 매뉴얼: “the exponential distribution requires only the mean delay”")
    note(s, "Delay는 평균시간이고 rate는 그 역수(SYLLABUS 수학 정의 참조). 오늘은 delay만 쓰고 rate 환산은 2회차.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "marking 표기법", "모델의 현재 상태를 숫자 한 쌍으로 씁니다")
    chip(s, 0.55, 1.62, "모식도")
    tx(s, 0.62, 2.15, 6.0, 0.5, "M = (#Up, #Down)", size=24, bold=True, color=INK, font=F)
    draw_pn(s, 0.9, 3.0, s=0.78, up=1, down=0, names=True)
    tx(s, 5.6, 3.55, 1.6, 0.4, "vs", size=16, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    draw_pn(s, 7.3, 3.0, s=0.78, up=0, down=1, names=True)
    tx(s, 0.9, 5.75, 5.3, 0.4, "M0 = (1, 0)  작동 시작", size=15, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 7.3, 5.75, 5.3, 0.4, "M1 = (0, 1)  고장 시작", size=15, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 6.35, 12.2, 0.5,
       "marking = 모든 place의 토큰 수를 나열한 것. 모델이 커져도 같은 방식으로 씁니다(예: 4회차 #Up+#Down=2).",
       size=13, color=MUTED)
    note(s, "marking 개념은 이후 모든 회차의 기초. (1,0)/(0,1) 표기를 칠판에도 병기.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "손계산 ① — Fail 발화", "Mercury를 켜기 전에 종이로 예측합니다")
    chip(s, 0.55, 1.62, "기준값")
    draw_pn(s, 0.7, 2.1, s=0.6, up=1, down=0, names=True, hl="Fail")
    tx(s, 4.42, 3.0, 0.9, 0.4, "발화 →", size=14, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    draw_pn(s, 5.4, 2.1, s=0.6, up=0, down=1, names=True, hl="Repair")
    tx(s, 0.7, 4.35, 3.63, 0.3, "발화 전  M0=(1,0)", size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 5.4, 4.35, 3.63, 0.3, "발화 후  M1=(0,1)", size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    steps = [
        ("1. 활성 조건", "Fail의 입력 place = Up,\n필요 토큰 1개"),
        ("2. 현재 값", "#Up = 1 ≥ 1\n→ Fail 활성 (o)"),
        ("3. 소비·생성", "Up에서 1개 소비\nDown에 1개 생성"),
        ("4. 결과", "M0 = (1,0)\n→ M1 = (0,1)"),
    ]
    y = 2.1
    for t, d in steps:
        tx(s, 9.5, y, 3.3, 0.3, t, size=13, bold=True, color=PRIMARY)
        tx(s, 9.5, y+0.3, 3.3, 0.62, d, size=12, color=TEXT, font=F, leading=1.15)
        y += 1.02
    rect(s, 0.55, 5.15, 8.5, 1.15, fill=TINT, round_=0.05)
    tx(s, 0.8, 5.38, 8.0, 0.7,
       "검산 — 토큰 합: 발화 전 1+0 = 1, 발화 후 0+1 = 1.\n장비 수는 변하지 않습니다.",
       size=13.5, bold=True, color=INK, leading=1.25)
    note(s, "네 단계 절차를 17장에서도 똑같이 반복. 이 절차 자체가 Token Game에서 눈으로 보게 될 것.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "손계산 ② — Repair 발화", "같은 절차, 반대 방향")
    chip(s, 0.55, 1.62, "기준값")
    draw_pn(s, 0.7, 2.1, s=0.6, up=0, down=1, names=True, hl="Repair")
    tx(s, 4.42, 3.0, 0.9, 0.4, "발화 →", size=14, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    draw_pn(s, 5.4, 2.1, s=0.6, up=1, down=0, names=True, hl="Fail")
    tx(s, 0.7, 4.35, 3.63, 0.3, "발화 전  M1=(0,1)", size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 5.4, 4.35, 3.63, 0.3, "발화 후  M0=(1,0)", size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    steps = [
        ("1. 활성 조건", "Repair의 입력 place = Down,\n필요 토큰 1개"),
        ("2. 현재 값", "#Down = 1 ≥ 1\n→ Repair 활성 (o)"),
        ("3. 소비·생성", "Down에서 1개 소비\nUp에 1개 생성"),
        ("4. 결과", "M1 = (0,1)\n→ M0 = (1,0)"),
    ]
    y = 2.1
    for t, d in steps:
        tx(s, 9.5, y, 3.3, 0.3, t, size=13, bold=True, color=PRIMARY)
        tx(s, 9.5, y+0.3, 3.3, 0.62, d, size=12, color=TEXT, font=F, leading=1.15)
        y += 1.02
    rect(s, 0.55, 5.15, 8.5, 1.35, fill=GTINT, round_=0.05)
    tx(s, 0.8, 5.35, 8.0, 1.0,
       "결론 — 도달 가능한 marking은 M0=(1,0), M1=(0,1) 두 개뿐입니다.\n상태가 2개뿐인 아주 작은 시스템이므로 6·7회차에는 손으로도 다 풀 수 있습니다.",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "두 marking만 존재 = 상태공간의 크기 2. CTMC 유도(6회차)의 재료가 여기서 확보됨.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "토큰 보존", "모든 발화에서 #Up + #Down = 1")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["발화", "#Up 변화", "#Down 변화", "#Up+#Down"],
        ["Fail", "−1", "+1", "1 → 1  (보존)"],
        ["Repair", "+1", "−1", "1 → 1  (보존)"],
    ]
    tbl(s, 0.55, 1.95, 6.2, rows, col_w=[1.4,1.4,1.4,2.0], size=13.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 3.9, 6.1, 1.2,
       "왜 중요한가\n\n•  토큰 = 장비 1개. 발화는 장비를 만들거나 없애는 사건이 아니라 상태 이동입니다.\n•  합이 2가 되는 marking(장비 2대)이나 0이 되는 marking(장비 소실)은 이 모델에 도달할 수 없습니다.",
       size=13.5, color=TEXT, leading=1.35)
    rect(s, 7.1, 1.95, 5.7, 2.6, fill=ATINT, round_=0.05)
    tx(s, 7.35, 2.2, 5.2, 0.4, "5회차 예고 — 불변량(P-invariant)", size=13.5, bold=True, color=AMBER)
    tx(s, 7.35, 2.7, 5.2, 1.7,
       "#Up + #Down = 1 같은 보존 법칙을 행렬(incidence matrix)로\n증명하는 도구가 Mercury의 Structural Analysis입니다.\n오늘은 표로 확인하는 것으로 충분합니다.",
       size=12.5, color=TEXT, leading=1.3)
    tx(s, 7.1, 4.8, 5.7, 0.6, "Token Game에서 매 발화 뒤 이 합을 세어 보는 습관이\n모델 오류를 가장 빨리 잡는 방법입니다.",
       size=12.5, color=MUTED, leading=1.25)
    note(s, "보존 확인은 계획서 1회차 결과 열의 핵심('장비 토큰 합이 항상 1'). 46장 표에서 재확인.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 연습 — 발화 사이클 전체", "빈칸을 채우며 발화 순서를 손으로 따라갑니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["단계", "활성 전이", "발화 후 marking", "#Up+#Down"],
        ["0 (시작)", "—", "(1, 0)", "1"],
        ["1", "Fail", "(0, 1)", "1"],
        ["2", "Repair", "(1, 0)", "1"],
        ["3", "Fail", "□", "□"],
        ["4", "□", "□", "□"],
    ]
    tbl(s, 0.55, 1.95, 6.6, rows, col_w=[1.2,1.7,2.2,1.3], size=13.5, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.0, 6.5, 0.75,
       "정답 — 3단계: (0,1)/1, 4단계: Repair → (1,0)/1.\n발화는 Fail과 Repair가 번갈아 일어날 수밖에 없습니다.",
       size=12.5, color=MUTED, leading=1.25)
    rect(s, 7.5, 1.95, 5.3, 3.4, fill=WHITE, line=LINE, lw=1.2, round_=0.04)
    tx(s, 7.75, 2.2, 4.8, 0.4, "강의 중 발화 — 질문 2개", size=14, bold=True, color=PRIMARY)
    tx(s, 7.75, 2.7, 4.8, 2.4,
       "질문 1 — M0=(1,0)에서 발화할 수 있는 전이는 몇 개인가?\n\n질문 2 — Fail을 두 번 연속으로 발화시킬 수 있는가?\n\n(답은 43장에서 Mercury 화면으로 확인합니다)",
       size=13.5, color=TEXT, leading=1.4)
    note(s, "질문 답: 1개(Fail만 활성) / 불가(첫 발화 후 Up이 비어 활성 조건 미충족). 학생 발표 후 넘어감.")

# ---------- D. 설계 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "Mercury에서 만들 순서를 미리 정합니다")
    steps = [("place 배치", "Up, Down 원 2개", 32),
             ("속성·marking", "이름과 초기 토큰", 33),
             ("transition 배치", "Fail, Repair 막대 2개", 35),
             ("속성·delay", "Exponential 100/10", 36),
             ("arc 연결·저장", "화살표 4개, .xml 저장", 38)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*2.55
        c = rect(s, x, 2.3, 2.3, 1.75, fill=TINT if i < 5 else WHITE, round_=0.08)
        badge(s, x+0.93, 2.55, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.15, 2.1, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.5, 2.1, 0.5, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.1)
        if i < 4:
            arrow(s, x+2.32, 3.2, x+2.54, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.5, 12.2, 0.4,
       "순서를 지키는 이유 — arc는 양 끝 요소가 있어야 그릴 수 있고, marking·delay는 요소를 만든 뒤에 입력합니다.",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 5.05, 12.2, 0.8,
       "왼쪽 번호 = 이 덱의 해당 슬라이드. 강의실에서는 이 5단계를 따라가며 같은 자리에서 함께 클릭합니다.\n학생은 빈 모델에서 출발하고, 완성 모델은 40장(상태 점검)에서 전체 확인합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "E섹션(29-40장)이 이 로드맵의 실행. 각 단계 시작 슬라이드 번호를 칠판에 적어둔다.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "place 설계", "상태의 그릇 — 이름과 역할 확정")
    rows = [
        ["place", "뜻", "토큰 1개의 의미", "초기값(작동 시작)"],
        ["Up", "장비가 정상 작동 중", "장비 1대가 작동하고 있다", "1"],
        ["Down", "고장 나서 수리 중", "장비 1대가 수리를 기다리고/받고 있다", "0"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[0.9,2.1,3.0,1.6], size=13, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.6, 7.4, 1.8, [
        ("이름 규칙", "Mercury는 알파벳으로 시작하는 영숫자·밑줄만 허용 — Up, Down 모두 규칙 준수"),
        ("place는 '조건'", "점유 여부로 상태를 나타냅니다. #Up=1은 '작동 조건이 성립'의 뜻"),
        ("이름은 회차 전체에서 고정", "2회차부터 이 모델을 계속 확장하므로 처음부터 일관되게"),
    ], size=13.5, gap=10)
    draw_pn(s, 8.6, 2.3, s=0.62, up=1, down=0, names=True)
    tx(s, 8.35, 4.7, 4.6, 0.7, "오늘의 두 place만 그리면 됩니다.\n(장비 수 = 토큰 수, 4회차에 토큰 2개)",
       size=12.5, color=MUTED, leading=1.25, align=PP_ALIGN.CENTER)
    note(s, "이름 규칙 위반 시 Mercury가 오류를 냄(매뉴얼: 알파벳 시작, 영숫자+밑줄).")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "transition 설계", "사건의 종류 — 오늘은 timed만 씁니다")
    rows = [
        ["전이", "종류", "입력 → 출력", "Delay", "뜻"],
        ["Fail", "timed (지수)", "Up → Down", "100 h", "고장 발생"],
        ["Repair", "timed (지수)", "Down → Up", "10 h", "수리 완료"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.0,1.4,1.6,0.9,1.6], size=13, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.4, 7.9, 1.7, fill=ATINT, round_=0.05)
    tx(s, 0.8, 4.62, 7.4, 0.35, "timed vs immediate — 오늘은 여기까지만", size=13.5, bold=True, color=AMBER)
    tx(s, 0.8, 5.05, 7.4, 0.95,
       "timed transition: 발화까지 시간이 걸리는 사건(오늘의 Fail·Repair).\nimmediate transition: 시간 0에 즉시 발화하는 사건 — 분기·정책 표현에 쓰며 3회차에 도입합니다.",
       size=12.5, color=TEXT, leading=1.3)
    draw_pn(s, 8.9, 2.15, s=0.66, up=1, down=0, names=True)
    tx(s, 8.6, 4.65, 4.5, 0.6, "빈 사각형(막대) = timed.\n색이 채워진 얇은 막대 = immediate(3회차).",
       size=12.5, color=MUTED, leading=1.25, align=PP_ALIGN.CENTER)
    note(s, "Mercury 그림 관례: timed는 빈 사각형, immediate는 채워진 막대. 매뉴얼 Figure 40 참조.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "arc 설계", "화살표 4개 — 방향이 모델의 뜻을 결정합니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["arc", "방향", "역할"],
        ["arc 1", "Up → Fail", "Fail의 입력 — #Up≥1이면 Fail 활성"],
        ["arc 2", "Fail → Down", "Fail의 출력 — 발화 시 Down에 토큰 생성"],
        ["arc 3", "Down → Repair", "Repair의 입력 — #Down≥1이면 Repair 활성"],
        ["arc 4", "Repair → Up", "Repair의 출력 — 발화 시 Up에 토큰 생성"],
    ]
    tbl(s, 0.55, 2.0, 6.4, rows, col_w=[0.8,1.7,3.6], size=12.5, row_h=0.5, bold_col0=True)
    rect(s, 0.55, 4.9, 6.4, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.8, 5.1, 5.9, 1.0,
       "방향을 반대로 그리면 — 'Fail → Up'이 되면 고장이 장비를 만들어내는 모델이 됩니다.\n활성 조건이나 보존이 깨지는지 Token Game으로 바로 잡을 수 있습니다(27장).",
       size=12.5, color=TEXT, leading=1.3)
    draw_pn(s, 7.6, 2.1, s=0.92, up=1, down=0, names=True)
    tx(s, 7.6, 5.5, 5.4, 0.4, "multiplicity는 모두 1 (기본값)", size=13, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "입력 arc/출력 arc 용어 확정. multiplicity>1 예는 4회차(수리 인력).")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "파라미터 확정", "이 표 하나가 Mercury 입력값의 전부입니다")
    rows = [
        ["항목", "값", "Mercury 입력 위치", "단위"],
        ["place Up 초기 marking", "1", "Place Properties → Marking", "개"],
        ["place Down 초기 marking", "0", "Place Properties → Marking", "개"],
        ["Fail 분포·Delay", "Exponential, 100", "Timed Transition Properties", "h"],
        ["Repair 분포·Delay", "Exponential, 10", "Timed Transition Properties", "h"],
        ["arc multiplicity", "1 (기본)", "Arc Properties", "개"],
        ["Fail·Repair Server Type", "SSS (기본)", "Timed Transition Properties", "—"],
    ]
    tbl(s, 0.55, 1.95, 9.0, rows, col_w=[2.6,1.9,3.4,0.8], size=12.5, row_h=0.5, bold_col0=True)
    rect(s, 9.85, 1.95, 2.95, 3.55, fill=TINT, round_=0.05)
    tx(s, 10.1, 2.2, 2.5, 0.4, "단위 규칙", size=13.5, bold=True, color=PRIMARY)
    tx(s, 10.1, 2.65, 2.5, 2.7,
       "이 수업의 시간 단위는 h(시간).\n\nMercury는 단위를 물어보지 않으므로, 모든 Delay를 같은 단위로 적는 것이 규칙.\n\n초를 요구하는 설정(예: GUI 기본 100)에도 h 기준 값을 그대로 씁니다.",
       size=12, color=TEXT, leading=1.28)
    footer(s, "강사용 검산 기준(계획서): 평균 작동 100h·수리 10h → 장기 작동 확률 0.909091 — 52–53장에서 실제 실행값과 대조합니다.")
    note(s, "계획서의 시간 단위 규칙 반영. 초 환산(360,000s/36,000s)은 병기하지 않아도 되는 CLI 관행과 h 원칙을 설명.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "두 개의 초기 marking", "같은 모델, 다른 시작점 — 오늘의 비교 실험")
    chip(s, 0.55, 1.62, "모식도")
    draw_pn(s, 0.9, 2.15, s=0.8, up=1, down=0, names=True)
    tx(s, 0.9, 5.0, 5.3, 0.4, "모델 A — 작동 시작  M0=(1,0)", size=14.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    draw_pn(s, 7.3, 2.15, s=0.8, up=0, down=1, names=True)
    tx(s, 7.3, 5.0, 5.3, 0.4, "모델 B — 고장 시작  M1=(0,1)", size=14.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 5.7, 12.2, 0.9,
       "구조·Delay는 완전히 같고 초기 토큰의 위치만 다릅니다.\n질문 — 시간이 무한히 흐르면 두 모델의 '작동해 있는 비율'은 같아질까요, 다를까요?\n예측을 적어두고 50–52장의 실제 실행 결과와 비교합니다.",
       size=13.5, color=TEXT, leading=1.35)
    note(s, "정답: 같아진다(0.909091로 수렴). 학생 예측을 받아 적어두고 F섹션에서 회수.")

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "종이 검산", "Mercury로 그리기 전, 표로 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "입력(소비)", "출력(생성)", "소비 = 생성?", "토큰 합"],
        ["Fail", "Up 1개", "Down 1개", "1 = 1  o", "1 → 1"],
        ["Repair", "Down 1개", "Up 1개", "1 = 1  o", "1 → 1"],
    ]
    tbl(s, 0.55, 2.0, 6.7, rows, col_w=[1.1,1.5,1.5,1.5,1.3], size=13, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 4.15, 6.6, 2.2, [
        ("상태공간 점검", "도달 가능 marking = {(1,0), (0,1)} — 예상 밖의 상태 없음"),
        ("활성성 점검", "어느 marking에서도 활성 전이가 1개 존재 — 모델이 멈추지 않음"),
        ("준비 완료", "이제 Mercury에서 똑같이 만들 차례 (29장~)"),
    ], size=13.5, gap=10)
    rect(s, 7.5, 2.0, 5.3, 3.1, fill=GTINT, round_=0.05)
    tx(s, 7.75, 2.25, 4.8, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.75, 2.75, 4.8, 2.2,
       "[v] place 2개 이름·의미 확정\n[v] transition 2개 timed·delay 확정\n[v] arc 4개 방향 확정\n[v] 초기 marking 2벌 확정\n[v] 토큰 보존·상태공간 확인",
       size=13, color=TEXT, font=F, leading=1.5)
    note(s, "여기까지 20분. 여기서부터 실습 조작(핸즈온).")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "흔한 실수 3가지", "증상을 알면 Token Game에서 바로 보입니다")
    mistakes = [
        ("arc 방향 반대", "Fail → Up으로 연결",
         "고장이 장비를 '만들어내는' 모델. Token Game에서 Fail 발화 후 Up에 토큰이 생기는지 확인"),
        ("초기 marking 누락", "두 place 모두 0",
         "어떤 전이도 활성화되지 않음(활성 조건 #토큰≥1 미충족). Token Game에 초록 전이가 없으면 의심"),
        ("이름 규칙 위반", "1Up, my place 등",
         "Mercury가 이름을 거부(알파벳 시작·영숫자·밑줄만). 공백도 안 됩니다"),
    ]
    for i, (t, sym, d) in enumerate(mistakes):
        y = 1.85 + i*1.55
        rect(s, 0.55, y, 12.25, 1.35, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, 0.8, y+0.22, i+1, fill=AMBER, size=14, d=0.38)
        tx(s, 1.35, y+0.18, 2.6, 0.4, t, size=15.5, bold=True, color=INK)
        tx(s, 1.35, y+0.62, 2.7, 0.5, sym, size=12, color=AMBER, font=F)
        tx(s, 4.3, y+0.22, 8.2, 0.95, d, size=13, color=MUTED, leading=1.25)
    footer(s, "실수는 실패가 아니라 검증 재료 — 16회차 '오류 진단' 회차의 기초가 되는 눈입니다.")
    note(s, "실수 2의 증상(초록 없음)은 28장 예측 문제와 직결. 43장에서 답 공개.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "예측 문제 — 빈 모델의 Token Game", "Mercury 화면을 보기 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.2,
       "Q. Up과 Down의 초기 marking을 모두 0으로 둔 채 Token Game을 켜면\n어떤 전이가 초록색으로 켜질까요? 모델은 그 뒤 어떻게 될까요?",
       size=20, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.9, 12.2, 1.5, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.15, 11.6, 1.0,
       "힌트 — 활성 조건으로 되짚어 보세요.\n•  Fail 활성 조건: #Up ≥ 1    •  Repair 활성 조건: #Down ≥ 1",
       size=14.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.75, 12.2, 0.8,
       "정답은 43장의 Mercury 화면에서 함께 확인합니다. 이제부터는 실제 Mercury 화면으로 이동합니다.",
       size=13.5, color=MUTED)
    note(s, "정답: 어느 전이도 활성화되지 않음(초록 없음). 발화를 한 번도 할 수 없어 marking 변화 자체가 없음.")

# ---------- E. Mercury 모델 만들기 ----------
def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "E", "Mercury 시작과 프로젝트 생성", "어디를 여는가 — 실행부터 New까지")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig11_menu_file.png", 0.7, 2.1, 4.6, 3.4)
    tx(s, 0.7, 5.7, 4.6, 0.3, "Mercury 6.2 · File 메뉴 (공식 매뉴얼 Figure 11)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["단계", "조작", "설명"],
        ["실행", "Mercury6.2.jar 더블클릭\n(동봉 Java 8 사용)", "패키지의 실행기가 Java 8을 자동 탐지"],
        ["새 프로젝트", "File → New   (Ctrl+N)", "모든 뷰가 빈 상태로 초기화"],
        ["저장", "File → Save   (Ctrl+S)", "Mercury 프로젝트 = .xml 파일 1개"],
        ["열기", "File → Open   (Ctrl+O)", "다음 회차에 이어서 작업할 때"],
    ]
    tbl(s, 5.75, 2.1, 7.1, rows, col_w=[1.3,2.4,3.4], size=12.5, row_h=0.72, bold_col0=True)
    tx(s, 5.75, 5.6, 7.1, 0.75,
       "무엇을 넣는가 — 오늘은 새 프로젝트를 만들어 single_machine.xml로 저장합니다.\n저장 위치는 강의 실습 폴더(예: mercury-srn/work/)로 통일합니다.",
       size=12.5, color=MUTED, leading=1.3)
    footer(s, "화면 이미지 출처: 동봉 Mercury 6.2 공식 매뉴얼(Manual_Mercury_6_2.pdf)")
    note(s, "동봉 환경: tools/extracted/environment/Mercury6.2.jar + java8. Intel맥/Windows는 --java 지정.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "E", "SPN View의 구조", "화면 전체에서 위치를 먼저 봅니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig06_spn_view.png", 0.6, 2.0, 7.5, 4.3)
    tx(s, 0.6, 6.4, 7.5, 0.3, "Mercury 6.2 SPN View (공식 매뉴얼 Figure 6)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    zones = [
        ("① 뷰 탭", "상단에서 SPN 탭 선택 — RBD·FT·CTMC 등 다른 뷰가 있습니다"),
        ("② SPN Toolbar", "place·transition·Token Game 버튼이 있는 도구모음 (31장)"),
        ("③ drawing area", "중앙 캔버스 — 요소를 클릭해 배치하고 그림을 그립니다"),
        ("④ 구성요소 목록", "왼쪽 패널에 모델의 place·transition 목록이 쌓입니다"),
    ]
    y = 2.1
    for t, d in zones:
        tx(s, 8.55, y, 4.3, 0.35, t, size=14.5, bold=True, color=PRIMARY)
        tx(s, 8.55, y+0.38, 4.35, 0.75, d, size=12, color=MUTED, leading=1.2)
        y += 1.12
    footer(s, "매뉴얼 Figure 6의 예시 모델은 강의용 모델이 아닙니다 — 화면 구조 설명용입니다.")
    note(s, "①-④는 다음 장들에서 반복 참조하는 영역 이름. 특히 ④는 더블클릭으로도 속성창이 열린다는 점 언급(매뉴얼).")
