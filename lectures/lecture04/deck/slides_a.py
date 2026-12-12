# -*- coding: utf-8 -*-
"""4회차 슬라이드 1–26번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GREEN_D = RGBColor(0x14, 0x6A, 0x3A)

def _shared_net(s, x, y, w, h, up=2, down=0, rm=1, labels=True, place_d=0.6, size=11,
                c_txt=None, c_place=None, c_tok=None):
    """장비 2대·수리 인력 1명 net의 표준 배치(회차 전체 공용).
    Repairman은 ry 0.80 — 라벨이 원 아래(다이어그램 밑)로 나와 arc·캡션과 겹치지 않게."""
    return pn_model(s, x, y, w, h,
        places=[("Up", 0.15, 0.38, up), ("Down", 0.85, 0.38, down), ("Repairman", 0.50, 0.80, rm)],
        transitions=[("Fail", 0.35, 0.08, "timed", "Fail" if labels else None),
                     ("Repair", 0.65, 0.70, "timed", "Repair" if labels else None)],
        arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
              ("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
              ("Repairman", "Repair", "io", None), ("Repair", "Repairman", "io", None)],
        place_d=place_d, size=size, c_txt=c_txt, c_place=c_place, c_tok=c_tok)

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    rect(s, 7.05, 1.5, 5.85, 4.85, fill=RGBColor(0x16, 0x28, 0x3C), round_=0.04)
    _shared_net(s, 7.2, 1.65, 5.55, 4.55, labels=False, place_d=0.58, size=10,
                c_txt=WHITE, c_place=LIGHT, c_tok=LGREEN)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 4회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "공유 자원과\n동시성", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.85,
       "장비 두 대가 고장 나면 각자 멈추지만, 수리 인력은 한 명입니다.\n자원을 토큰으로 표현하고 '한 번에 한 건'의 동시성 제한을 모델링합니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "1회차 '인력은 항상 즉시 available하다'는 가정을 오늘 폐기. 표지 그림의 Repairman 토큰 1개가 그 가정의 대체.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 52장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“고장은 장비마다 따로 일어나는데 수리 인력은 한 명이라면,\n두 번째 고장 장비는 어디서 기다리게 될까?\n그리고 가용도는 얼마나 될까?”",
       size=24, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.95, 6.9, 2.4, [
        ("오늘의 산출물 ①", "공유 수리 모델 shared2 — 장비 2(Up tokens=2) · 인력 1(Repairman tokens=1)"),
        ("오늘의 산출물 ②", "정상상태 손계산 M/M/1//2 — π = (0.819672, 0.163934, 0.016393)"),
        ("오늘의 산출물 ③", "실측 대조 — 가용도 0.983607 · 평균 작동 1.803279대"),
        ("곁들이 ②", "inhibitor arc·guard expression — 분기에 조건 다는 법(별도 예제)"),
    ], size=15, gap=10)
    _shared_net(s, 7.9, 2.1, 5.1, 4.1)
    tx(s, 7.9, 6.05, 5.1, 0.3, "오늘 완성할 모델의 전부입니다", size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "'어디서 기다리나'의 답은 Down place의 두 번째 토큰 — Token Game(28–29장)에서 눈으로 확인.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("자원을 토큰으로", "수리 인력 1명·장비 대수를 place의 토큰 수로 표현한다"),
        ("multiplicity의 역할", "arc가 소비·생성하는 토큰 수를 읽고 자원 예약·반환을 적는다"),
        ("InfiniteServer", "활성도만큼 전이율이 배가되는 발화 의미를 설명한다"),
        ("동시성 제한", "인력 토큰으로 '한 번에 한 건 수리'를 구현하고 Token Game으로 확인한다"),
        ("inhibitor·guard 입문", "상태 의존 분기의 두 도구를 별도 예제로 만나본다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 '자원 모델 명세표'는 오늘 12장 정의 표가 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 5는 입문(별도 예제) — 본격 실습은 15회차(대기열 guard). 9회차가 인력 수 비교로 이어짐.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "3회차까지에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("앞회차에서 가져온 것", PRIMARY, TINT, [
            ("marking 표기", "1회차 (1,0) — 오늘은 (#Up,#Down,#Repairman) 3원소"),
            ("rate = 1/delay", "2회차 — 100h→0.01, 10h→0.1 h⁻¹"),
            ("immediate 분기", "3회차 weight·priority — inhibitor 예제에서 재사용"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("자원 토큰", "인력 1명 = 점 1개 — 6장"),
            ("InfiniteServer", "활성도만큼 rate 배가 — 8장"),
            ("동시성 제한", "한 번에 한 건 — 9장"),
            ("inhibitor arc·guard", "조건부 발화 — 10·11장"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("생성행렬 Q", "6회차 — 오늘은 상태 비율 손계산만"),
            ("시뮬레이션", "12회차 — 수치해석만 씁니다"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=13, gap=10, dot=c)
    note(s, "1회차 13장 '수리 인력은 항상 즉시 available 가정' 문장을 다시 보여주면 좋은 복습 포인트.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델 미리 보기", "오늘 만들 모델의 전체 모습")
    chip(s, 0.55, 1.62, "모식도")
    _shared_net(s, 0.6, 2.15, 6.3, 4.1, place_d=0.68, size=12)
    tx(s, 0.6, 6.2, 6.3, 0.6,
       "Up의 토큰 2개 = 장비 2대, Repairman의 토큰 1개 = 인력 1명.\n인력은 수리를 시작할 때 쓰이고, 끝나면 제자리로 돌아옵니다.",
       size=13, color=MUTED, leading=1.25)
    rows = [
        ["구성요소", "이름", "값/의미", "개수"],
        ["place", "Up / Down / Repairman", "작동 / 고장·수리중 / 인력 대기", "3"],
        ["timed transition", "Fail / Repair", "평균 100h / 10h, InfiniteServer", "2"],
        ["arc", "Up→Fail→Down\nDown→Repair→Up\nRepairman 왕복 2 (io)", "장비 순환 + 인력 예약·반환", "6"],
        ["초기 marking", "(2, 0, 1)", "장비 2대 작동, 인력 대기", "토큰 3"],
    ]
    tbl(s, 7.1, 1.95, 5.75, rows, col_w=[1.8,2.5,2.5,0.7], size=11, row_h=0.62, bold_col0=True)
    tx(s, 7.1, 5.35, 5.75, 0.6, "1회차 모델과 구조가 같고, 토큰 수와 Server Type만 다릅니다.",
       size=13, bold=True, color=INK)
    note(s, "'1회차 + 토큰 2 + 인력 place'라는 프레임 강조 — 새 개념은 자원 토큰 하나뿐이라는 안심 포인트.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "자원을 토큰으로", "'인원이 몇 명 available한가'를 그림에 넣기")
    def_card(s, 0.55, 1.75, 6.4, 2.7, "자원 토큰 (resource as tokens)",
             "사람·기계·라이선스 같은 한정 자원을 place의 토큰으로 표현합니다.\n"
             "토큰 수 = 사용 가능한 단위 수. 전이가 토큰을 가져가면 '점유', 돌려주면 '해제'입니다.",
             formula="Repairman 토큰 1개 = 수리 인력 1명")
    rows = [
        ["현실의 자원", "place", "토큰 1개의 의미", "오늘 값"],
        ["수리 인력", "Repairman", "기사 1명이 available", "1"],
        ["장비", "Up / Down", "장비 1대가 작동 / 고장", "2 (Up)"],
        ["(예) 서버 풀", "Free", "가동 가능한 서버 1대", "— (9회차)"],
    ]
    tbl(s, 7.25, 1.95, 5.6, rows, col_w=[1.5,1.5,2.0,1.1], size=11.5, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.6, 6.4, 1.8, fill=GTINT, round_=0.06)
    tx(s, 0.85, 4.8, 5.9, 0.4, "1회차 가정의 폐기", size=14.5, bold=True, color=GREEN_D)
    tx(s, 0.85, 5.25, 5.95, 1.05,
       "1회차는 '수리 인력이 항상 즉시 available'이라고 가정했습니다.\n"
       "오늘부터 인력을 place에 넣어 경합(contention)을 모델에 담습니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "토큰 = 자원 단위 — 모델의 모든 '갯수 제한'은 결국 토큰과 multiplicity로 표현됩니다")
    note(s, "'점유/해제' 어휘 확정. 9회차 인력 2명 = tokens=2로 같은 그림 재사용 예고.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "multiplicity", "arc가 소비·생성하는 토큰 수")
    def_card(s, 0.55, 1.75, 6.4, 2.7, "multiplicity (다중도)",
             "arc에 적힌 숫자로, 입력 arc는 발화에 필요한(소비할) 토큰 수, 출력 arc는 발화 시 생성할 토큰 수를 정합니다.\n"
             "기본값은 1 — 오늘 모델의 모든 arc도 1이지만, 인력 arc는 '같은 1'이 전혀 다른 역할을 합니다.",
             formula="입력 arc m개 → #입력place ≥ m 이어야 활성")
    rows = [
        ["arc", "multiplicity", "발화 시 효과"],
        ["Up → Fail", "1", "Up 1개 소비 (장비 1대 고장)"],
        ["Down → Repair", "1", "Down 1개 소비 (그 고장 수리 완료)"],
        ["Repairman → Repair", "1", "인력 1명 점유 — 수리 시작"],
        ["Repair → Repairman", "1", "인력 1명 반환 — 수리 종료"],
    ]
    tbl(s, 7.25, 1.95, 5.6, rows, col_w=[2.0,1.2,2.4], size=11.5, row_h=0.52, bold_col0=True)
    rect(s, 0.55, 4.6, 6.4, 1.85, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.8, 5.9, 0.35, "확인하는 곳", size=13.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 5.2, 5.95, 1.1,
       "툴바 [Show/Hide Arcs Labels]로 arc 위 숫자를 켜고 끌 수 있습니다(1회차에서 소개한 버튼).\n"
       "오늘은 모두 1이므로 라벨이 비어 보이는 것이 정상입니다. 2 이상 예는 15회차 용량 제한에서 등장합니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "Mercury 매뉴얼: multiplicity = “the number of tokens required … or generated …”")
    note(s, "inhibitor arc의 multiplicity는 '그 토큰 수 이상이면 금지'라는 별도 뜻 — 10장에서 구분.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "Server Type — InfiniteServer", "활성도만큼 전이율이 배가됩니다")
    def_card(s, 0.55, 1.75, 6.4, 2.8, "SSS vs ISS (Server Type)",
             "timed 전이의 발화 의미를 정하는 설정입니다.\n"
             "SSS(단일 서버): 여러 번 활성되어도 동시에 한 번씩만 진행.\n"
             "ISS(무한 서버): 입력 토큰이 허용하는 만큼(활성도) 동시 진행 — 전이율이 활성도에 비례해 배가됩니다.",
             formula="ISS에서 총 전이율 = 활성도 × (1/delay)")
    rows = [
        ["상황", "활성도", "총 전이율", "오늘 모델"],
        ["장비 2대 작동", "#Up = 2", "2 × 0.01 = 0.02 h⁻¹", "Fail (ISS)"],
        ["장비 1대 작동", "#Up = 1", "1 × 0.01 = 0.01 h⁻¹", "Fail (ISS)"],
        ["고장 1건 + 인력 1", 1, "1 × 0.1 = 0.1 h⁻¹", "Repair (ISS)"],
        ["고장 2건 + 인력 1", "min(2,1) = 1", "1 × 0.1 = 0.1 h⁻¹", "Repair (ISS)"],
    ]
    tbl(s, 7.25, 1.95, 5.6, rows, col_w=[1.9,1.2,1.7,1.3], size=11, row_h=0.54, bold_col0=True)
    rect(s, 0.55, 4.7, 6.4, 1.7, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.9, 5.9, 0.4, "왜 ISS인가 — 집계 모델의 정직함", size=13.5, bold=True, color=AMBER)
    tx(s, 0.85, 5.35, 5.95, 0.95,
       "Up 하나에 장비를 몰아 넣었으므로 '작동 대수'만큼 고장 기회가 생기는 것을\n전이 스스로 반영해야 합니다. ISS가 그 역할을 합니다(계획서 4회차 요구).",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "Repair의 활성도는 min(#Down, #Repairman) — 인력이 동시 수리의 상한을 만듭니다(9장)")
    note(s, "SSS로 두면 2대 작동 중에도 고장률 0.01 — 집계 오류. 활성도 개념은 매뉴얼 'enabling degree = degree of parallelism'.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "동시성 제한", "인력 토큰이 만드는 '한 번에 한 건'")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.7, 2.15, 5.6, 3.5,
             places=[("Down", 0.5, 0.15, 2), ("Up", 0.08, 0.55, 0), ("Repairman", 0.5, 0.80, 1)],
             transitions=[("Repair", 0.5, 0.58, "timed", "Repair")],
             arcs=[("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
                   ("Repairman", "Repair", "io", None), ("Repair", "Repairman", "io", None)],
             place_d=0.6, size=11)
    tx(s, 0.7, 5.65, 5.6, 0.4, "Down에 고장 2건이 쌓여 있어도 — 활성도는 min(2,1) = 1",
       size=12.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
    bullets(s, 6.7, 2.05, 6.1, 3.6, [
        ("수리 시작 조건", "입력이 [Down, Repairman] — 고장 토큰과 인력 토큰이 '함께' 필요"),
        ("한 번에 한 건", "인력 토큰 1개가 Repair에 묶여 있는 동안 두 번째 수리는 시작 불가"),
        ("수리 종료", "Repair 발화 → Up에 장비 토큰 생성과 동시에 Repairman으로 인력 반환"),
        ("기다리는 곳", "두 번째 고장 장비는 Down place의 토큰으로 대기 — 별도 queue place 불필요"),
    ], size=13.5, gap=11)
    footer(s, "상호배제(mutual exclusion)를 arc 하나 조합으로 만든 것 — 프로그래밍의 락(lock)과 같은 역할")
    note(s, "'Down이 곧 대기열'이라는 집계 설계. 고장 건별 구분 place는 14장 marking 표에서 다시 짚음.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "inhibitor arc", "토큰이 '있으면' 금지 — 조건을 거꾸로 다는 arc")
    def_card(s, 0.55, 1.75, 6.4, 2.45, "inhibitor arc (억제 arc)",
             "place에서 transition으로만 그릴 수 있는 특수 arc입니다. 대상 place의 토큰이 multiplicity 이상이면\n"
             "그 전이는 활성화되지 않습니다. 화살표 끝에 빈 작은 원을 그립니다.",
             formula="#Block ≥ 1  →  GoA 발화 금지")
    pn_model(s, 7.3, 1.95, 5.5, 3.3,
             places=[("Choice", 0.05, 0.5, 1), ("Block", 0.30, 0.12, 1),
                     ("A", 0.95, 0.15, 0), ("B", 0.95, 0.85, 0)],
             transitions=[("GoA", 0.62, 0.15, "imm", "GoA"), ("GoB", 0.62, 0.85, "imm", "GoB")],
             arcs=[("Choice", "GoA", "io", None), ("GoA", "A", "io", None),
                   ("Choice", "GoB", "io", None), ("GoB", "B", "io", None),
                   ("Block", "GoA", "inh", None)],
             place_d=0.56, size=10.5)
    tx(s, 7.3, 5.1, 5.5, 0.4, "점선 끝 작은 원 = inhibitor (예: Block→GoA)",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 0.55, 4.35, 6.4, 2.2, [
        ("방향 제한", "place → transition 한 방향뿐 (transition에서 place로는 못 그음)"),
        ("토큰 소비 없음", "금지 여부만 판정 — 발화해도 Block 토큰은 그대로"),
        ("3회차와의 관계", "weight는 비율, priority는 순위, inhibitor는 조건 — 분기 제어의 세 번째 도구"),
    ], size=13, gap=10)
    footer(s, "툴바 14번 [Default/Inhibitor Arc Mode]로 전환해 그립니다 — 실습은 30장, 실행은 37–38장")
    note(s, "3회차 43장 스펙트럼의 네 번째 칸 회수. '있으면 금지'는 부정 조건 — 긍정 조건은 guard(다음 장).")

def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "B", "guard expression", "불린 조건을 전이에 다는 다른 방법")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig45_guard_float_error.png", 0.6, 2.05, 3.7, 2.5)
    tx(s, 0.6, 4.62, 3.7, 0.3, "가드에 부동소수 리터럴을 쓴 오류 (매뉴얼 Figure 45)",
       size=10, color=MUTED, align=PP_ALIGN.CENTER)
    img_h(s, f"{FIG}/fig46_guard_float_solution.png", 4.6, 2.05, 3.7, 2.5)
    tx(s, 4.6, 4.62, 3.7, 0.3, "Definition X를 만들어 참조하는 해법 (Figure 46)",
       size=10, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 8.7, 2.1, 4.1, 4.0, [
        ("정의", "참(true)일 때만 활성·발화를 허용하는 불린 식"),
        ("marking 조건 예", "#Up > 0, #Down <= 1 처럼 #place 비교"),
        ("inhibitor와 비교", "inhibitor는 '#Block ≥ m 금지' 하나뿐 — guard는 임의 불린식"),
        ("매뉴얼 주의", "현재 버전은 가드에 부동소수 리터럴 불가 — Definition으로 값 정의 후 참조"),
        ("오늘은", "개념과 화면만 — 실전은 15회차 대기열 만원 조건"),
    ], size=12, gap=9)
    tx(s, 0.55, 5.15, 7.7, 1.2,
       "무엇을 쓰든 규칙은 하나 — '조건은 marking의 함수'입니다. 인력이 있는지(#Repairman=1),\n"
       "대기가 찼는지(#Down=2)처럼 시스템 상태를 식으로 읽어 전이를 통제합니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "fig45/46은 매뉴얼의 알려진 제약 사례 — '도구에도 버그·제약이 있고 문서가 이를 알려준다'는 태도 연결(3회차 34장 버그와 상통).")

# ---------- C. 기초·손계산 ----------
def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "실습 대상 시스템 정의", "장비 2대 · 수리 인력 1명")
    rect(s, 0.55, 1.8, 4.3, 3.3, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "시스템 가정", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 3.75, 2.4,
       "동일한 장비 2대가 서비스 중.\n\n•  작동 중인 장비는 평균 100h마다\n    고장 (장비별, 지수분포)\n•  고장 장비는 평균 10h 수리 후 복귀\n•  수리 인력은 1명 — 동시 수리 1건\n•  두 대 모두 고장이면 서비스 정지\n    (가용도 = P{#Up>0})",
       size=12.5, color=TEXT, leading=1.4)
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["상태", "Up", "작동 중 장비 수", "0–2 (초기 2)"],
        ["상태", "Down", "고장·수리·대기 장비 수", "0–2 (초기 0)"],
        ["상태", "Repairman", "available 인력", "0–1 (초기 1)"],
        ["사건", "Fail", "작동 장비 1대 고장", "장비당 평균 100h"],
        ["사건", "Repair", "수리 1건 완료·복귀", "건당 평균 10h"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[0.8,1.6,3.0,2.3], size=12, row_h=0.5, bold_col0=True)
    tx(s, 5.3, 5.15, 7.4, 0.6,
       "이 표가 곧 '자원 모델 명세'입니다 — 과제 제출 양식도 이 형태입니다.\nmarking은 ( #Up, #Down, #Repairman ) 순서로 고정합니다.",
       size=12.5, color=MUTED, leading=1.3)
    footer(s, "고장률은 장비당 값 — 2대가 작동 중이면 시스템 총 고장률은 2λ(8장)")
    note(s, "가용도 정의를 여기서 못 박음: P{#Up>0}. '평균 작동 대수' E{#Up}는 두 번째 지표(19장 검산).")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "모델 구조", "그림 한 장이 명세 전부입니다")
    chip(s, 0.55, 1.62, "모식도")
    _shared_net(s, 0.6, 2.05, 6.4, 3.95, place_d=0.66, size=12)
    rows = [
        ["arc", "역할"],
        ["Up → Fail", "Fail 입력 — #Up≥1이면 활성"],
        ["Fail → Down", "고장 발화 → Down에 장비 토큰"],
        ["Down → Repair", "Repair 입력 — 고장 토큰 소비"],
        ["Repair → Up", "복귀 — Up에 장비 토큰 생성"],
        ["Repairman → Repair", "인력 예약 — 수리 시작"],
        ["Repair → Repairman", "인력 반환 — 수리 종료"],
    ]
    tbl(s, 7.35, 2.05, 5.5, rows, col_w=[2.3,3.2], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 0.6, 6.15, 6.4, 0.5, "Fail은 '장비 순환'만, Repair는 '장비+인력'을 함께 다룹니다.",
       size=13, bold=True, color=INK, align=PP_ALIGN.CENTER)
    tx(s, 7.35, 5.7, 5.5, 1.2,
       "읽는 법 — 세로로 읽으면 자원의 생애가 보입니다.\n① 장비 토큰: Up→Fail→Down→Repair→Up 순환\n② 인력 토큰: Repairman→Repair→Repairman 반복(점유·반환)\n두 흐름이 Repair에서 만납니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "핵심 구조 장. 9장 미니 그림의 전체망 버전 — arc 6개 중 4개는 1회차와 같은 순환.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "marking 상태", "세 종류뿐 — '수리 중'은 별도 상태가 아닙니다")
    chip(s, 0.55, 1.62, "모식도")
    marks = [("M0 = (2, 0, 1)", "둘 다 작동 — Fail만 활성", 2, 0, 1),
             ("M1 = (1, 1, 1)", "한 대 수리 중 + 한 대 작동", 1, 1, 1),
             ("M2 = (0, 2, 1)", "한 대 수리 중 + 한 대 대기", 0, 2, 1)]
    for i, (cap, sub, u, d, r) in enumerate(marks):
        x = 0.55 + i*4.2
        _shared_net(s, x+0.3, 2.05, 3.6, 2.6, up=u, down=d, rm=r,
                    labels=False, place_d=0.5, size=9)
        tx(s, x+0.3, 4.75, 3.6, 0.3, cap, size=13.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
        tx(s, x+0.3, 5.08, 3.6, 0.55, sub, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    rect(s, 0.55, 5.7, 12.25, 1.0, fill=ATINT, round_=0.05)
    tx(s, 0.85, 5.9, 11.7, 0.65,
       "주의 — '수리 중'과 '수리 대기'를 구분하는 place는 없습니다. M1·M2에서 Repair 활성(수리 진행)은 marking이 아니라\n"
       "활성 조건의 상태입니다. marking의 수는 세 개가 전부이고, 이 사실이 5회차 열거의 출발점입니다.",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "집계 모델의 함의: Down 토큰 2개 = 1건 수리중+1건 대기 (인력 1명이므로). 5회차 예고 문구 포함.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "파라미터 환산표", "이 표 하나가 오늘 계산의 전부입니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "Mercury 입력", "환산", "의미"],
        ["Fail delay", "100 (Exponential)", "λ = 0.01 h⁻¹", "장비당 고장률"],
        ["Repair delay", "10 (Exponential)", "μ = 0.1 h⁻¹", "건당 수리율"],
        ["Fail Server Type", "InfiniteServer", "—", "총 고장률 = #Up·λ"],
        ["Repair Server Type", "InfiniteServer", "—", "총 수리율 = min(#Down,#R)·μ"],
        ["Up 초기 marking", "2", "—", "장비 2대"],
        ["Repairman 초기 marking", "1", "—", "인력 1명"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[2.2,2.2,1.5,2.4], size=12, row_h=0.5, bold_col0=True)
    rect(s, 8.35, 2.0, 4.45, 2.6, fill=GTINT, round_=0.05)
    tx(s, 8.6, 2.22, 3.95, 0.4, "상태별 총 전이율", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.6, 2.68, 4.0, 1.8,
       "(2,0,1) → (1,1,1) : 2λ = 0.02\n(1,1,1) → (0,2,1) : λ = 0.01\n(1,1,1) → (2,0,1) : μ = 0.1\n(0,2,1) → (1,1,1) : μ = 0.1\n\n Repair는 인력 때문에 0.1로 같습니다.",
       size=12, color=TEXT, font=FM, leading=1.45)
    tx(s, 0.55, 5.5, 7.6, 1.0,
       "검산 — λ/μ = 0.01/0.1 = 0.1. 이 비율이 다음 장 상태 그래프와 17장 손계산에 그대로 쓰입니다.\n"
       "1회차와 같은 값이라는 점도 기억해 두세요 — 비교(42장)가 쉬워집니다.",
       size=13, bold=True, color=INK, leading=1.35)
    note(s, "우측 박스 = 16장 그래프의 라벨. 'Repair 양쪽 0.1'이 인력 1명의 효과(9회차엔 0.2이 될 자리).")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "상태 이동 그래프", "세 상태와 네 개의 화살표")
    chip(s, 0.55, 1.62, "기준값")
    ctmc_chain(s, 0.7, 2.3, 7.4, 3.0,
               states=[("(2,0,1)", 0.08, 0.5, False, True),
                       ("(1,1,1)", 0.5, 0.5, False, False),
                       ("(0,2,1)", 0.92, 0.5, False, False)],
               arcs=[("(2,0,1)", "(1,1,1)", "2λ = 0.02", 0.3),
                     ("(1,1,1)", "(2,0,1)", "μ = 0.1", 0.3),
                     ("(1,1,1)", "(0,2,1)", "λ = 0.01", 0.3),
                     ("(0,2,1)", "(1,1,1)", "μ = 0.1", 0.3)], d=0.85, size=13)
    tx(s, 0.7, 5.3, 7.4, 0.35, "안쪽 점 = 초기 marking (2,0,1) · 화살표는 marking 간 이동률",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 8.5, 2.2, 4.3, 3.4, [
        ("왼쪽으로 갈수록", "작동 장비 감소 — 고장 화살표"),
        ("오른쪽에서 왼쪽", "수리 완료 — 복귀 화살표"),
        ("대칭 아님", "0.02·0.1, 0.01·0.1 — 고장이 드물고 수리가 빠름"),
        ("6회차 예고", "이 그래프에 확률을 얹으면 CTMC 생성행렬 Q"),
    ], size=13, gap=11)
    footer(s, "그래프의 라벨은 15장 환산표에서 그대로 — 새로 계산한 것은 없습니다")
    note(s, "CTMC 용어는 아직 안 씀('상태 이동 그래프'). 흡수 상태가 없음(모든 상태에서 나가는 화살표 있음)도 짚기.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "손계산 ① — 상태 비율", "M/M/1//2의 정상상태를 비율로 씁니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("기준 상태", "π(2,0,1) 을 1로 둠"),
        ("한 단계 비율", "π(1,1,1)/π(2,0,1) = 2λ/μ\n= 0.02/0.1 = 0.2"),
        ("두 단계 비율", "π(0,2,1)/π(1,1,1) = λ/μ\n= 0.01/0.1 = 0.1"),
        ("비율 확정", "( 1 : 0.2 : 0.01·0.2 )\n= ( 1 : 0.2 : 0.02 )"),
    ], gap=1.05)
    rect(s, 6.9, 2.15, 5.95, 2.0, fill=TINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "비율은 어디서 오나", size=14.5, bold=True, color=PRIMARY)
    tx(s, 7.2, 2.85, 5.4, 1.15,
       "장기적으로 한 상태에서 나가는 비율 = 들어오는 비율(흐름 균형)을 이용합니다.\n"
       "일반식: ( 1 : 2λ/μ : 2(λ/μ)² ) — 대기열 이론 M/M/1//2와 같은 결과입니다.",
       size=12.5, color=TEXT, leading=1.3)
    rect(s, 6.9, 4.4, 5.95, 1.4, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.6, 5.4, 1.0,
       "숫자 읽기 — 0.2 : 두 대짜리 상태 대비 한 대 고장 상태가 1/5 확률.\n0.02 : 두 대 모두 고장은 1/50 확률(비율 기준).",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "λ/μ = 0.1 — 수리가 고장보다 10배 빠르다는 단 하나의 비율이 세 상태를 결정")
    note(s, "흐름 균형 유도는 7회차 πQ=0의 예고 — 오늘은 '비율로 쓴다' 절차만. 2(λ/μ)²=2×0.01=0.02 확인.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "손계산 ② — 정규화와 결과", "합이 1이 되도록 나눕니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("비율", "( 1 : 0.2 : 0.02 )"),
        ("합", "1 + 0.2 + 0.02 = 1.22"),
        ("정규화", "π(2,0,1) = 1/1.22\nπ(1,1,1) = 0.2/1.22\nπ(0,2,1) = 0.02/1.22"),
        ("결과", "( 0.819672, 0.163934,\n0.016393 )"),
    ], gap=1.05)
    rows = [
        ["상태", "비율", "÷1.22 = π", "읽는 법"],
        ["(2,0,1)", "1", "0.819672", "82% — 대부분 둘 다 작동"],
        ["(1,1,1)", "0.2", "0.163934", "16% — 한 대 정지"],
        ["(0,2,1)", "0.02", "0.016393", "1.6% — 서비스 정지"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[1.3,0.9,1.5,2.2], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 6.9, 4.5, 5.95, 1.3, fill=GTINT, round_=0.05)
    tx(s, 7.2, 4.7, 5.4, 0.35, "가용도(기준값)", size=13.5, bold=True, color=GREEN_D)
    tx(s, 7.2, 5.08, 5.45, 0.65,
       "avail = 1 − π(0,2,1) = 1 − 0.016393 = 0.983607\n“한 대 이상 작동해 있을” 장기 확률.",
       size=13.5, bold=True, color=INK, leading=1.3)
    footer(s, "기준값(계획서): 한 대 이상 작동 0.983607 · 평균 작동 대수 1.803279대 — 실측 대조는 33–34장")
    note(s, "'비율→정규화'는 2·3회차와 동일 골격의 마지막 단계. 1/1.22=0.819672… 계산은 학생 실습.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "검산 — 평균 작동 대수", "π에 점수를 매기면 지표가 됩니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["상태", "π", "보상 r = #Up", "기여 π·r"],
        ["(2,0,1)", "0.819672", "2", "1.639344"],
        ["(1,1,1)", "0.163934", "1", "0.163934"],
        ["(0,2,1)", "0.016393", "0", "0"],
        ["합", "1.000000", "—", "E{#Up} = 1.803279"],
    ]
    tbl(s, 0.55, 2.0, 6.8, rows, col_w=[1.5,1.5,1.6,2.2], size=13, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 4.85, 6.7, 1.8, [
        ("확률 합 검산", "0.819672 + 0.163934 + 0.016393 = 1.000000 ✓"),
        ("보상 구조", "marking마다 #Up를 점수로 — 1회차 9장 보상 개념의 3상태 버전"),
        ("지표식", "Mercury는 E{#Up} 한 식으로 이 표 전체를 계산합니다"),
    ], size=13, gap=9)
    rect(s, 7.65, 2.0, 5.15, 3.3, fill=ATINT, round_=0.05)
    tx(s, 7.9, 2.25, 4.65, 0.4, "독립 기준선과 비교해 보면", size=13.5, bold=True, color=AMBER)
    tx(s, 7.9, 2.7, 4.7, 2.4,
       "장비가 서로 독립이라면 한 대의 장기 작동 확률은\n1회차 결과 0.909091이므로\n\nE{#Up} = 2 × 0.909091 = 1.818182\n\n오늘 기준값 1.803279는 이보다 작습니다 —\n인력 1명을 공유하는 비용입니다.\n(실측 대조는 34·42장)",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "E{#Up} 유도는 π 가중합 — 8회차 보상 회차의 예고. 1.803279 < 1.818182가 20장 예측 문제의 복선.")

def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "C", "예측 문제 — 이중화의 값", "Mercury를 켜기 전에 방향을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.15,
       "Q. 장비 2대·인력 1명의 가용도 P{#Up>0}는 1회차 단일 장비의 0.909091보다 높을까요?\n그리고 평균 작동 대수 E{#Up}는 '2 × 0.909091 = 1.818182'보다 높을까요, 낮을까요?",
       size=19, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.95, 12.2, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.17, 11.6, 0.95,
       "힌트 — 가용도: 두 대가 '동시에' 죽어야 정지입니다(18장 π(0,2,1)).\n평균 대수: 두 번째 고장은 인력이 돌아올 때까지 기다립니다(9장).",
       size=14, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.65, 12.2, 0.8,
       "답은 33–34장 실측 표에서 회수합니다. 지금 두 예측(높다/낮다)과 대략적인 숫자를 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답: 가용도 0.983607 > 0.909091 (높다) / E{#Up} 1.803279 < 1.818182 (낮다 — 공유 비용). 두 번째가 함정.")

# ---------- D. 설계·모델 만들기 ----------
def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "설계 로드맵", "1회차 절차 + 새 입력 두 개")
    steps = [("place 3개", "Up·Down·Repairman", 22),
             ("marking 입력", "Up=2, Repairman=1", 22),
             ("timed 2개", "delay 100/10 + ISS", 23),
             ("arc 6개", "인력 io 2개 포함", 25),
             ("Token Game", "인력 대기 확인", 28)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*2.55
        rect(s, x, 2.3, 2.3, 1.75, fill=TINT, round_=0.08)
        badge(s, x+0.93, 2.55, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.15, 2.1, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.5, 2.1, 0.55, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.1)
        if i < 4:
            arrow(s, x+2.32, 3.2, x+2.54, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.5, 12.2, 0.4,
       "새로운 입력은 딱 두 곳 — Marking에 2를 넣는 것(22장)과 Server Type을 ISS로 바꾸는 것(24장)입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.05, 12.2, 0.9,
       "완성 후에는 이 모델이 5–9회차의 기준 모델이 됩니다 — shared2.xml 로 저장하고 계속 씁니다.\n"
       "inhibitor 예제(30장)는 별도 파일로 짧게 만들어 봅니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "로드맵의 페이지 배분: 22장 place·marking, 23–24장 전이·ISS, 25–26장 arc, 28–29장 Token Game.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "place 설계 — 장비 2, 인력 1", "Marking에 2를 넣는 첫 순간")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig49_place_props.png", 0.6, 2.0, 4.7, 3.2)
    tx(s, 0.6, 5.3, 4.7, 0.3, "Properties of Places (공식 매뉴얼 Figure 49)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["place", "Name", "Marking", "의미"],
        ["장비 작동", "Up", "2", "장비 2대가 Up에서 시작"],
        ["장비 정지", "Down", "0 (기본)", "고장 없이 시작"],
        ["인력", "Repairman", "1", "기사 1명 대기 중"],
    ]
    tbl(s, 5.7, 2.0, 7.15, rows, col_w=[1.4,1.4,1.5,3.3], size=12.5, row_h=0.6, bold_col0=True)
    rect(s, 5.7, 4.9, 7.15, 1.3, fill=GTINT, round_=0.05)
    tx(s, 5.95, 5.1, 6.6, 0.35, "Marking = 2의 의미", size=13.5, bold=True, color=GREEN_D)
    tx(s, 5.95, 5.5, 6.7, 0.6,
       "원 안에 점 2개로 표시됩니다. '장비 종류별 place'가 아니라 '상태별 place에 개수' —\n집계(aggregation) 표기이고, 그래서 Server Type이 필요합니다(24장).",
       size=12.5, color=TEXT, leading=1.25)
    note(s, "1회차 33–34장과 같은 창, 값만 2 — 처음 보는 입력 아님을 강조. 정수만 입력 가능(매뉴얼).")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "timed transition 설계", "Fail·Repair — delay와 새 필드 하나")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig44_timed_props.png", 0.55, 2.0, 5.4, 4.1)
    tx(s, 0.55, 6.18, 5.4, 0.3, "Properties of Timed Transitions (공식 매뉴얼 Figure 44)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "Fail", "Repair"],
        ["Name", "Fail", "Repair"],
        ["Probability Distribution", "Exponential", "Exponential"],
        ["Delay", "100", "10"],
        ["Server Type", "InfiniteServer", "InfiniteServer"],
        ["Priority", "1 (기본)", "1 (기본)"],
        ["Guard Expression", "(비움)", "(비움)"],
    ]
    tbl(s, 6.25, 2.0, 6.6, rows, col_w=[2.6,2.0,2.0], size=12, row_h=0.52, bold_col0=True)
    tx(s, 6.25, 5.85, 6.6, 0.75,
       "오늘의 핵심 변경 — Server Type을 기본 SSS가 아닌 InfiniteServer로\n선택합니다. 이유와 효과는 다음 장에서.",
       size=13, bold=True, color=INK, leading=1.3)
    note(s, "delay 100/10은 1회차와 동일. 창에서 바뀐 것은 Server Type 드롭다운 하나뿐.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "Server Type 필드", "SSS와 ISS — 오늘은 ISS를 선택합니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig44_timed_props.png", 0.6, 2.05, 4.9, 3.7)
    tx(s, 0.6, 5.85, 4.9, 0.3, "같은 창 — Server Type 드롭다운 (Figure 44)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["구분", "SSS (기본)", "ISS (오늘)"],
        ["동시 진행", "활성이어도 1건", "활성도만큼 병렬"],
        ["Fail 효과", "2대 작동인데 0.01", "2대 작동 → 0.02"],
        ["Repair 효과", "항상 0.1", "min(#Down,#R)·0.1"],
        ["맞는 곳", "1회차 단일 장비", "집계된 여러 장비"],
    ]
    tbl(s, 5.9, 2.05, 6.95, rows, col_w=[1.3,2.6,3.0], size=12, row_h=0.56, bold_col0=True)
    rect(s, 5.9, 5.05, 6.95, 1.35, fill=ATINT, round_=0.05)
    tx(s, 6.15, 5.25, 6.45, 0.35, "잘못 고르면?", size=13.5, bold=True, color=AMBER)
    tx(s, 6.15, 5.65, 6.5, 0.7,
       "SSS로 두면 장비 2대가 작동해도 고장률이 0.01 — '고장 기회가 대수에 비례'라는 사실이 사라져\n결과가 전혀 달라집니다. 실행 전 이 필드를 소리 내어 확인하는 습관을 드립니다.",
       size=12.5, color=TEXT, leading=1.25)
    note(s, "매뉴얼: ISS의 enabling degree가 degree of parallelism. 16회차 민감도 회차에서 SSS/ISS 실수 사례로 재등장.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "arc 설계", "화살표 6개 — 인력 arc 2개가 새 것입니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["arc", "방향", "역할"],
        ["①②", "Up → Fail → Down", "장비: 작동 → 고장 (1회차와 동일)"],
        ["③④", "Down → Repair → Up", "장비: 고장 → 복귀 (1회차와 동일)"],
        ["⑤", "Repairman → Repair", "인력 예약 — 입력 arc"],
        ["⑥", "Repair → Repairman", "인력 반환 — 출력 arc"],
    ]
    tbl(s, 0.55, 2.0, 6.4, rows, col_w=[0.8,2.6,3.0], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 0.55, 4.9, 6.4, 1.3, fill=GTINT, round_=0.05)
    tx(s, 0.8, 5.1, 5.9, 0.95,
       "⑤⑥을 빼면 무슨 일이? — Repair의 입력이 Down뿐이 되어 고장 2건이\n동시 수리됩니다(인력 무한). 즉 ⑤⑥이 '한 번에 한 건'의 전부입니다.",
       size=12.5, color=TEXT, leading=1.3)
    _shared_net(s, 7.5, 2.1, 5.3, 4.0, place_d=0.62, size=11)
    tx(s, 7.5, 6.0, 5.3, 0.4, "완성 모양 — 인력이 Repair를 감싸는 형태",
       size=12.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
    note(s, "⑤⑥ 누락 = '인력 미반환/무시' 오류의 씨앗 — 5회차에서 정확히 이 지점(⑥ 누락)을 파헤침을 예고.")

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "arc 조작과 속성", "우클릭 메뉴와 multiplicity 확인")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig50_arc_menu.png", 0.6, 2.05, 4.5, 2.9)
    tx(s, 0.6, 5.02, 4.5, 0.3, "arc 우클릭 메뉴 (공식 매뉴얼 Figure 50)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    img_h(s, f"{FIG}/fig53_arc_props.png", 5.5, 2.05, 3.6, 2.9)
    tx(s, 5.5, 5.02, 3.6, 0.3, "Properties of Arcs (공식 매뉴얼 Figure 53)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 9.5, 2.15, 3.3, 3.6, [
        ("Insert Break", "꺾임점을 넣어 arc 모양 조정"),
        ("스타일", "curved(기본) / rectangular"),
        ("Multiplicity", "속성은 이것 하나 — 오늘은 모두 1"),
        ("인력 arc도", "같은 방법·같은 기본값"),
    ], size=12, gap=10)
    tx(s, 0.55, 5.55, 12.2, 0.9,
       "그리는 법은 1회차와 동일 — Selection 모드에서 요소 중심으로 드래그. Repairman→Repair(입력)와\nRepair→Repairman(출력)은 방향만 반대인 같은 선에 양쪽 화살촁이 붙은 모양이 됩니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "양방향 화살표처럼 보이는 io 2개 — 학생이 '지웠다 다시 그렸더니 한쪽만' 하는 사고 다발 지점. Undo 안내.")
