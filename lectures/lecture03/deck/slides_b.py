# -*- coding: utf-8 -*-
"""3회차 슬라이드 26–50번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GREEN_D = RGBColor(0x14, 0x6A, 0x3A)

def _res(name):
    """results/<name>_stdout.txt 의 RESULT, 행 파싱 → [(t, v...)]"""
    out = []
    for ln in open(os.path.join(RUN, "results", name + "_stdout.txt")):
        if ln.startswith("RESULT,"):
            parts = ln.strip().split(",")
            out.append(tuple(float(x) for x in parts[2:]))
    return out

def _raw(name, keys=()):
    """stdout 원본 행(RESULT, 로 시작) 그대로 — keys 있으면 해당 t 문자열만."""
    lines = []
    for ln in open(os.path.join(RUN, "results", name + "_stdout.txt")):
        ln = ln.rstrip("\n")
        if ln.startswith("RESULT,"):
            if not keys or any(("," + k + ",") in ln for k in keys):
                lines.append(ln)
    return lines

def _branch_net(s, x, y, w, h, ready=1, choice=0, a=0, b=0, labels=True,
                place_d=0.62, size=11, c_txt=None, c_place=None, c_tok=None):
    """오늘의 분기 net 표준 배치 — 전이 라벨은 arc와 겹치지 않게 따로 그린다."""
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

# ---------- D. 모델 만들기(계속) ----------
def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "immediate 막대 다루기 — 회전과 메뉴", "모양은 바꿔도 뜻은 그대로")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig42_popup_menu.png", 0.6, 2.05, 4.3, 2.9)
    tx(s, 0.6, 5.0, 4.3, 0.3, "transition 우클릭 메뉴 (공식 매뉴얼 Figure 42)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    img_h(s, f"{FIG}/fig43_immediate_horizontal.png", 5.3, 2.05, 3.7, 2.9)
    tx(s, 5.3, 5.0, 3.7, 0.3, "가로로 회전한 immediate 전이 (Figure 43)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 9.4, 2.15, 3.4, 3.4, [
        ("Properties", "우클릭 → Properties로 속성 창 열기"),
        ("Rotation", "막대를 가로·세로로 회전 — arc는 자동 재조정"),
        ("왜 쓰나", "가로 막대는 위아래 분기(Fan-out) 표현에 그림이 깔끔"),
    ], size=12.5, gap=11)
    tx(s, 9.4, 5.05, 3.4, 0.9, "오늘 모델은 세로 막대 그대로\n써도 무방합니다 — 보기 편한 쪽으로.",
       size=11.5, color=MUTED, leading=1.25)
    tx(s, 0.55, 5.6, 12.2, 0.5,
       "요소를 지우려면 선택 후 Delete, 되돌리기는 Ctrl+Z — 1회차와 동일한 조작 규칙이 전이에도 그대로 적용됩니다.",
       size=12.5, color=TEXT)
    note(s, "Figure 42의 팝업 메뉴는 1회차 38장(arc 우클릭)과 같은 구조 — '모든 요소의 문은 우클릭' 관례 재확인.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "arc 연결과 완성", "화살표 6개 — 분기 구조가 완성됩니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["arc", "방향", "역할"],
        ["①②", "Ready → Arm → Choice", "준비 단계 (timed 경로)"],
        ["③", "Choice → GoA", "GoA 입력 — #Choice≥1이면 활성"],
        ["④", "GoA → A", "GoA 출력 — A로 배정"],
        ["⑤", "Choice → GoB", "GoB 입력 — GoA와 같은 place!"],
        ["⑥", "GoB → B", "GoB 출력 — B로 배정"],
    ]
    tbl(s, 0.55, 2.0, 6.4, rows, col_w=[0.8,2.5,3.1], size=12.5, row_h=0.5, bold_col0=True)
    rect(s, 0.55, 4.85, 6.4, 1.3, fill=GTINT, round_=0.05)
    tx(s, 0.8, 5.05, 5.9, 0.95,
       "핵심 — ③⑤가 같은 place(Choice)를 가리키는 것이 '분기'입니다. 2회차 경쟁 모델과\n구조가 같고, 경쟁 전이가 immediate로 바뀐 것만 다릅니다.",
       size=12.5, color=TEXT, leading=1.3)
    _branch_net(s, 7.5, 2.1, 5.3, 4.0, place_d=0.62, size=11)
    tx(s, 7.5, 5.95, 5.3, 0.4, "완성 — branch_weight.xml 로 저장 (Ctrl+S)",
       size=12.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
    note(s, "드래그 방식은 1회차 38장과 동일(place/transition 중심으로). 저장 후 25장 절차로 두 변형 복사.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "Token Game 켜기", "M0에서는 Arm만 초록입니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig98_token_game_on.png", 0.6, 2.0, 7.3, 4.2)
    tx(s, 0.6, 6.28, 7.3, 0.3, "Token Game On (공식 매뉴얼 Figure 98) — 활성 전이가 초록으로 강조",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 8.35, 2.1, 4.5, 3.6, [
        ("M0 = (1,0,0,0)", "활성은 Arm 하나 — GoA·GoB는 #Choice=0이라 비활성"),
        ("Arm 더블클릭", "토큰이 Choice로 이동 — 이 순간 초록이 GoA·GoB 둘로 옮겨감"),
        ("18장 질문 회수", "GoA 직접 발화는 불가 — 활성 조건이 Choice 토큰"),
        ("다음 장", "Choice에서 벌어지는 일을 표로 정리"),
    ], size=13, gap=11)
    note(s, "매뉴얼 예시 모델이지만 '초록=활성' 규칙 동일. 우리 모델에서 Arm 발화 직후 초록 2개를 반드시 보여줄 것.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "Token Game — Choice는 스쳐 지나갑니다", "18장 종이 연습의 화면 버전")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["단계", "marking", "활성(초록)", "관찰 포인트"],
        ["시작", "(1,0,0,0)", "Arm", "timed 1개만 활성"],
        ["Arm 발화", "(0,1,0,0)", "GoA·GoB", "초록 2개 — 선택은 우리 손에"],
        ["GoA 발화", "(0,0,1,0)", "없음", "A 흡수 — 끝"],
        ["(되돌리기)", "Undo → (0,1,0,0)", "GoA·GoB", "GoB도 선택해 볼 수 있음"],
        ["GoB 발화", "(0,0,0,1)", "없음", "B 흡수 — 끝"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.2,1.8,1.6,3.0], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 8.45, 2.0, 4.35, 2.5, fill=ATINT, round_=0.05)
    tx(s, 8.7, 2.22, 3.85, 0.4, "Token Game의 한계", size=13.5, bold=True, color=AMBER)
    tx(s, 8.7, 2.66, 3.9, 1.7,
       "어느 쪽이 더 자주 선택되는지는\n보여주지 않습니다 — 발화를\n사람이 고르기 때문입니다.\n\n분기 '확률'은 해석 실행(32장~)의 몫.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 8.45, 4.75, 4.35, 1.55, fill=TINT, round_=0.05)
    tx(s, 8.7, 4.95, 3.85, 0.4, "vanishing 체험", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.7, 5.38, 3.9, 0.85,
       "Choice에 토큰이 보여도 그 상태에\n'시간'은 흐르지 않습니다 — 실제 계산에서\n머무는 곳은 Ready·A·B뿐(9장).",
       size=12, color=TEXT, leading=1.3)
    note(s, "2회차 25장 'Token Game은 순서 검증 도구' 원칙의 immediate 버전. Undo로 양쪽 분기 모두 시연.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "GUI 모델과 CLI 모델은 같은 모델", "immediate의 .mry 문법")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["모델 요소", "GUI(.xml)에서", "CLI(.mry) 텍스트에서"],
        ["place Ready, marking 1", "Place Properties 창", "place Ready(tokens=1);"],
        ["timed Arm, 평균 1h", "Timed Transition Properties", "timedTransition Arm(..., delay=1);"],
        ["immediate GoA, w=1", "Immediate Transition Properties", "immediateTransition GoA(..., weight=1);"],
        ["priority 지정", "같은 속성 창 Priority", "..., weight=3, priority=2);"],
        ["해석 실행", "Transient Analysis 창", "metric pa = transientAnalysis(...);"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[2.9,3.6,5.7], size=12, row_h=0.62, bold_col0=True)
    tx(s, 0.55, 5.85, 12.2, 0.9,
       "immediate는 timed에서 delay·serverType가 빠지고 weight(·priority)가 들어간 한 줄입니다.\n"
       "다음 장에서 오늘의 세 모델 중 branch_weight.mry 전문을 그대로 봅니다 — 나머지 둘은 weight·priority 숫자만 다릅니다.",
       size=13, color=MUTED, leading=1.35)
    footer(s, "CLI 실행기: java -jar Mercury6.2.jar -cli model.mry — 1회차에서 본 GUI↔CLI 대응과 동일한 구조")
    note(s, "inhibitors=[...] 키워드는 4회차에 도입. 오늘 문법의 새 키워드는 immediateTransition·weight·priority 세 가지.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "실제 실행 — 모델 파일과 명령", "branch_weight.mry 전문")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.3, 4.35, [
        [("SPN BranchW {", "E8EDF2")],
        [(" place Ready(tokens=1);", "E8EDF2")],
        [(" place Choice(tokens=0);", "E8EDF2")],
        [(" place A(tokens=0);", "E8EDF2")],
        [(" place B(tokens=0);", "E8EDF2")],
        [(" timedTransition Arm(inputs=[Ready], outputs=[Choice], delay=1);", "E8EDF2")],
        [(" immediateTransition GoA(inputs=[Choice], outputs=[A], ", "7FD1A8")],
        [("    weight=1);", "7FD1A8")],
        [(" immediateTransition GoB(inputs=[Choice], outputs=[B], ", "7FD1A8")],
        [("    weight=3);", "7FD1A8")],
        [(" metric pa = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#A=1}\");", "E8EDF2")],
        [(" metric pb = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#B=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("evalTime=1.0;", "E8EDF2")],
        [("main {", "E8EDF2")],
        [(" for evalTime in [1.0,2.0,5.0,10.0,20.0] {", "E8EDF2")],
        [("  pa = solve(BranchW,pa);", "E8EDF2")],
        [("  pb = solve(BranchW,pb);", "E8EDF2")],
        [("  println(\"RESULT,bw,\"..evalTime..\",\"..pa..\",\"..pb);", "E8EDF2")],
        [(" }", "E8EDF2")],
        [("}", "E8EDF2")],
    ], size=10, title="branch_weight.mry (실제 파일 전문)")
    code_block(s, 8.15, 1.95, 4.65, 2.2, [
        [("$ java -jar Mercury6.2.jar \\", "8FA8BC")],
        [("    -cli branch_weight.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,bw,1,0.15803013500000002,", "E8EDF2")],
        [("  0.474090418", "E8EDF2")],
    ], size=10, title="실행 명령과 출력 시작")
    tx(s, 8.15, 4.35, 4.65, 2.0,
       "지표식 P{#A=1}, P{#B=1}\n— 관찰 시각 t에 A(또는 B)에\n  토큰이 있을 확률.\n\n관찰 시점 1·2·5·10·20 h.\n동봉 Java 8 환경에서 실제로\n돌린 출력입니다.",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "실행 기록: lectures/lecture03/results/ (모델 3종·stdout 원본 보존)")
    note(s, "초록 강조 = 오늘의 핵심 두 줄(immediateTransition weight). branch_equal은 weight=1,1 — branch_priority는 GoB에 priority=2 추가가 전부.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 결과 ① — 가중치 1:3", "P{#A=1}, P{#B=1} · branch_weight · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["시점 t (h)", "P{#A=1} 실측", "P{#B=1} 실측", "읽는 법"]]
    data = _res("branch_weight")
    comments = {1: "아직 Ready인 경우 많음", 5: "거의 수렴", 20: "1/4 · 3/4 도달"}
    for t, pa, pb in data:
        rows.append([f"{t:.0f}", f"{pa:.6f}", f"{pb:.6f}", comments.get(int(t), "")])
    tbl(s, 0.55, 1.95, 6.7, rows, col_w=[1.2,1.7,1.7,2.4], size=12, row_h=0.44, bold_col0=True)
    stat(s, 7.7, 2.1, 5.0, "0.25 · 0.75", "t=20 수렴값 = 1/4 · 3/4 (14장 손계산)",
         color=ACCENT, size=30, lsize=13)
    code_block(s, 7.7, 3.6, 5.1, 2.5, ["EIC"] + _raw("branch_weight", ["20"]),
               size=10.5, title="stdout 원본 발췌 (실제 출력)")
    tx(s, 7.7, 6.25, 5.1, 0.5, "표는 6자리 반올림, 코드블록은 원본 그대로 — t=20 원본은 0.249999875 / 0.750000124",
       size=11, color=MUTED)
    tx(s, 0.55, 5.0, 6.7, 1.6,
       "해석 — 두 확률이 시간이 지나며 1/4·3/4로 다가갑니다. 처음에 작은 이유는 작업이\n아직 Ready(Arm 발화 전)에 남아 있기 때문이고, e^(−t)가 0으로 줄며 사라집니다.\n14장의 예약값을 실행이 그대로 확인했습니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "표 값은 results/branch_weight_stdout.txt 원본을 6자리 반올림. '0.250000'의 진짜 값이 0.249999875임을 코드블록으로 보여주는 것이 포인트.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "검산 — 기준값과 실행값 대조", "손계산 (1/4)(1−e^(−t)) vs Mercury")
    chip(s, 0.55, 1.62, "기준값")
    rows = [["시점", "지표", "기준값(손계산)", "실측(Mercury)", "|오차|"]]
    for t, idx, ref, meas in [
        (1, "P{#A=1}", 0.25*(1-math.exp(-1)), 0.158030135),
        (1, "P{#B=1}", 0.75*(1-math.exp(-1)), 0.474090418),
        (5, "P{#A=1}", 0.25*(1-math.exp(-5)), 0.248315485),
        (5, "P{#B=1}", 0.75*(1-math.exp(-5)), 0.744946573),
        (20, "P{#A=1}", 0.25*(1-math.exp(-20)), 0.249999875),
        (20, "P{#B=1}", 0.75*(1-math.exp(-20)), 0.750000124),
    ]:
        err = abs(ref - meas)
        rows.append([f"t={t}", idx, f"{ref:.9f}", f"{meas:.9f}", f"{err:.1e}"])
    tbl(s, 0.55, 2.0, 9.0, rows, col_w=[0.9,1.3,2.2,2.2,1.3], size=12, row_h=0.46, bold_col0=True)
    tx(s, 0.55, 5.5, 9.0, 0.5, "기준값 계산 — P(A,t) = (1/4)(1−e^(−t)), P(B,t) = (3/4)(1−e^(−t)) (15장 유도)",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 5.8, 9.0, 1.0,
       "판정 — 모든 시점에서 절대 오차가 1.3×10⁻⁷ 이하입니다. Mercury transient 수치해석(Uniformization)의\n기본 정밀도와 일치하는 크기이므로, 실행값은 손계산 기준값과 일치한다고 결론 내립니다.\nt=20의 오차(≈1.2×10⁻⁷)도 유한 시간 탓이 아닙니다 — e^(−20)의 몫은 5×10⁻¹⁰뿐이고 나머지는 수치해석 오차입니다.",
       size=12.5, color=MUTED, leading=1.35)
    rect(s, 9.85, 2.0, 2.95, 3.0, fill=GTINT, round_=0.05)
    tx(s, 10.1, 2.25, 2.5, 0.4, "대조 관례", size=13.5, bold=True, color=GREEN_D)
    tx(s, 10.1, 2.7, 2.55, 2.1,
       "① 손계산 기준값을 먼저 적는다\n② 실행값과 자릿수를 맞춰 나란히\n③ 오차가 정밀도 안이면 일치 판정\n\n(계획서 검산 관례)",
       size=12, color=TEXT, leading=1.4)
    note(s, "실측 열은 원본에서 9자리까지 표기(전체 원본은 0.15803013500000002 형태). t=20 오차는 '유한 시간의 몫을 계산해 빼 본다'는 2회차 36장의 방법으로 설명.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "실행 노트 — 왜 t=20의 transient로 읽나", "stationaryAnalysis의 즉시 전이 버그와 이 패키지의 관례")
    chip(s, 0.55, 1.62, "실행값")
    rect(s, 0.55, 1.95, 7.5, 1.55, fill=WHITE, line=AMBER, lw=1.4, round_=0.05)
    tx(s, 0.85, 2.15, 7.0, 0.35, "무슨 일이 있나 (학생 설명용)", size=13.5, bold=True, color=AMBER)
    tx(s, 0.85, 2.55, 7.05, 0.85,
       "이 모델처럼 immediate 전이가 분기하는 net에서 Mercury CLI의 stationaryAnalysis는\n분기 확률을 계산하지 않고 한쪽으로 결정적으로 처리해 버립니다(버그).",
       size=12.5, color=TEXT, leading=1.3)
    code_block(s, 0.55, 3.7, 7.5, 1.5, [
        [("$ # 같은 모델에 stationaryAnalysis를 쓰면 —", "8FA8BC")],
        [("RESULT,bws,0,0,1      # 1/4·3/4가 아니라 한쪽(0, 1)만 나온다", "F2B0A0")],
        [("$ # 그래서 이 패키지는 t를 크게 잡은 transient로 읽는다 — t=20:", "8FA8BC")],
        [("RESULT,bw,20,0.249999875,0.750000124", "7FD1A8")],
    ], size=10.5, title="버그 증상과 대처 (실제 출력)")
    bullets(s, 0.55, 5.4, 7.5, 1.3, [
        ("관례", "분기 확률은 transient에서 t를 충분히 크게(오늘은 20) 잡아 읽습니다"),
        ("근거", "t=20 실측 0.249999875·0.750000124 — 1/4·3/4에 오차 1.2×10⁻⁷로 수렴"),
        ("교훈", "도구의 출력도 검산 대상 — 기준값 대조(33장)가 이런 결함을 드러냈습니다"),
    ], size=12, gap=7)
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 8.45, 2.1, 4.35, 3.0)
    tx(s, 8.45, 5.2, 4.35, 0.3, "Transient Analysis 창(매뉴얼 Figure 94) — Time을 크게 두고 Run",
       size=10, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 8.45, 5.6, 4.35, 1.1,
       "GUI에서도 마찬가지 — Transient 창의 Time에\n20을 넣고 실행한 뒤 P{#A=1}을 읽으면\nCLI와 같은 값을 얻습니다.",
       size=12, color=MUTED, leading=1.3)
    note(s, "실측 증거: 동일 net에 stationaryAnalysis(method=direct)를 돌리면 (0, 1)이 출력됨을 확인함(패키지 제작 중 기록). "
            "버그는 분기 비율 무시·한쪽 확정. 학생에게는 '도구를 믿되 확인한다' 관행으로 전달.")
    footer(s, "e^(−20) ≈ 2×10⁻⁹ — t=20이면 남은 확률이 10⁻⁹ 단위로 사라져 사실상 정상상태")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "실행 결과 ② — 가중치 1:1", "branch_equal · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["시점 t (h)", "P{#A=1} 실측", "P{#B=1} 실측", "읽는 법"]]
    comments = {1: "양쪽 완전히 같음", 5: "거의 수렴", 20: "1/2 · 1/2 도달"}
    for t, pa, pb in _res("branch_equal"):
        rows.append([f"{t:.0f}", f"{pa:.6f}", f"{pb:.6f}", comments.get(int(t), "")])
    tbl(s, 0.55, 1.95, 6.7, rows, col_w=[1.2,1.7,1.7,2.4], size=12, row_h=0.5, bold_col0=True)
    stat(s, 7.7, 2.1, 5.0, "0.499999999", "t=20 실측 — 1/2에 오차 10⁻⁹로 수렴",
         color=PRIMARY, size=27, lsize=13)
    code_block(s, 7.7, 3.6, 5.1, 1.9, ["EIC"] + _raw("branch_equal"),
               size=10.5, title="stdout 원본 (실제 출력)")
    tx(s, 7.7, 5.65, 5.1, 0.9,
       "16장 손계산 (1/2)(1−e^(−t))와 대조 —\nt=1: 0.316060 / t=5: 0.496631.\n2회차 '같으면 1/2' 결론의 immediate 버전 확인.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 4.75, 6.7, 1.8,
       "해석 — weight 1:1은 균등 분기입니다. 모든 시점에서 두 확률이 소수 9자리까지 같으며,\n값 자체는 1:3 모델과 같은 e^(−t) 곡선에 1/2를 곱한 형태입니다.\n분기 비율만 바꿨을 뿐 시간 스케일은 전혀 변하지 않았습니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "'시간 스케일은 weight와 무관' — 38장에서 세 모델의 P(A)+P(B)가 같음으로 재확인.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "실행 결과 ③ — 우선순위 독식", "branch_priority · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["시점 t (h)", "P{#A=1} 실측", "P{#B=1} 실측", "읽는 법"]]
    comments = {1: "A는 영원히 0", 5: "B만 존재", 20: "0 · 1 확정"}
    for t, pa, pb in _res("branch_priority"):
        rows.append([f"{t:.0f}", f"{pa:.6f}", f"{pb:.6f}", comments.get(int(t), "")])
    tbl(s, 0.55, 1.95, 6.7, rows, col_w=[1.2,1.7,1.7,2.4], size=12, row_h=0.5, bold_col0=True)
    stat(s, 7.7, 2.1, 5.0, "0 · 1", "weight 1:3이 완전히 무시된 결과",
         color=AMBER, size=34, lsize=13)
    code_block(s, 7.7, 3.6, 5.1, 1.9, ["EIC"] + _raw("branch_priority"),
               size=10.5, title="stdout 원본 (실제 출력)")
    tx(s, 7.7, 5.65, 5.1, 0.9,
       "17장 예약과 일치 — P{#A=1}은 모든 시점 0,\nP{#B=1}(t) = 1−e^(−t) (t=1 기준값 0.632121\nvs 실측 0.632121).",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 4.75, 6.7, 1.8,
       "해석 — GoB의 priority 2가 GoA를 후보에서 밀어냈습니다. weight 1:3은 처음부터 없던 값이 됩니다.\n"
       "'확률적 모델'이 한 순간의 설정으로 결정적 모델로 바뀌는 것을 세 값(0과 1−e^(−t))이 보여줍니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "t=1 P{#B=1}=0.632120557 = 1−e^(−1)=0.632120559와 오차 2×10⁻⁹ — Arm 통과 확률은 세 모델 공통임도 짚기.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "세 모델 한눈에 — P{#A=1} 곡선", "균등·비율·독식이 같은 축에서 갈라집니다")
    chip(s, 0.55, 1.62, "실행값")
    chart_data = XyChartData()
    for nm, f in [("가중치 1:3 (branch_weight)", "branch_weight"),
                  ("가중치 1:1 (branch_equal)", "branch_equal"),
                  ("priority 2 (branch_priority)", "branch_priority")]:
        ser = chart_data.add_series(nm)
        for row in _res(f):
            ser.add_data_point(row[0], row[1])
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), chart_data)
    ch = gf.chart
    ch.has_title = False
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM
    ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11.5)
    va = ch.value_axis
    va.minimum_scale = 0.0; va.maximum_scale = 0.6
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2, 0xE8, 0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#A=1} (A 배정 확률)"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c in zip(ch.plots[0].series, [PRIMARY, ACCENT, AMBER]):
        ser.format.line.color.rgb = c
        ser.format.line.width = Pt(2.5)
    stat(s, 9.0, 2.2, 3.9, "1/4 · 1/2 · 0", "t→∞의 세 도착점 — 0.25, 0.5, 0",
         color=PRIMARY, size=25, lsize=13)
    tx(s, 9.0, 3.85, 3.9, 2.6,
       "읽는 법\n\n•  초록(1:1): 0.5로 올라감\n•  파랑(1:3): 0.25로 올라감\n•  주황(priority): 처음부터 0\n\n세 곡선의 '모양'(올라가는 속도)은\n같습니다 — 시간 스케일은 Arm이\n정하고, 도착점만 weight·priority가\n정합니다.",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "데이터: lectures/lecture03/results/branch_{weight,equal,priority}_stdout.txt — Mercury 6.2 CLI 실측")
    note(s, "차트 축 상한 0.6 — 1:1 곡선(0.5)이 잘 보이도록. '같은 시간축·다른 도착점'이 이 장의 한 문장 요약.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "곡선의 공통 뼈대 — P(A)+P(B)", "세 모델 모두 1−e^(−t)를 따릅니다")
    chip(s, 0.55, 1.62, "실행값")
    bw = {int(t): (pa, pb) for t, pa, pb in _res("branch_weight")}
    be = {int(t): (pa, pb) for t, pa, pb in _res("branch_equal")}
    bp = {int(t): (pa, pb) for t, pa, pb in _res("branch_priority")}
    rows = [["시점 t (h)", "1:3 모델 합", "1:1 모델 합", "priority 합", "기준 1−e^(−t)"]]
    for t in (1, 5, 20):
        rows.append([str(t),
                     f"{sum(bw[t]):.6f}", f"{sum(be[t]):.6f}", f"{sum(bp[t]):.6f}",
                     f"{1-math.exp(-t):.6f}"])
    tbl(s, 0.55, 2.0, 7.5, rows, col_w=[1.2,1.6,1.6,1.6,1.6], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 0.55, 4.5, 7.5, 1.7, fill=GTINT, round_=0.05)
    tx(s, 0.8, 4.7, 7.0, 0.4, "이 표가 말하는 것", size=13.5, bold=True, color=GREEN_D)
    tx(s, 0.8, 5.15, 7.05, 0.95,
       "어느 모델에서든 'A든 B든 배정이 끝났을 확률'은 똑같이 1−e^(−t)입니다.\n"
       "weight·priority는 이미 배정된 확률 1−e^(−t)을 어떻게 나눌지만 정합니다.",
       size=12.5, color=TEXT, leading=1.3)
    bullets(s, 8.35, 2.1, 4.5, 3.6, [
        ("검산 방법", "실행 결과의 두 확률을 더해 1−e^(−t)와 비교"),
        ("남은 확률", "1 − (합) = e^(−t) — 아직 Ready에 있는 경우"),
        ("9장 회수", "Choice에 머무는 확률은 0 — vanishing 상태라 시간이 안 흐름"),
    ], size=13, gap=11)
    note(s, "t=1: 세 모델 합 모두 0.632121 = 1−e^(−1). 'Choice 체류확률 0'의 실측적 의미 — vanishing 개념 회수 장.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "검산 종합 — 세 모델 × 기준값", "오늘 실행값 전체 대조표")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["모델", "지표", "기준값(t→∞)", "실측(t=20)", "|오차|"],
        ["branch_weight", "P{#A=1}", "1/4 = 0.25", "0.249999875", "1.2×10⁻⁷"],
        ["branch_weight", "P{#B=1}", "3/4 = 0.75", "0.750000124", "1.2×10⁻⁷"],
        ["branch_equal", "P{#A=1}=P{#B=1}", "1/2 = 0.5", "0.499999999", "1×10⁻⁹"],
        ["branch_priority", "P{#A=1}", "0", "0", "0"],
        ["branch_priority", "P{#B=1}", "1", "0.999999999", "1×10⁻⁹"],
    ]
    tbl(s, 0.55, 2.0, 9.4, rows, col_w=[2.2,2.0,1.8,1.9,1.4], size=12, row_h=0.5, bold_col0=True)
    rect(s, 10.15, 2.0, 2.65, 3.5, fill=TINT, round_=0.05)
    tx(s, 10.4, 2.25, 2.2, 0.4, "판정", size=13.5, bold=True, color=PRIMARY)
    tx(s, 10.4, 2.7, 2.25, 2.6,
       "전 항목 오차\n10⁻⁷ 이하 —\n\n세 모델 모두\n손계산과 일치.\n\n예측(14·16·17장)\n→ 실행 → 대조의\n사이클 완성.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.15, 9.4, 0.5, "기준값 출처 — 14장(1/4·3/4), 16장(1/2), 17장(0·1)의 손계산", size=13, bold=True, color=INK)
    tx(s, 0.55, 5.65, 9.4, 1.0,
       "이 표를 과제 '실행 기록' 양식의 뼈대로 씁니다 — 모델 파일명, 지표, 기준값, 실측, 오차 다섯 열이\n기본 열입니다. 채점자가 표만 보고 재현할 수 있어야 완성된 기록입니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "실측 열은 원본 자릿수 그대로. '기준값(t→∞)'과 '실측(t=20)'의 자릿수 차이가 곧 수렴 오차임을 설명.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "marking·토큰 보존 검증", "오늘 결과 검증 — 확률 합과 발화 보존")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["발화", "#Ready", "#Choice", "#A+#B", "합"],
        ["Arm", "−1", "+1", "0", "1 → 1 (보존)"],
        ["GoA", "0", "−1", "+1", "1 → 1 (보존)"],
        ["GoB", "0", "−1", "+1", "1 → 1 (보존)"],
    ]
    tbl(s, 0.55, 2.0, 6.6, rows, col_w=[1.1,1.2,1.3,1.4,1.6], size=13, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 4.15, 6.5, 2.2, [
        ("확률 버전", "모든 시각에서 P(Ready) + P(A) + P(B) = 1 — Choice는 0"),
        ("실측 검산법", "1 − P{#A=1} − P{#B=1} = e^(−t) = P(Ready) — 38장 표로 확인"),
        ("2·3회차 공통", "토큰 합 보존은 모델 구조(소비=생성)가 보장"),
    ], size=13, gap=10)
    rect(s, 7.5, 2.0, 5.3, 3.3, fill=GTINT, round_=0.05)
    tx(s, 7.75, 2.25, 4.8, 0.4, "vanishing의 확률 읽기", size=13.5, bold=True, color=GREEN_D)
    tx(s, 7.75, 2.7, 4.85, 2.5,
       "P{#Choice=1}을 지표로 넣고 실행하면?\n\n모든 시점에서 0이 나옵니다 — Choice는\n즉시 전이가 활성인 vanishing marking이라\n시간을 전혀 차지하지 않기 때문입니다.\n(9장 정의의 실행 버전)",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "질문 나오면 직접 지표를 추가해 확인시켜도 좋음 — P{#Choice=1}=0은 6회차 vanishing 제거의 예고.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "해석 정리", "오늘의 세 가지 규칙이 결과를 만든 방식")
    cards = [
        ("weight = 비율", "1:3 → 1/4·3/4\n1:1 → 1/2·1/2\n", "같은 우선순위 안에서\n남은 확률을 나누는 몫", TINT, PRIMARY),
        ("priority = 독식", "GoB p=2 → 0 · 1\n", "후보에서 밀어내고\nweight를 무효화", ATINT, AMBER),
        ("immediate = 시간 0", "P(A)+P(B) = 1−e^(−t)\n(세 모델 공통)\n", "시간 스케일은 timed(Arm)이\n온전히 담당", GTINT, GREEN_D),
    ]
    for i, (t, mid, d, tint, c) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 1.9, 3.8, 2.9, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.1, 3.4, 0.45, t, size=17, bold=True, color=c)
        tx(s, x+0.25, 2.65, 3.4, 0.75, mid, size=14, bold=True, color=INK, font=FM, leading=1.3)
        tx(s, x+0.25, 3.7, 3.45, 0.9, d, size=12.5, color=TEXT, leading=1.3)
    rect(s, 0.55, 5.1, 12.25, 1.15, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.3, 11.7, 0.75,
       "한 문장 — '정책의 분기(immediate)는 시간을 더하지 않고, 이미 도착한 확률 1−e^(−t)를 weight 비율(또는 priority 순서)로 나눕니다.'\n"
       "이 관점은 다음 회차(조건부 분기)와 6회차(CTMC 축약) 내내 재사용됩니다.",
       size=13.5, bold=True, color=INK, leading=1.35)
    note(s, "정리 3카드. 38장 표가 '시간 0' 카드의 근거 — 세 모델의 합이 동일한 것이 그 증거.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "비교 표 — 무엇을 바꿨고 무엇이 달라졌나", "같은 net, 속성 하나씩 (t=20 실측)")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["모델", "바꾼 것", "P{#A=1}", "P{#B=1}", "분기 성질"],
        ["branch_weight", "(기준) w 1:3", "0.249999875", "0.750000124", "확률적 1:3"],
        ["branch_equal", "w 3 → 1", "0.499999999", "0.499999999", "확률적 1:1"],
        ["branch_priority", "GoB p 1 → 2", "0", "0.999999999", "결정적 B"],
    ]
    tbl(s, 0.55, 2.0, 8.6, rows, col_w=[1.9,1.6,1.8,1.8,1.6], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 9.35, 2.0, 3.45, 3.2, fill=ATINT, round_=0.05)
    tx(s, 9.6, 2.25, 2.95, 0.4, "읽는 요령", size=13.5, bold=True, color=AMBER)
    tx(s, 9.6, 2.7, 3.0, 2.3,
       "① 바꾼 열이 한 줄뿐인지\n    확인 — 요인 분리\n② 값의 합이 1인지 확인\n③ 성질 열로 규칙 대음\n\n(예측 문제도 이 순서로)",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.85, 8.6, 1.3,
       "세 실행의 P{#A=1}+P{#B=1}은 모두 0.9999999…로 같습니다(38장). 다른 것은 '나눈 몫'뿐입니다.\n"
       "weight 3→1은 B의 몫을 3/4에서 1/2로 줄였고, priority 2는 몫 나누기 자체를 없앴습니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "F섹션 첫 장 — '조건 하나 변경해 재실행' 비교 구조의 정형. 실측값은 세 stdout의 t=20 행.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "분기 규칙의 스펙트럼", "균등 ← 비율 → 독식, 그리고 조건(다음 회차)")
    spec = [
        ("균등", "1:1", "0.5 · 0.5", "특별한 근거 없이 대등", TINT, PRIMARY),
        ("비율", "1:3 (9:1 등)", "1/4 · 3/4", "정량 정책 — 부하 배분", TINT, PRIMARY),
        ("순위", "priority 2", "0 · 1", "정성 정책 — 주/예비 경로", ATINT, AMBER),
        ("조건", "inhibitor·guard", "조건마다 0 또는 비율", "4회차 — 상태 의존 분기", GTINT, GREEN_D),
    ]
    for i, (nm, setg, val, d, tint, c) in enumerate(spec):
        x = 0.55 + i*3.15
        rect(s, x, 2.0, 2.9, 2.9, fill=tint, round_=0.06)
        tx(s, x+0.2, 2.2, 2.5, 0.4, nm, size=16, bold=True, color=c)
        tx(s, x+0.2, 2.65, 2.55, 0.4, setg, size=12.5, bold=True, color=INK, font=FM)
        tx(s, x+0.2, 3.1, 2.55, 0.4, val, size=13, color=TEXT, font=FM)
        tx(s, x+0.2, 3.6, 2.55, 1.1, d, size=11.5, color=MUTED, leading=1.25)
    tx(s, 0.55, 5.2, 12.2, 0.5,
       "오늘 세 가지(균등·비율·순위)를 실행으로 확인했습니다 — 네 번째 칸이 다음 회차의 주제입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.75, 12.2, 0.8,
       "선택 기준 — '정책을 숫자로 말할 수 있는가'가면 weight, '경로에 서열이 있는가'면 priority,\n'시스템 상태에 따라 달라지는가'면 4회차의 inhibitor·guard입니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "4회차 예고 슬라이드 겸 정리. inhibitor 예제(동일 net에서 Block 토큰 유무로 50/50 ↔ 0·1)를 살짝 언급만.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "weight와 priority는 다른 필드입니다", "'왜 항상 한쪽만 가죠?'를 고치는 순서")
    rows = [
        ["증상", "가능한 원인", "확인 위치", "고침"],
        ["한쪽으로만 분기", "priority가 다름", "Immediate Props → Priority", "같은 값(기본 1)으로"],
        ["비율이 이상함", "weight 합계 착오", "Weight 필드", "w/(w 합) 재계산"],
        ["발화 자체를 안 함", "활성 조건 미충족", "Token Game 초록", "입력 place marking"],
        ["timed가 안 넘어감", "delay 단위 혼동", "Timed Props → Delay", "시간 단위 h 재확인"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[2.5,2.6,3.3,3.0], size=12, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 5.4, 12.2, 0.5,
       "체크 순서 — 활성(Token Game) → priority → weight → delay. 위에서부터 30초씩이면 전부 확인됩니다.",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 5.95, 12.2, 0.8,
       "기억할 규칙 — priority가 같아야 weight가 작동하고, immediate는 timed보다 항상 먼저 발화합니다(8장).\n"
       "이 두 문장이 immediate 전이의 사용 설명서 전부입니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "실무에서 가장 흔한 실수 = weight를 아무리 바꿔도 priority가 달라 효과 없음. 17장·36장 실측이 근거.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "예측 문제 — 가중치 9:1", "Mercury를 고치기 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. GoA의 weight를 1, GoB의 weight를 9로 바꾸면(비율 1:9, priority는 기본 1)\nt=20에서 P{#A=1}, P{#B=1}은 각각 얼마일까요?",
       size=20, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.85, 12.2, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.07, 11.6, 0.95,
       "힌트 — 14장과 같은 절차: 비율 1:9 → 합 10으로 정규화.\n곡선의 모양(1−e^(−t))은 변하지 않는다는 것도 함께 쓰세요.",
       size=14.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.55, 12.2, 0.8,
       "정답과 계산은 다음 장에서 — 수정 방법도 함께 보여 드립니다(파일 한 줄 고치기). 예측을 지금 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답: 1/10·9/10 → t=20에서 0.100000·0.900000 부근. '모양 불변'까지 쓴 학생에게 가점.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "F", "예측 회수 — 1/10 · 9/10", "속성 한 줄 고치고 다시 실행")
    chip(s, 0.55, 1.7, "예측")
    steps_calc(s, 0.55, 2.2, 5.9, [
        ("수정", "GoB weight 3 → 9\n(GUI 속성 창 한 필드)"),
        ("비율·정규화", "1:9 → 1/10, 9/10"),
        ("결과 식", "P(A,t) = (1/10)(1−e^(−t))\nP(B,t) = (9/10)(1−e^(−t))"),
        ("t=20 예측", "0.100000 · 0.900000\n(e^(−20) 무시)"),
    ], gap=1.02)
    code_block(s, 6.9, 2.2, 5.95, 2.3, [
        [("# branch_weight.mry 복사 후 한 줄만 수정", "8FA8BC")],
        [(" immediateTransition GoB(inputs=[Choice], outputs=[B],", "E8EDF2")],
        [("    weight=9);", "7FD1A8")],
        [("# 실행 → t=20 예상:", "8FA8BC")],
        [("RESULT,bw91,20,0.0999999...,0.9000000...", "E8EDF2")],
    ], size=10.5, title="예측 문제 모델 수정법")
    rect(s, 6.9, 4.7, 5.95, 1.45, fill=GTINT, round_=0.05)
    tx(s, 7.2, 4.9, 5.4, 0.4, "확인 방법(과제 ②)", size=13.5, bold=True, color=GREEN_D)
    tx(s, 7.2, 5.32, 5.45, 0.75,
       "모델을 복사해 weight=9로 고치고 31장 명령으로 실행해\nt=20 행을 0.1·0.9와 대조해 제출합니다.",
       size=12.5, color=TEXT, leading=1.3)
    tx(s, 0.55, 6.0, 5.9, 0.5, "곡선 모양은 37장 차트의 파랑 곡선을 0.1 높이로 낮춘 것과 같습니다.",
       size=12, color=MUTED)
    note(s, "과제로 실제 실행하게 함 — 예상 출력 행은 '...'로 표기한 예측임을 구분(실측 아님 명시).")

# ---------- G/H. 정리·마무리 ----------
def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "F", "확장 — 즉시 전이는 어디서 만나나", "다음 회차 예고: 조건부 분기")
    cards = [
        ("오늘", "정책 비율·순위", "weight 1:3 · priority 2\n→ 1/4·3/4, 0·1", TINT, PRIMARY),
        ("4회차", "조건부 분기", "inhibitor arc·guard로\n'상태에 따라' 갈라뜨리기", GTINT, GREEN_D),
        ("6회차", "CTMC 축약", "vanishing marking을 지워\n상태 그래프로 변환", ATINT, AMBER),
    ]
    for i, (tag, t, d, tint, c) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 1.9, 3.8, 2.6, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.1, 1.6, 0.35, tag, size=12.5, bold=True, color=c)
        tx(s, x+0.25, 2.5, 3.4, 0.45, t, size=16, bold=True, color=INK)
        tx(s, x+0.25, 3.1, 3.45, 1.2, d, size=12.5, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.8, 12.25, 1.35, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.0, 11.7, 0.95,
       "4회차 미리보기 — 오늘 net의 GoA에 'Block이라는 place가 비어 있을 때만 발화'라는 조건을 다는 inhibitor arc를 붙이면,\n"
       "Block 토큰 유무만으로 분기가 50:50 ↔ 0:1로 바뀝니다. 자원을 토큰으로 표현하는 첫 걸음입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "4회차 inhibit_ok/blocked 실측(50/50, 0/1) 예고 — 3회차 weight·priority와 같은 net에서 재사용.")

def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "G", "완성 모델·입력값 요약", "다음 회차에 이 파일로 이어갑니다")
    rows = [
        ["구성", "이름", "설정", "비고"],
        ["place", "Ready·Choice·A·B", "marking (1,0,0,0)", "Choice=vanishing"],
        ["timed transition", "Arm", "Exponential, delay=1 (h)", "rate 1 h⁻¹"],
        ["immediate transition", "GoA / GoB", "weight 1 / 3 · priority 1", "분기 1/4·3/4"],
        ["지표", "pa, pb", "P{#A=1}, P{#B=1}", "transient, t=1..20"],
        ["실행 관례", "transient t=20", "stationary는 즉시 분기 버그(34장)", "패키지 표준"],
        ["결과", "0.25 · 0.75", "1:1→0.5 / priority→0·1 도 확인", "기준값과 오차<10⁻⁷"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.9,2.0,3.0,2.2], size=11.5, row_h=0.56, bold_col0=True)
    _branch_net(s, 9.0, 1.95, 3.9, 2.6, labels=True, place_d=0.5, size=9.5)
    rect(s, 8.95, 4.75, 3.9, 1.75, fill=TINT, round_=0.05)
    tx(s, 9.2, 4.95, 3.4, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.2, 5.38, 3.45, 1.05,
       "GUI: branch_weight.xml (직접 작성)\nCLI: lectures/lecture03/\n  models/branch_{weight,equal,priority}.mry\n  results/*_stdout.txt (실행 원본)",
       size=10.5, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 6.1, 8.15, 0.75,
       "다음 4회차 예고 — 장비 2대와 수리 인력 1명: 자원을 토큰으로 표현하고, 한 번에 한 건만 수리되는\n동시성 제한을 모델링합니다. 오늘 배운 immediate는 4회차 inhibitor 예제에서 다시 등장합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표 = 과제 '실행 기록' 양식의 기초. '실행 관례' 행이 이 회차의 특기사항(34장 버그 노트).")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 49, "H", "확인 문제", "세 개 모두 오늘 덱 안에서 답을 찾을 수 있습니다")
    qs = [
        ("Q1", "GoA·GoB의 weight를 2:6으로 바꾸면\n분기 확률은?",
         "그대로 1/4·3/4 — weight는 비율만 뜻하므로\n2:6 = 1:3 (7장·45장)."),
        ("Q2", "Choice에 토큰이 있는 순간, 모델은\n그 상태에 얼마나 머무는가?",
         "시간 0 — 즉시 전이가 활성인 vanishing marking이라\n머무르지 않습니다(9장·38장)."),
        ("Q3", "Arm(timed)과 GoA(immediate)가\n같은 순간 활성이라면 누가 먼저?",
         "immediate — 매뉴얼 규칙 'immediate는 timed보다\n항상 우선'(8장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.55 + i*4.2
        rect(s, x, 1.9, 3.8, 4.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, x+0.25, 2.15, no, fill=PRIMARY, size=14, d=0.5)
        tx(s, x+0.25, 2.85, 3.3, 1.2, q, size=14.5, bold=True, color=INK, leading=1.3)
        line(s, x+0.25, 4.1, x+3.55, 4.1, color=LINE, w=1.2)
        tx(s, x+0.25, 4.3, 3.35, 1.7, "해설 — " + a, size=12, color=MUTED, leading=1.35)
    footer(s, "해설은 덱 안에 포함(계획서 원칙) — Q1 7장 · Q2 9장·38장 · Q3 8장 참조")
    note(s, "Q1은 과제 ①과 직결, Q3은 오늘 모델에선 발생 안 하는 상황임을 보충 설명(개념 확인용).")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "3회차 마무리 — 과제와 다음 회차", size=15, bold=True,
       color=RGBColor(0x7F, 0xD1, 0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F, 0xB4, 0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.35, 11.5, 0.9,
       "“확률적 분기는 정책을 숫자로 적는 일 — weight는 비율, priority는 서열.”",
       size=20, bold=True, color=WHITE, leading=1.3)
    boxes = [
        ("과제 ①", "weight 2:6 모델 만들기", "2:6 = 1:3임을 확인하고\n실행 기록(모델·기준값·실측·오차) 제출", "49장 Q1 · 39장 양식"),
        ("과제 ②", "9:1 예측 실행", "45장 예측을 파일 수정으로 실행해\nt=20 실측과 0.1·0.9 대조", "46장 수정법"),
        ("다음 4회차", "공유 자원과 동시성", "장비 2대·수리 인력 1명 — 자원을 토큰으로,\ninhibitor arc·guard로 조건 분기", "47장 미리보기"),
    ]
    for i, (tag, t, d, ref) in enumerate(boxes):
        x = 0.9 + i*4.05
        rect(s, x, 2.65, 3.7, 3.0, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, 2.9, 2.0, 0.35, tag, size=13, bold=True, color=RGBColor(0x7F, 0xD1, 0xA8))
        tx(s, x+0.25, 3.3, 3.25, 0.7, t, size=15.5, bold=True, color=WHITE, leading=1.2)
        tx(s, x+0.25, 4.1, 3.3, 1.0, d, size=12, color=RGBColor(0xC7, 0xD3, 0xDE), leading=1.3)
        tx(s, x+0.25, 5.25, 3.3, 0.3, ref, size=10.5, color=RGBColor(0x9F, 0xB4, 0xC6), font=FM)
    tx(s, 0.9, 6.1, 11.6, 0.8,
       "오늘의 파일 — lectures/lecture03/models/branch_weight·branch_equal·branch_priority.mry 와 results/*_stdout.txt\n제출물은 모두 이 패키지 구조를 그대로 따라 만듭니다.",
       size=12, color=RGBColor(0x9F, 0xB4, 0xC6), leading=1.4)
    note(s, "마지막 INK 장. 과제 2개 + 4회차 예고. Q3처럼 우선순위 규칙은 6회차 vanishing 축약에서 실전 등장 예고.")
