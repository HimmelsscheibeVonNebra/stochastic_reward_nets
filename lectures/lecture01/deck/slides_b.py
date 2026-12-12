# -*- coding: utf-8 -*-
"""1회차 슬라이드 31–55번."""
import math, os
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_TICK_MARK
from deck_lib import *

_DECK = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(_DECK, "figs")
RUN = os.path.dirname(_DECK)   # 패키지 루트(results/ 접근용)

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "E", "SPN Toolbar 지도", "오늘 쓸 버튼 4개만 먼저 찾습니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig41_spn_toolbar.png", 0.6, 2.05, 12.2, 1.15)
    tx(s, 0.6, 3.25, 12.2, 0.3, "SPN Toolbar (공식 매뉴얼 Figure 41) — 왼쪽부터 매뉴얼 번호 순",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    use = [
        ("3", "Place", "place 배치", 32),
        ("6", "Exponential Transition", "timed 전이 배치", 35),
        ("1", "Selection", "선택·이동·arc 연결", 38),
        ("21", "Token Game", "동작 확인", 42),
    ]
    for i, (no, nm, d, page) in enumerate(use):
        x = 0.55 + i*3.15
        rect(s, x, 3.8, 2.9, 1.5, fill=GTINT, round_=0.06)
        tx(s, x+0.2, 3.98, 0.6, 0.4, no, size=17, bold=True, color=ACCENT)
        tx(s, x+0.78, 4.0, 2.0, 0.4, nm, size=12.5, bold=True, color=INK)
        tx(s, x+0.2, 4.5, 2.5, 0.35, d, size=11.5, color=MUTED)
    tx(s, 0.55, 5.65, 12.2, 0.9,
       "나머지 버튼 — 4 Immediate·5 Deterministic·7 Non-Exponential 전이(3·14회차), 8 Definition·9 Metric(8회차~),\n13 Show/Hide Arcs Labels(39장), 14 Inhibitor arc(4회차), 22 Export to PDF. Undo/Redo는 Ctrl+Z / Ctrl+Y.",
       size=12, color=MUTED, leading=1.3)
    note(s, "매뉴얼 툴바 서술의 번호 순서(1 Selection, 3 Place, 6 Exponential, 21 Token Game)를 그대로 사용.")

def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "place 배치", "무엇을 하는가 — 원 두 개를 캔버스에 놓기")
    chip(s, 0.55, 1.62, "화면")
    rows = [
        ["순서", "조작", "결과"],
        ["1", "툴바 [Place] 버튼 클릭", "버튼이 눌린 상태로 유지"],
        ["2", "drawing area 왼쪽 적당한 곳 클릭", "원 1개 생성 (Up 자리)"],
        ["3", "오른쪽 빈 곳 한 번 더 클릭", "원 1개 추가 (Down 자리)"],
        ["4", "[Selection] 버튼으로 복귀", "끌어서 위치·간격 조정"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[0.7,3.3,3.1], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.15, 7.3, 1.1,
       "입력 직후 상태 — 새 place의 초기 토큰은 0개입니다(매뉴얼: “By default, new places do not have tokens”).\n이름은 아직 자동 이름(P1, P2 …)입니다. 다음 장에서 속성 창으로 이름과 marking을 정합니다.",
       size=12.5, color=MUTED, leading=1.3)
    # 오른쪽: 이 시점 상태 모식도(빈 원 2개)
    rect(s, 8.25, 2.0, 4.55, 3.6, fill=WHITE, line=LINE, lw=1.2, round_=0.04)
    tx(s, 8.45, 2.18, 4.1, 0.3, "이 시점 모델 상태", size=12, bold=True, color=PRIMARY)
    circle(s, 9.6, 3.5, 1.0)
    circle(s, 11.7, 3.5, 1.0)
    tx(s, 8.45, 4.5, 4.2, 0.9, "원 2개, 토큰 없음, 이름 미설정\n— 아직 아무 전이도 활성화될 수 없는 상태",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
    note(s, "강사는 같은 위치에 클릭해야 학생 화면과 같은 배치가 됨. 간격은 넉넉히(뒤에 전이 2개가 들어감).")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "Place Properties — Up", "무엇을 넣는가 — 이름과 초기 토큰")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig49_place_props.png", 0.7, 2.0, 4.9, 3.3)
    tx(s, 0.7, 5.45, 4.9, 0.3, "Properties of Places (공식 매뉴얼 Figure 49)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "입력값", "의미"],
        ["여는 법", "place 더블클릭 또는 우클릭 → Properties", "—"],
        ["Name", "Up", "모델 내 식별자"],
        ["Marking", "1", "이 place에 토큰 1개로 시작"],
        ["Description", "(비움)", "사람용 메모 — 평가에 무관"],
    ]
    tbl(s, 6.0, 2.0, 6.85, rows, col_w=[1.3,3.1,2.2], size=12, row_h=0.6, bold_col0=True)
    rect(s, 6.0, 5.25, 6.85, 1.0, fill=GTINT, round_=0.05)
    tx(s, 6.25, 5.45, 6.4, 0.65,
       "Marking = 1의 의미 — 시뮬레이션이 시작되는 순간 장비 1대가 Up(작동)에 있습니다.\n확인 위치 — 원 안에 점 1개, 또는 구성요소 목록의 표시.",
       size=12.5, color=TEXT, leading=1.25)
    note(s, "정수만 입력 가능(매뉴얼: non-negative integer). Definition 이름을 넣어 연동할 수도 있음(16회차).")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "Place Properties — Down", "같은 창, 다른 값")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig49_place_props.png", 0.7, 2.0, 4.9, 3.3)
    tx(s, 0.7, 5.45, 4.9, 0.3, "같은 대화상자 — 값만 다르게 (Figure 49)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "Up (앞장)", "Down (이번)"],
        ["Name", "Up", "Down"],
        ["Marking", "1", "0  (기본값 그대로)"],
    ]
    tbl(s, 6.0, 2.0, 6.85, rows, col_w=[1.3,2.4,3.1], size=13, row_h=0.6, bold_col0=True)
    draw_pn(s, 6.75, 4.05, s=0.55, up=1, down=0, names=True)
    tx(s, 6.0, 6.05, 6.9, 0.6,
       "이 시점 상태 — 이름은 Up/Down으로 확정, 초기 marking (1, 0).\n아직 transition이 없어 토큰은 움직이지 않습니다.",
       size=12.5, color=MUTED, leading=1.25)
    note(s, "Marking 0은 입력하지 않아도 됨(기본). 실수로 1을 넣으면 장비 2대 모델이 됨 — 46장 보존 검사로 적발됨.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "Exponential Transition 배치", "두 번째 재료 — 사건 막대 두 개")
    chip(s, 0.55, 1.62, "화면")
    rows = [
        ["순서", "조작", "결과"],
        ["1", "툴바 [Exponential Transition] 클릭", "버튼 활성 상태"],
        ["2", "Up과 Down 사이 위쪽 클릭", "막대 1개 (Fail 자리)"],
        ["3", "아래쪽에 한 번 더 클릭", "막대 1개 (Repair 자리)"],
        ["4", "[Selection]으로 복귀 후 위치 조정", "위 Fail·아래 Repair 배치"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[0.7,3.4,2.9], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.15, 7.3, 1.1,
       "왜 Exponential 버튼인가 — timed transition 중 지수분포 전용 버튼입니다. 지수가 아니면(7번 버튼) 수치해석을 쓸 수 없고\n시뮬레이션만 가능합니다(매뉴얼). 오늘 모델은 전이 둘 다 지수이므로 수치해석으로 실행합니다.",
       size=12.5, color=MUTED, leading=1.3)
    rect(s, 8.25, 2.0, 4.55, 3.6, fill=WHITE, line=LINE, lw=1.2, round_=0.04)
    tx(s, 8.45, 2.18, 4.1, 0.3, "이 시점 모델 상태", size=12, bold=True, color=PRIMARY)
    circle(s, 9.35, 3.3, 0.95); circle(s, 11.95, 3.3, 0.95)
    rect(s, 10.5, 2.5, 0.26, 0.8, fill=PRIM_D)
    rect(s, 10.5, 3.85, 0.26, 0.8, fill=PRIM_D)
    tx(s, 8.45, 4.85, 4.2, 0.65, "원 2개 + 막대 2개. 아직 연결되지 않아\n활성화되는 전이도, 움직이는 토큰도 없습니다.",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
    note(s, "배치 순서를 place→transition→arc로 지킨 이유 재확인(20장 로드맵).")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "Timed Transition Properties — Fail", "필드 5개에 무엇을 넣는가")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig44_timed_props.png", 0.55, 2.0, 5.5, 4.2)
    tx(s, 0.55, 6.3, 5.5, 0.3, "Properties of Timed Transitions (공식 매뉴얼 Figure 44)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "값", "의미/비고"],
        ["Name", "Fail", "알파벳 시작·영숫자·밑줄"],
        ["Priority", "1 (기본)", "timed끼리는 오늘 경쟁 없음"],
        ["Server Type", "SSS (기본)", "단일 서버 — 4회차에 상세"],
        ["Probability Distribution", "Exponential", "선택하면 Delay 필드 표시"],
        ["Delay", "100", "평균 고장까지 시간 (h)"],
    ]
    tbl(s, 6.35, 2.0, 6.5, rows, col_w=[2.2,1.6,2.7], size=12, row_h=0.56, bold_col0=True)
    tx(s, 6.35, 5.65, 6.5, 0.7,
       "Guard Expression은 비워 둡니다(4회차 도입). Priority·Server Type도 오늘은 기본값 그대로입니다 —\n입력이 필요한 것은 Name 1개, Distribution 선택, Delay 1개뿐입니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "여는 법 3가지(더블클릭/우클릭 Properties/좌측 목록 더블클릭) 중 아무거나 — 매뉴얼 'All roads lead to Rome'.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "Timed Transition Properties — Repair", "한 글자 차이 — Delay 10")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig44_timed_props.png", 0.55, 2.0, 5.5, 4.2)
    tx(s, 0.55, 6.3, 5.5, 0.3, "같은 대화상자 — Repair 값 (Figure 44)", size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "Fail", "Repair"],
        ["Name", "Fail", "Repair"],
        ["Probability Distribution", "Exponential", "Exponential"],
        ["Delay", "100", "10"],
        ["Priority / Server Type", "1 / SSS", "1 / SSS"],
    ]
    tbl(s, 6.35, 2.0, 6.5, rows, col_w=[2.5,2.0,2.0], size=11.5, row_h=0.5, bold_col0=True)
    rect(s, 6.35, 4.45, 6.5, 1.1, fill=ATINT, round_=0.05)
    tx(s, 6.6, 4.63, 6.0, 0.8,
       "숫자를 바꿔 다시 실행하는 습관 — 7회차에는 이 Delay 10을 20으로 바꿔\n같은 절차로 재실행하고 결과 차이를 읽습니다. 입력 위치가 같으므로 바로 할 수 있습니다.",
       size=12, color=TEXT, leading=1.22)
    tx(s, 6.35, 5.75, 6.5, 0.75, "Delay 10의 의미 — 수리 시작부터 완료까지 평균 10시간.\nRepair의 입력은 Down이므로 고장 난 뒤에만 시계가 돕니다.",
       size=12, color=MUTED, leading=1.22)
    note(s, "Delay의 '시계'는 활성된 순간부터 — 이 직관은 2회차 경쟁 계산의 기초.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "arc 연결", "어떻게 그리는가 — place 중심에서 transition으로 드래그")
    chip(s, 0.55, 1.62, "화면")
    rows = [
        ["arc", "드래그 경로", "주의"],
        ["① Up → Fail", "Up 원의 중심에서 누른 채 Fail 막대로", "방향: place → transition"],
        ["② Fail → Down", "Fail 막대 중심에서 Down 원으로", "방향: transition → place"],
        ["③ Down → Repair", "Down 중심에서 Repair로", "같은 요령"],
        ["④ Repair → Up", "Repair 중심에서 Up으로", "닫힌 순환 완성"],
    ]
    tbl(s, 0.55, 2.0, 7.4, rows, col_w=[1.6,3.4,2.4], size=12, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.15, 7.4, 1.1,
       "Selection 모드(툴바 1번)에서 그립니다(매뉴얼: place/transition의 중심을 향해 드래그).\n곡선(curved)이 기본 스타일이며, 우클릭 메뉴로 각진(rectangular) 스타일로 바꿀 수 있습니다.",
       size=12.5, color=MUTED, leading=1.3)
    draw_pn(s, 8.5, 2.15, s=0.78, up=1, down=0, names=True)
    tx(s, 8.4, 5.35, 4.5, 0.55, "완성 — 네 개의 arc가 place와 transition을\n하나의 순환으로 연결했습니다.",
       size=12, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
    note(s, "Just move 모드(2번)에서는 arc 생성이 안 됨 — 매뉴얼 주의사항. 헷갈리면 1번 Selection으로.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "Arc Properties — multiplicity", "arc의 속성은 하나뿐입니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig53_arc_props.png", 0.9, 2.0, 4.4, 2.0)
    tx(s, 0.9, 4.15, 4.4, 0.3, "Properties of Arcs (공식 매뉴얼 Figure 53)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["항목", "값", "의미"],
        ["Multiplicity", "1 (기본)", "입력 arc: 소비할 토큰 수 / 출력 arc: 생성할 토큰 수"],
        ["라벨 표시", "툴바 [Show/Hide Arcs Labels]", "arc 위 multiplicity 표시 on/off"],
        ["Inhibitor arc", "툴바 14번 (오늘 사용 안 함)", "4회차 — 억제 조건 표현"],
    ]
    tbl(s, 5.7, 2.0, 7.15, rows, col_w=[1.7,2.4,3.4], size=12, row_h=0.72, bold_col0=True)
    tx(s, 5.7, 4.75, 7.1, 1.2,
       "확인 방법 — 네 arc 모두 기본값 1이면 라벨을 켰을 때 숫자가 붙지 않거나 1로 보입니다.\nmultiplicity가 2 이상인 예는 4회차(수리 인력 1명 = 토큰)에서 처음 등장합니다.",
       size=12.5, color=MUTED, leading=1.3)
    footer(s, "곡선/각진 스타일 전환은 arc 우클릭 → Adjust the line style to… (그림 효과일 뿐 의미는 같음)")
    note(s, "inhibitor arc는 place→transition 방향만 가능(매뉴얼). 오늘은 언급만.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "이 시점의 모델 상태 점검", "저장하고 전체를 한 번 확인합니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["체크", "항목", "값", "상태"],
        ["[v]", "place Up / Down", "이름·marking (1,0)", "완료"],
        ["[v]", "transition Fail / Repair", "Exponential 100 / 10", "완료"],
        ["[v]", "arc 4개", "Up↔Fail↔Down↔Repair 순환", "완료"],
        ["[ ]", "저장", "Ctrl+S → 이름 지정", "single_machine.xml"],
    ]
    tbl(s, 0.55, 2.0, 6.6, rows, col_w=[0.7,2.3,2.1,2.3], size=12, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.85, 6.6, 1.3,
       "저장 파일 — Mercury 프로젝트는 .xml 한 파일입니다. 다음 회차에 이 파일을 열어 시작합니다.\nExport to PDF(툴바 22번)로 모델 그림만 별도 저장할 수도 있습니다.",
       size=12.5, color=MUTED, leading=1.3)
    draw_pn(s, 7.45, 2.15, s=0.92, up=1, down=0, names=True,
            note_up="Marking 1", note_down="Marking 0")
    tx(s, 7.45, 5.85, 5.3, 0.4, "완성 모델 — 개념 슬라이드(5장)와 동일", size=12.5,
       color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "여기서 조작 실습 종료(약 100분 경과). 남은 시간 Token Game + 실행.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "GUI 모델과 CLI 모델은 같은 모델", "이 수업 패키지의 실행 방식 미리보기")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["모델 요소", "GUI(.xml)에서", "CLI(.mry) 텍스트에서"],
        ["place Up, marking 1", "Place Properties 창", "place Up(tokens=1);"],
        ["timed transition Fail, 100h", "Properties 창의 Delay", "timedTransition Fail(..., delay=100);"],
        ["arc 4개", "캔버스에 드래그", "inputs=[Up], outputs=[Down]"],
        ["해석 실행", "Transient Analysis 창 (2회차)", "metric avail = transientAnalysis(...);"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[2.6,3.4,6.0], size=12, row_h=0.62, bold_col0=True)
    tx(s, 0.55, 5.5, 12.2, 1.0,
       "같은 모델을 두 방식으로 기술합니다 — GUI에서 만든 .xml과, 텍스트로 적은 .mry는 구조·의미가 같습니다.\n이 수업 패키지는 검증된 실행·결과 기록을 위해 CLI(.mry)로 실행하고, 화면 조작은 GUI로 배웁니다.\n49장에서 오늘 모델의 실제 .mry 파일 전문을 봅니다.",
       size=13, color=MUTED, leading=1.35)
    footer(s, "CLI 실행기: src/srn_model/mercury/run_mercury.py 와 동일한 방식(java -jar Mercury6.2.jar -cli model.mry)")
    note(s, "CLI 예고 장. GUI 없는 환경에서도 동일 결과를 얻는다는 점, 재현성 기록에 유리하다는 점 언급.")

# ---------- F. Token Game ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "Token Game 켜기", "모델을 눈으로 돌려보는 디버깅 도구")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig98_token_game_on.png", 0.6, 2.0, 7.3, 4.2)
    tx(s, 0.6, 6.3, 7.3, 0.3, "Token Game On (공식 매뉴얼 Figure 98) — 활성 전이가 초록으로 강조됩니다",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 8.35, 2.1, 4.5, 3.6, [
        ("켜는 법", "SPN Toolbar의 [Token Game] 버튼 한 번 클릭"),
        ("읽는 법", "현재 marking에서 활성화된 전이가 초록(highlighted)"),
        ("발화", "초록 전이를 더블클릭 → 토큰 이동, 새 marking"),
        ("끄기", "같은 버튼 다시 클릭"),
    ], size=13, gap=12)
    rect(s, 8.35, 5.15, 4.5, 1.35, fill=ATINT, round_=0.05)
    tx(s, 8.6, 5.35, 4.0, 1.0, "Q. 우리 모델 M0=(1,0)에서\n초록으로 켜지는 전이는?\n(28장 예측 문제와 함께 답은 다음 장)",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "매뉴얼 Figure 98은 다른 예시 모델이지만 '초록 = 활성' 규칙이 동일. 우리 모델 결과는 다음 장.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "M0=(1,0) — Fail만 활성", "예측의 답")
    chip(s, 0.55, 1.62, "모식도")
    draw_pn(s, 0.9, 2.1, s=1.05, up=1, down=0, hl="Fail", names=True)
    tx(s, 0.9, 5.9, 5.9, 0.3, "Fail이 활성(초록) — Repair는 비활성", size=13, bold=True,
       color=RGBColor(0x14,0x6A,0x3A), align=PP_ALIGN.CENTER)
    rows = [
        ["전이", "활성 조건", "현재", "판정"],
        ["Fail", "#Up ≥ 1", "#Up = 1", "활성 (초록)"],
        ["Repair", "#Down ≥ 1", "#Down = 0", "비활성"],
    ]
    tbl(s, 7.1, 2.3, 5.75, rows, col_w=[1.2,1.6,1.4,1.5], size=13, row_h=0.56, bold_col0=True)
    tx(s, 7.1, 4.4, 5.75, 1.9,
       "예측 문제 회수 —\n•  19장 질문 1: 활성 전이는 1개 (Fail)\n•  19장 질문 2: Fail 두 번 연속 발화 불가 — 발화 후 #Up=0이 되어 비활성\n•  28장 예측: marking (0,0)이면 두 조건 모두 미충족 → 초록 전이 없음, 발화 불가\n\n활성 조건만 알면 Token Game 결과는 전부 예측 가능합니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "예측 답 공개 장. (0,0)의 경우는 '죽은 모델' — marking이 영원히 변하지 않음.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "Fail 발화 — 토큰이 이동합니다", "더블클릭 한 번의 결과")
    chip(s, 0.55, 1.62, "모식도")
    draw_pn(s, 0.45, 2.15, s=0.66, up=1, down=0, hl="Fail", names=True)
    tx(s, 4.62, 3.3, 0.8, 0.4, "발화 →", size=15, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    draw_pn(s, 5.55, 2.15, s=0.66, up=0, down=1, hl="Repair", names=True)
    tx(s, 0.45, 4.7, 3.86, 0.35, "발화 전  M0=(1,0) · Fail 활성", size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 5.55, 4.7, 3.86, 0.35, "발화 후  M1=(0,1) · Repair 활성", size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    px, py, iw, ih = img_h(s, f"{FIG}/fig99_token_game_example.png", 9.75, 2.0, 3.35, 3.2)
    tx(s, 9.7, 4.85, 3.3, 0.5, "실제 예(매뉴얼 Figure 99):\n발화 뒤 다음 활성 전이만 초록",
       size=10, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    tx(s, 0.55, 5.75, 9.0, 0.9,
       "관찰 포인트 — Fail을 더블클릭하는 순간: Up의 토큰이 사라지고 Down에 나타납니다(소비·생성).\n동시에 초록이 Fail에서 Repair로 옮겨 갑니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "16장 손계산과 정확히 같은 절차가 눈으로 보이는 장. '종이=화면' 강조.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "Repair 발화 — 다시 M0로", "순환이 완성됩니다")
    chip(s, 0.55, 1.62, "모식도")
    draw_pn(s, 0.75, 2.15, s=0.82, up=0, down=1, hl="Repair", names=True)
    tx(s, 5.75, 3.45, 0.9, 0.4, "발화 →", size=15, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    draw_pn(s, 6.75, 2.15, s=0.82, up=1, down=0, hl="Fail", names=True)
    tx(s, 0.75, 5.15, 4.8, 0.35, "M1=(0,1) · Repair 활성", size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 6.75, 5.15, 4.8, 0.35, "M0=(1,0) 복귀 · Fail 활성", size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 5.8, 12.2, 0.9,
       "구조가 순환이므로 발화는 Fail → Repair → Fail → … 로 번갈아 일어날 수밖에 없습니다.\n이것이 19장 종이 연습 표의 정답과 같은 결과입니다. 실제 시간까지 반영된 결과는 48장부터입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "Token Game은 시간 개념 없음(순서만). '언제 발화하는가'는 해석 실행 필요 — 다음 장 연결.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "F", "발화 로그와 토큰 보존", "오늘 결과 검증 ① — 항상 1")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["단계", "활성 전이(초록)", "발화 후 marking", "#Up+#Down", "보존"],
        ["시작", "—", "(1, 0)", "1", "—"],
        ["1", "Fail", "(0, 1)", "1", "o"],
        ["2", "Repair", "(1, 0)", "1", "o"],
        ["3", "Fail", "(0, 1)", "1", "o"],
        ["4", "Repair", "(1, 0)", "1", "o"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[0.9,2.0,1.9,1.5,0.9], size=12.5, row_h=0.5, bold_col0=True)
    rect(s, 8.5, 2.0, 4.3, 2.5, fill=GTINT, round_=0.05)
    tx(s, 8.75, 2.25, 3.8, 0.4, "검증 방법", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.75, 2.7, 3.8, 1.6,
       "Token Game에서 매 발화 뒤\n토큰 합을 세어 1인지 확인.\n합이 0이나 2가 나오면 marking\n입력 오류(27장 실수 ②)입니다.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "정리 — 발화 순서와 marking이 1:1로 대응하고, 장비 토큰 합은 어떤 발화 후에도 1입니다.\n계획서 1회차 결과 목표(“발화 순서와 marking 대응, 토큰 합 항상 1”)를 여기서 완성했습니다.",
       size=13.5, bold=True, color=INK, leading=1.35)
    note(s, "강사 검증 포인트. 학생별로 화면 확인 순회.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "F", "고장 시작으로 바꿔 다시", "marking 하나 바꾸기 — 30초 실험")
    chip(s, 0.55, 1.62, "화면")
    rows = [
        ["필드", "바꾸기 전(모델 A)", "바꾼 뒤(모델 B)"],
        ["Up → Marking", "1", "0"],
        ["Down → Marking", "0", "1"],
    ]
    tbl(s, 0.55, 2.0, 6.1, rows, col_w=[1.9,2.1,2.1], size=13, row_h=0.56, bold_col0=True)
    px, py, iw, ih = img_h(s, f"{FIG}/fig49_place_props.png", 0.55, 4.0, 3.3, 2.2)
    tx(s, 0.55, 6.3, 3.3, 0.3, "Place Properties에서 Marking만 수정 (Figure 49)",
       size=10, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 4.35, 4.15, 2.4, 1.9, "Token Game 결과 —\n시작만 M1=(0,1)이고\n첫 발화는 Repair.\n이후 같은 순환\n(Fail↔Repair 번갈아).",
       size=12.5, color=TEXT, leading=1.35)
    draw_pn(s, 7.35, 2.15, s=0.92, up=0, down=1, hl="Repair", names=True)
    tx(s, 7.35, 5.6, 5.5, 0.6, "모델 B의 시작 모습 — Repair가 초록", size=13, bold=True,
       color=RGBColor(0x14,0x6A,0x3A), align=PP_ALIGN.CENTER)
    tx(s, 7.35, 6.15, 5.5, 0.5, "구조가 같으므로 갈 수 있는 marking도 {(1,0),(0,1)}으로 동일합니다.",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "시작 marking만 다른 두 모델 A/B — 실행 비교의 준비 완료.")

def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "F", "Token Game의 한계 → 정량 실행", "순서는 봤지만 '확률'은 아직 없습니다")
    rect(s, 0.55, 1.75, 6.0, 2.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.8, 1.95, 5.5, 0.4, "Token Game이 알려주는 것", size=14, bold=True, color=PRIMARY)
    tx(s, 0.8, 2.45, 5.5, 1.5,
       "•  어떤 전이가 활성인지\n•  발화하면 marking이 어떻게 바뀌는지\n•  모델이 의도대로 굴러가는지 (디버깅)",
       size=13, color=TEXT, leading=1.4)
    rect(s, 6.8, 1.75, 6.0, 2.3, fill=ATINT, round_=0.05)
    tx(s, 7.05, 1.95, 5.5, 0.4, "Token Game이 알려주지 않는 것", size=14, bold=True, color=AMBER)
    tx(s, 7.05, 2.45, 5.5, 1.5,
       "•  Fail과 Repair가 실제 시간에서 언제 발화하는지\n•  그래서 “t시간에 작동해 있을 확률” 계산 불가\n•  Delay 100/10이 결과에 어떻게 들어가는지",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.4, 12.2, 0.75,
       "다음 단계 — 확률적 해석(transient analysis)으로 P{#Up=1}, 즉 “t시간에 장비가 작동 중일 확률”을 계산합니다.\n이 수업 패키지에서는 검증 기록을 남기기 위해 Mercury CLI로 실행합니다.",
       size=14, bold=True, color=INK, leading=1.3)
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 0.55, 5.0, 4.1, 1.95)
    tx(s, 0.55, 6.98, 4.1, 0.28, "GUI의 Transient Analysis 창(2회차 상세) — Figure 94",
       size=9.5, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 4.95, 5.25, 7.85, 1.6,
       "같은 해석을 GUI 창에서도 실행할 수 있습니다(창 설명은 2회차).\n오늘은 아래 두 파일을 이미 준비해 두었으니, 다음 장부터 실제 출력을 읽습니다.\n모델 A = 작동 시작, 모델 B = 고장 시작 — 구조·Delay는 완전히 동일합니다.",
       size=13, color=MUTED, leading=1.4)
    note(s, "CLI로 넘어가는 다리 장. Figure 94는 '이런 창이 있다' 수준만 보여주기.")

# ---------- G. 실행과 결과 ----------
def _read_curve(path):
    xs, ys = [], []
    for ln in open(path):
        if ln.startswith("RESULT,"):
            _, _, t, v = ln.strip().split(",")
            xs.append(float(t)); ys.append(float(v))
    return xs, ys

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 49, "G", "실제 실행 — 모델 파일과 명령", "우리가 만든 모델의 .mry 전문")
    chip(s, 0.55, 1.62, "실행값")
    lines = [
        [("evalTime=1.0;", "7FD1A8")],
        [("SPN SingleMachine {", "E8EDF2")],
        [(" place Up(tokens=1);", "E8EDF2")],
        [(" place Down(tokens=0);", "E8EDF2")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);", "E8EDF2")],
        [(" timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);", "E8EDF2")],
        [(" metric avail = transientAnalysis(time=evalTime, expression=", "E8EDF2")],
        [("   \"P{#Up=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("for evalTime in [1.0,2.0,5.0,10.0,20.0,50.0,100.0,200.0] {", "E8EDF2")],
        [(" result = solve(SingleMachine,avail);", "E8EDF2")],
        [(" println(\"RESULT,up_start,\"..evalTime..\",\"..result);", "E8EDF2")],
        [("}", "E8EDF2")],
    ]
    code_block(s, 0.55, 1.95, 7.3, 4.15, lines, size=11, title="single_machine_up_start.mry (실제 파일)")
    tx(s, 0.55, 6.2, 7.3, 0.5, "고장 시작 모델(single_machine_down_start.mry)은 tokens 값만 (0,1)로 다릅니다.",
       size=11.5, color=MUTED)
    code_block(s, 8.15, 1.95, 4.65, 2.5, [
        [("$ java -jar Mercury6.2.jar \\", "8FA8BC")],
        [("    -cli single_machine_up_start.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,up_start,1,0.99053038", "E8EDF2")],
        [("RESULT,up_start,2,0.982047172", "E8EDF2")],
        [("  ...  (총 8개 시점)", "8FA8BC")],
    ], size=10.5, title="실행 명령과 출력 시작")
    tx(s, 8.15, 4.65, 4.65, 2.0,
       "지표식 P{#Up=1}\n“t시간에 Up에 토큰이 있을 확률” = 작동 확률.\n관찰 시점 1–200h, Mercury transient\n수치해석(Uniformization, 정밀도 10⁻⁷).\n동봉 Java 8 환경에서 실제로 돌린\n출력입니다.",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "실행 기록: lectures/lecture01/results/ (모델·명령·stdout 원본 보존)")
    note(s, "evalTime 루프로 8개 시점 관찰 — GUI라면 창에 Time을 바꿔 8번 Run 하는 것과 동일.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 50, "G", "실행 결과 ① — 작동 시작", "P{#Up=1} · 모델 A · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["시점 t (h)", "P{#Up=1} 실제 출력", "읽는 법"]]
    data = [(1,0.99053038),(2,0.982047172),(5,0.961540912),(10,0.939351948),
            (20,0.919163968),(50,0.909462481),(100,0.909092477),(200,0.909091003)]
    comments = {1:"거의 1 — 방금 작동 시작", 10:"아직 고장 경험 적음", 50:"거의 안정", 200:"수렴"}
    for t, v in data:
        rows.append([str(t), f"{v:.6f}", comments.get(t, "")])
    tbl(s, 0.55, 1.95, 6.7, rows, col_w=[1.3,2.2,3.0], size=12, row_h=0.44, bold_col0=True)
    stat(s, 7.7, 2.1, 5.0, "1.00 → 0.9091", "t=0에서 200h까지 — 위에서부터 한 값으로 수렴", color=PRIMARY, size=34, lsize=13)
    code_block(s, 7.7, 3.6, 5.1, 2.6, [
        "EIC",
        "RESULT,up_start,1,0.99053038",
        "RESULT,up_start,10,0.9393519480000001",
        "RESULT,up_start,100,0.9090924770000001",
        "RESULT,up_start,200,0.909091003",
    ], size=11, title="stdout 원본 발췌 (실제 출력)")
    tx(s, 7.7, 6.4, 5.1, 0.5, "Mercury가 출력한 자릿수를 그대로 옮겼습니다.", size=11.5, color=MUTED)
    tx(s, 0.55, 5.85, 6.7, 0.9, "해석 — 작동 상태로 출발했으므로 t=0의 확률은 1입니다. 시간이 지나며 고장·수리가 반복되고,\n확률은 아래로 내려가 어느 값에 머무릅니다(무엇인지는 52장).",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "표의 값은 소수 6자리 반올림, 코드블록은 원본 그대로 — 계획서의 '실제 실행값 구분 표시' 규칙.")

def s51(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 51, "G", "실행 결과 ② — 고장 시작", "P{#Up=1} · 모델 B · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["시점 t (h)", "P{#Up=1} 실제 출력", "읽는 법"]]
    data = [(1,0.094696233),(2,0.179528351),(5,0.384591053),(10,0.606480812),
            (20,0.808360788),(50,0.905375708),(100,0.909075775),(200,0.909090912)]
    comments = {1:"거의 0 — 방금 고장", 10:"아직 수리 중인 경우 많음", 50:"거의 안정", 200:"수렴"}
    for t, v in data:
        rows.append([str(t), f"{v:.6f}", comments.get(t, "")])
    tbl(s, 0.55, 1.95, 6.7, rows, col_w=[1.3,2.2,3.0], size=12, row_h=0.44, bold_col0=True)
    stat(s, 7.7, 2.1, 5.0, "0.00 → 0.9091", "t=0에서 200h까지 — 아래에서부터 같은 값으로 수렴", color=ACCENT, size=34, lsize=13)
    code_block(s, 7.7, 3.6, 5.1, 2.6, [
        "EIC",
        "RESULT,down_start,1,0.094696233",
        "RESULT,down_start,10,0.606480812",
        "RESULT,down_start,100,0.909075775",
        "RESULT,down_start,200,0.909090912",
    ], size=11, title="stdout 원본 발췌 (실제 출력)")
    tx(s, 7.7, 6.4, 5.1, 0.5, "t=10 값 0.606481은 계획서 해석 기준값과 일치합니다(10회차 재등장).", size=11.5, color=MUTED)
    tx(s, 0.55, 5.85, 6.7, 0.9, "해석 — 고장 상태로 출발했으므로 t=0의 확률은 0입니다. 수리가 완료되며 확률이 올라가고,\n같은 값에 머무릅니다. 두 모델의 도착점이 같아 보입니다 — 다음 장에서 확인합니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "0.606481은 계획서 검산 기준표의 '고장 시작 10시간 작동 확률'. 10회차에서 같은 값 재사용 예고.")

def s52(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 52, "G", "두 곡선 비교", "어느 쪽에서 시작해도 같은 값에 도달합니다")
    chip(s, 0.55, 1.62, "실행값")
    chart_data = XyChartData()
    s1 = chart_data.add_series("작동 시작 (Up=1)")
    for t, v in zip(*_read_curve(f"{RUN}/results/curve_up_stdout.txt")):
        s1.add_data_point(t, v)
    s2 = chart_data.add_series("고장 시작 (Down=1)")
    for t, v in zip(*_read_curve(f"{RUN}/results/curve_down_stdout.txt")):
        s2.add_data_point(t, v)
    s3 = chart_data.add_series("기준선 10/11 = 0.909091")
    s3.add_data_point(0, 10/11); s3.add_data_point(60, 10/11)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), chart_data)
    ch = gf.chart
    ch.has_title = False
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM
    ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(12)
    va = ch.value_axis
    va.minimum_scale = 0.0; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2, 0xE8, 0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#Up=1} (작동 확률)"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    cols = [PRIMARY, ACCENT, AMBER]
    for ser, c in zip(ch.plots[0].series, cols):
        ser.format.line.color.rgb = c
        ser.format.line.width = Pt(2.5)
    ch.plots[0].series[2].format.line.width = Pt(1.5)
    ch.series[2].format.line.dash_style = None  # dashed 미지원 대비 얇게만
    stat(s, 9.0, 2.2, 3.9, "0.909091", "두 곡선의 공통 도착점 = 10/11\n(유도는 7회차 πQ=0)", color=AMBER, size=30, lsize=13)
    tx(s, 9.0, 3.9, 3.9, 2.6,
       "읽는 법\n\n•  파랑(작동 시작): 1에서 출발해 내려옴\n•  초록(고장 시작): 0에서 출발해 올라감\n•  점선(기준): 10/11 = 0.909091\n\n약 50h부터 두 곡선이 기준선과 겹칩니다.\n25장에서 적어둔 예측의 답 — 같아진다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "데이터: lectures/lecture01/results/curve_up·down_stdout.txt — Mercury 6.2 CLI 실행값(0–60h, 1h 간격 61점)")
    note(s, "25장 예측 회수. '같아진다'가 정답. 왜 10/11인지는 7회차에 유도 — 오늘은 수렴 사실만.")

def s53(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 53, "G", "검산 — 기준값과 실행값 대조", "오늘 결과 검증 ②")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값(손계산)", "실제 실행값(Mercury)", "절대 오차"],
        ["고장 시작, t=10h", "0.606481", "0.606480812", "2.0×10⁻⁷"],
        ["작동 시작, t=10h", "0.939352", "0.939351948", "5×10⁻⁸"],
        ["t=200h 수렴값(양쪽)", "10/11 = 0.909091", "0.909091003 / 0.909090912", "< 1×10⁻⁷"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.6,2.8,3.6,1.7], size=12.5, row_h=0.62, bold_col0=True)
    tx(s, 0.55, 4.6, 12.2, 0.5, "기준값 계산 방법(요약) — 고장 시작 t의 작동 확률은 0.909091 − 0.909091·e^(−0.11t).",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 5.15, 12.2, 1.2,
       "지수의 전개·유도는 배우지 않았으므로 오늘은 두 가지로 검산합니다.\n① 경계값 — t=0에서 1(작동 시작)·0(고장 시작), t가 크면 두 값이 같아짐. ② 정밀도 — Mercury transient 기본 정밀도 10⁻⁷과 오차 크기가 일치.\n정상상태 확률 10/11의 유도(πQ=0 풀기)는 7회차에서 직접 합니다.",
       size=13, color=MUTED, leading=1.4)
    footer(s, "검산 관례(계획서): 수치해석은 기준값과 절대 오차를 기록하고, 출력 정밀도에 맞춰 허용오차를 정한다.")
    note(s, "0.11 = λ+μ = 1/100 + 1/10. 식을 다 설명하진 않되 '이런 폼이다'만 보여줌(2회차 예고).")

# ---------- H. 마무리 ----------
def s54(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 54, "H", "완성 모델·입력값 요약", "다음 회차에 이 파일로 이어갑니다")
    rows = [
        ["구성", "이름", "설정", "비고"],
        ["place", "Up / Down", "marking 1 / 0 (작동 시작 기준)", "고장 시작은 (0,1)"],
        ["timed transition", "Fail / Repair", "Exponential, delay 100 / 10 (h)", "Priority 1, SSS 기본"],
        ["arc", "4개", "Up→Fail→Down, Down→Repair→Up", "multiplicity 1"],
        ["지표", "avail", "P{#Up=1}", "작동 확률"],
        ["실행", "transient (CLI)", "Uniformization, 관찰 1–200h", "정밀도 10⁻⁷"],
        ["결과", "수렴값 0.909091", "두 시작 모두 동일 도착점", "기준값 10/11과 일치"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.6,1.7,3.4,2.2], size=11.5, row_h=0.56, bold_col0=True)
    draw_pn(s, 9.15, 2.0, s=0.62, up=1, down=0, names=True)
    rect(s, 8.95, 4.35, 3.9, 2.15, fill=TINT, round_=0.05)
    tx(s, 9.2, 4.55, 3.4, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.2, 4.98, 3.45, 1.4,
       "GUI: single_machine.xml (직접 작성)\nCLI: lectures/lecture01/results/\n  · single_machine_up_start.mry\n  · single_machine_down_start.mry\n  · *_stdout.txt (실행 원본)",
       size=11, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 6.0, 8.15, 0.75,
       "다음 2회차 예고 — delay 100/10을 전이율 0.01/h·0.1/h로 환산하고, 두 전이가 경쟁하는 모델의\n'첫 발화 확률'을 구합니다. 오늘 만든 모델에 정의 하나를 추가하는 것으로 시작합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표 = 과제 1 '실행 기록' 제출 양식의 기초. 파일명·경로 그대로 제출하게 안내.")

def s55(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "1회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "55 / 55", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "Fail의 Delay를 100에서 200으로 늘리면\n수렴값 0.909091은 어떻게 될까?",
         "올라간다 — 평균 작동이 길어져 작동 비중이 커진다.\n기준값 20/21 = 0.952381 (7회차에 직접 확인)."),
        ("Q2", "Up과 Down의 marking을 모두 0으로 두면\nToken Game은 어떤 모습이 될까?",
         "초록 전이가 하나도 없다. 활성 조건(#Up≥1, #Down≥1)을\n어느 쪽도 만족 못 해 발화가 일어나지 않는다(43장)."),
        ("Q3", "Up→Fail arc를 실수로 지우면\n모델은 어떻게 될까?",
         "Fail이 영구히 비활성. 토큰은 Up에 갇히고 marking은\n(1,0)에서 변하지 않는다 — 토큰 합 검사(46장)로도 발견 가능."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*4.05
        y = 1.55 + (i//3)*2.95
        rect(s, x, y, 3.7, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.2, 1.1, q, size=14, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.25, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 5.6, 11.6, 0.9,
       "과제 ① — 오늘 만든 모델로 marking (0,0), (1,1)을 각각 시도하고 Token Game 관찰 기록 제출  ·  과제 ② — 25장 예측과 52장 결과를 한 문단으로 정리",
       size=12, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "해설은 덱 안에 포함(계획서 원칙). Q1은 7회차, Q2·Q3은 Token Game으로 직접 확인하는 과제로 연결.")
