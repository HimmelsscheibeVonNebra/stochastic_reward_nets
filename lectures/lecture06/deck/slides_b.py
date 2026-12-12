# -*- coding: utf-8 -*-
"""6회차 슬라이드 26–50번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.util import Inches, Pt

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from slides_a import BVD, BE, _branch, _direct, _res

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "완성 모델 점검 — SPN View", "두 모델이 화면에 있습니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig06_spn_view.png", 0.6, 2.05, 6.4, 4.1)
    tx(s, 0.6, 6.2, 6.4, 0.3, "Mercury 6.2 SPN View (공식 매뉴얼 Figure 6) — 1회차 30장 화면 재방문",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    _branch(s, 7.35, 2.1, 5.45, 1.85, place_d=0.44, size=9)
    tx(s, 7.35, 3.98, 5.45, 0.3, "Branch — 검은 막대 2개(GoA·GoB)가 즉시 전이",
       size=11, color=MUTED, align=PP_ALIGN.CENTER)
    _direct(s, 7.35, 4.45, 5.45, 1.85, place_d=0.44, size=9)
    tx(s, 7.35, 6.33, 5.45, 0.3, "Direct — 흰 막대 2개만(즉시 전이 없음)",
       size=11, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "저장 — branch_vs_direct.xml 하나에 SPN 두 개를 모두 넣어도 됩니다(CLI 파일도 한 파일에 두 SPN). 학생 화면 순회 점검.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "CTMC View — SPN 뒤의 그림", "Mercury가 자동으로 만든 상태 그래프를 봅니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig07_ctmc_view.png", 0.6, 2.0, 6.9, 4.35)
    tx(s, 0.6, 6.45, 6.9, 0.3, "Mercury 6.2 CTMC View (공식 매뉴얼 Figure 7)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    zones = [
        ("무엇이 보이는 창인가", "SPN을 상태 그래프로 번역한 결과 — 상태(점)와 전이율(화살표)"),
        ("여는 법", "상단 뷰 탭에서 [CTMC] 선택 — SPN View와 같은 프로젝트 안"),
        ("오늘의 쓰임", "10장 대응표의 '자동 버전' — vanishing이 이미 제거되어 있음"),
        ("다음 장", "우리 모델의 CTMC를 유도한 그림과 이 화면을 겹쳐 봅니다"),
    ]
    y = 2.15
    for t, d in zones:
        tx(s, 7.85, y, 4.95, 0.35, t, size=14, bold=True, color=PRIMARY)
        tx(s, 7.85, y+0.36, 5.0, 0.72, d, size=12, color=MUTED, leading=1.2)
        y += 1.1
    footer(s, "SPN 탭에서 그린 모델이 CTMC 탭에서 어떻게 보이는지 — 오늘의 핵심 화면 전환")
    note(s, "매뉴얼 Figure 7은 예시 모델. 우리 모델의 CTMC 화면은 다음 장에서 유도 그림과 병치해 해석.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "우리의 CTMC — 유도와 화면 병치", "손으로 그린 그림 = Mercury가 만든 그림")
    chip(s, 0.55, 1.62, "모식도")
    ctmc_chain(s, 0.7, 2.3, 5.5, 3.2,
               states=[("Ready", 0.14, 0.5, False, True),
                       ("A", 0.86, 0.15, True, False),
                       ("B", 0.86, 0.85, True, False)],
               arcs=[("Ready", "A", "0.25", 0.24), ("Ready", "B", "0.75", -0.24)], d=0.68)
    tx(s, 0.7, 5.75, 5.5, 0.55,
       "15장에서 만든 Q의 그림 — Ready(초기, 점)에서 A·B(흡수, 이중 원).\n화살표 무게가 유효 전이율 0.25·0.75.",
       size=12, color=MUTED, align=PP_ALIGN.CENTER, leading=1.3)
    px, py, iw, ih = img_h(s, f"{FIG}/fig07_ctmc_view.png", 6.75, 2.0, 6.1, 3.9)
    tx(s, 6.75, 5.95, 6.1, 0.55,
       "CTMC View(매뉴얼 Figure 7) — 같은 구조의 화면.\n우리 모델을 열면 상태 3개·화살표 2개로 정리되어 보입니다.",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.3)
    tx(s, 0.55, 6.55, 12.2, 0.4,
       "Branch와 Direct 어느 쪽을 열어도 이 CTMC가 나옵니다 — 그래서 같은 확률이 나옵니다(39장).",
       size=13.5, bold=True, color=INK)
    note(s, "병치의 메시지: 왼쪽(유도)과 오른쪽(도구)이 일치. 강사 화면에서 실제 전환해 보여주는 장.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "CTMC를 직접 그려 계산하기", "SPN 없이 Q만으로도 Mercury는 계산합니다")
    rows = [
        ["재료", "값", "설명"],
        ["상태 3개", "Ready, A, B", "CTMC View에서 상태 배치"],
        ["전이율 2개", "Ready→A 0.25, Ready→B 0.75", "15장 Q의 비대각 항"],
        ["초기 확률", "P(Ready)=1", "초기 marking 대응"],
        ["흡수", "A·B에 나가는 화살표 없음", "Q의 0행"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.5,3.0,3.0], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.4, 2.0, 4.4, 3.4, fill=ATINT, round_=0.05)
    tx(s, 8.65, 2.25, 3.9, 0.4, "언제 SPN, 언제 CTMC", size=13.5, bold=True, color=AMBER)
    tx(s, 8.65, 2.7, 3.95, 2.5,
       "•  구조·정책 표현이 필요하면\n    SPN으로 그립니다(분기·자원·가드)\n\n"
       "•  상태와 율만 안다면 CTMC를\n    직접 그려도 같은 계산\n\n"
       "•  SPN → CTMC는 자동,\n    CTMC → SPN은 사람이 설계",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.55, 7.6, 0.9,
       "오늘은 두 모델 모두 SPN으로 만들어 실행합니다(32장~).\nCTMC 직접 입력은 이론 확인용 — 계산 결과는 어느 길로 들어가도 같은 Q에서 나옵니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "'같은 Q면 같은 확률'의 보수적 검증 경로 하나 더. 실무 팁: Q를 아는 경우 CTMC 직접 입력이 빠름.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "Transient Analysis 창", "실행 설정 — 시점 4개, 같은 지표")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 0.7, 2.05, 6.6, 4.4)
    tx(s, 0.7, 6.55, 6.6, 0.3, "Transient Analysis 창 (매뉴얼 Figure 94) — Uniformization, Time, Precision",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["설정", "오늘 값", "설명"],
        ["Method", "Uniformization", "수치해석(기본)"],
        ["Time", "1 → 2 → 5 → 10", "관찰 시점(h), 4회 반복"],
        ["Expression", "P{#A=1}", "모델마다 같은 식"],
        ["Precision", "10⁻⁷ (기본)", "37장 오차 크기의 근거"],
    ]
    tbl(s, 7.6, 2.2, 5.25, rows, col_w=[1.5,1.8,2.2], size=12, row_h=0.6, bold_col0=True)
    tx(s, 7.6, 5.5, 5.25, 0.9,
       "GUI에서는 모델을 고르고 Time을 바꿔 Run 4번.\nCLI의 for 루프가 이 반복을 대신합니다(33장).",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "2회차 30장의 재방문 — 다른 점은 모델이 둘이라는 것뿐. 절차는 완전히 같음을 강조.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "조작 정리와 전환", "여기까지 만든 것")
    rows = [
        ["구성", "Branch", "Direct"],
        ["place", "Ready·Choice·A·B (1,0,0,0)", "Ready·A·B (1,0,0)"],
        ["timed", "Arm delay=1", "ToA 4 / ToB 1.333333"],
        ["immediate", "GoA w=1 · GoB w=3", "—"],
        ["확인", "Token Game — Choice 통과 확인", "Token Game — 경쟁 확인"],
        ["CTMC", "상태 3개, 유효율 0.25·0.75", "같은 CTMC"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[1.4,3.6,3.3], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.35, 8.3, 0.8,
       "Token Game 관찰 — Branch는 Choice에서 초록이 즉시 이동(머무름 없음),\nDirect는 M0에서 초록 둘(경쟁). 순서는 보이지만 확률은 다음 섹션부터.",
       size=12.5, color=MUTED, leading=1.3)
    stat(s, 9.3, 2.3, 3.5, "0.25 / 0.75", "유효 전이율 — 실측 대조 대기", color=AMBER, size=27, lsize=13)
    note(s, "약 105분 경과. 남은 시간 실행·비교. 예측(18장)을 다시 한번 큰 소리로 확인.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실제 실행 ① — Branch 모델", ".mry 전문 (실제 파일)")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.6, 4.3, [
        [("SPN Branch {", "E8EDF2")],
        [(" place Ready(tokens=1);", "E8EDF2")],
        [(" place Choice(tokens=0);", "E8EDF2")],
        [(" place A(tokens=0);", "E8EDF2")],
        [(" place B(tokens=0);", "E8EDF2")],
        [(" timedTransition Arm(inputs=[Ready], outputs=[Choice],", "E8EDF2")],
        [("   delay=1);", "E8EDF2")],
        [(" immediateTransition GoA(inputs=[Choice], outputs=[A],", "7FD1A8")],
        [("   weight=1);", "7FD1A8")],
        [(" immediateTransition GoB(inputs=[Choice], outputs=[B],", "7FD1A8")],
        [("   weight=3);", "7FD1A8")],
        [(" metric pa = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#A=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
    ], size=10.5, title="branch_vs_direct.mry 중 Branch (실제 파일)")
    tx(s, 8.4, 2.15, 4.45, 4.0,
       "읽는 법 —\n\n"
       "•  immediateTransition: 즉시 전이 선언,\n    weight=1·3이 3회차 가중치\n"
       "•  timed 전이는 delay=1 (Arm)\n•  metric pa는 두 모델에서 같은 식\n\n"
       "한 파일에 SPN 두 개가 나란히 들어 있습니다.\n다음 장이 그 뒷부분(Direct)입니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "실제 모델 파일 lectures/lecture06/models/branch_vs_direct.mry의 앞부분 그대로. 초록=오늘 새 문법.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "실제 실행 ② — Direct 모델과 main", ".mry 전문 (실제 파일)")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.6, 4.3, [
        [("SPN Direct {", "E8EDF2")],
        [(" place Ready(tokens=1);", "E8EDF2")],
        [(" place A(tokens=0);", "E8EDF2")],
        [(" place B(tokens=0);", "E8EDF2")],
        [(" timedTransition ToA(inputs=[Ready], outputs=[A],", "E8EDF2")],
        [("   delay=4);", "7FD1A8")],
        [(" timedTransition ToB(inputs=[Ready], outputs=[B],", "E8EDF2")],
        [("   delay=1.3333333333333333);", "7FD1A8")],
        [(" metric pa = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#A=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("evalTime=1.0;", "8FA8BC")],
        [("main {", "8FA8BC")],
        [(" for evalTime in [1.0,2.0,5.0,10.0] {", "8FA8BC")],
        [("  a = solve(Branch,pa);", "E8EDF2")],
        [("  b = solve(Direct,pa);", "E8EDF2")],
        [("  println(\"RESULT,bvd,\"..evalTime..\",\"..a..\",\"..b);", "E8EDF2")],
        [(" }", "8FA8BC")],
        [("}", "8FA8BC")],
    ], size=9.5, title="branch_vs_direct.mry 뒷부분 (실제 파일)")
    tx(s, 8.4, 2.15, 4.45, 4.0,
       "주목할 줄 —\n\n"
       "•  delay=1.3333333333333333\n    = 4/3의 부동소수 표기(22장)\n"
       "•  main에서 두 모델을 같은 시점에\n    solve해 한 줄에 나란히 출력\n"
       "•  출력 형식 RESULT,bvd,t,a,b\n    (a=Branch, b=Direct)",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "delay 4/3을 소수 전체 자릿수로 적은 것은 CLI 관행 — GUI에서는 1.333333이면 충분(정밀도 1e-7).")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "실행 방법", "한 줄 명령 — 앞회차와 동일한 절차")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.6, 2.6, [
        [("$ java -jar Mercury6.2.jar \\", "8FA8BC")],
        [("    -cli branch_vs_direct.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,bvd,1,0.15803013500000002,", "E8EDF2")],
        [("  0.15803013500000002", "E8EDF2")],
        [("  ...  (총 4개 시점)", "8FA8BC")],
    ], size=11, title="실행 명령과 출력 시작")
    tx(s, 8.4, 2.2, 4.45, 3.5,
       "패키지 실행기 —\n\n  python3 run_sample.py\n\n동봉 Java 8로 모델을 실행하고\nstdout 원본을 results/에 보존합니다.\n실행 기록: execution.json\n(명령·jar 해시까지 남습니다).",
       size=12.5, color=TEXT, leading=1.4)
    rect(s, 0.55, 5.0, 12.3, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.2, 11.8, 0.95,
       "출력 한 줄에 두 모델이 나란히 — RESULT,bvd,t,a,b에서 a=solve(Branch,pa), b=solve(Direct,pa).\n"
       "다음 장에서 이 네 줄을 표로 읽습니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "강의실에서는 이미 저장된 stdout을 열어 보여도 됨 — 결과는 results/branch_vs_direct_stdout.txt.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "실행 결과 — 두 모델이 같습니다", "P{#A=1} · t=1,2,5,10 · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["t (h)", "① Branch 실측", "② Direct 실측", "차 (①−②)"]]
    for t, a, b in BVD:
        rows.append([f"{t:g}", f"{a:.9f}", f"{b:.9f}", f"{a-b:.9f}"])
    tbl(s, 0.55, 1.95, 7.7, rows, col_w=[1.0,2.4,2.4,1.6], size=13, row_h=0.5, bold_col0=True)
    tx(s, 8.6, 2.15, 4.2, 0.85, "오차 0", size=40, bold=True, color=ACCENT)
    tx(s, 8.6, 3.05, 4.2, 0.55, "두 열의 차이는 정확히 0 — 18장 예측의 답",
       size=13, color=MUTED, leading=1.05)
    tx(s, 8.6, 3.75, 4.2, 2.6,
       "읽는 법\n\n"
       "•  t=1: 0.158030135\n"
       "•  t=10: 0.249988589 — ¼=0.25로 접근\n"
       "•  두 모델의 값이 전 시점에서 동일\n\n"
       "“같은 CTMC면 같은 확률” — 16장 예측의\n실측 확인입니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.75, 7.7, 1.0,
       "18장 예측 회수 — 두 열은 소수 17자리(부동소수 double 전체)까지 같습니다.\n"
       "반올림이 아니라 출력된 비트가 똑같다는 뜻입니다(다음 장 원본 확인).",
       size=13, bold=True, color=INK, leading=1.3)
    note(s, "차 열은 손으로 만든 파생 열(실측값 뺄셈)임을 구두로. 원본 stdout에는 a,b 두 값만 있음.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "stdout 원본 — 17자리 동일", "Mercury가 출력한 그대로")
    chip(s, 0.55, 1.62, "실행값")
    lines = ["EIC"]
    for t, a, b in BVD:
        lines.append(f"RESULT,bvd,{t:g},{a},{b}")
    code_block(s, 0.55, 2.0, 8.0, 2.9, lines, size=11,
               title="results/branch_vs_direct_stdout.txt (전체 5줄)")
    tx(s, 8.85, 2.2, 3.95, 2.6,
       "확인 포인트 —\n\n각 줄에서 쉼표 뒤의 두 수가\n글자 하나까지 같습니다.\n\n0.15803013500000002처럼\n끝의 2까지 포함해 동일\n= 같은 double 비트.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.2, 12.3, 0.9,
       "왜 똑같은가 — Mercury는 두 SPN을 각각 같은 3상태 CTMC로 변환하고, 같은 Q로 Uniformization을 수행합니다.\n"
       "같은 입력·같은 연산 → 같은 부동소수 결과. 모델 파일의 생김새는 결과에 남지 않습니다.",
       size=13.5, color=TEXT, leading=1.35)
    footer(s, "실행 기록: lectures/lecture06/results/ — 모델·stdout·execution.json 원본 보존")
    note(s, "'모델 표기 ≠ 계산 대상'의 실측 증거 장. 17자리 동일은 부동소수 재현성 이야기이기도 함(12회차 시뮬레이션과 대비 예고).")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "검산 — 기준값과 대조", "손계산 ¼(1−e⁻ᵗ) vs 실행값")
    chip(s, 0.55, 1.62, "기준값")
    rows = [["t (h)", "기준값 ¼(1−e⁻ᵗ)", "실행값 (Branch=Direct)", "절대 오차"]]
    for t, a, b in BVD:
        h = 0.25*(1-math.exp(-t))
        rows.append([f"{t:g}", f"{h:.9f}", f"{a:.9f}", f"{abs(h-a):.1e}"])
    tbl(s, 0.55, 2.0, 8.2, rows, col_w=[0.9,2.2,2.8,1.6], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 9.05, 2.0, 3.75, 2.9, fill=GTINT, round_=0.05)
    tx(s, 9.3, 2.25, 3.3, 0.4, "오차의 출처", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.3, 2.7, 3.35, 2.0,
       "실행값 − 기준값 ≈ 10⁻⁸~10⁻⁷.\n\nUniformization 정밀도\n기본값 10⁻⁷ 안쪽의 차이입니다.\n(2회차 검산 관례와 같은 판정)",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.1, 8.2, 1.0,
       "판정 — 세 가지가 모두 일치합니다.\n"
       "① 두 모델 실행값 서로 일치(오차 0)  ② 손계산 식과 정밀도 안에서 일치  ③ t→∞에서 ¼=0.25로 접근.",
       size=13, bold=True, color=INK, leading=1.35)
    footer(s, "기준값은 17장 유도의 식으로 계산한 값(손계산), 실행값은 stdout 원본 — 구분 표시가 계획서 원칙")
    note(s, "오차 표기 '×10⁻⁸' 등은 지수 형식. 학생 과제는 이 표 형식(기준/실측/오차/출처) 그대로 제출.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "곡선으로 보기", "P{#A=1}(t) — 0에서 ¼로 접근")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("실행값 P{#A=1} (Branch=Direct)")
    for t, a, b in BVD:
        s1.add_data_point(t, a)
    s2 = cd.add_series("유도식 ¼(1−e⁻ᵗ)")
    tt = 0.0
    while tt <= 10.01:
        s2.add_data_point(tt, 0.25*(1-math.exp(-tt))); tt += 0.5
    s3 = cd.add_series("기준선 ¼ = 0.25")
    s3.add_data_point(0, 0.25); s3.add_data_point(10, 0.25)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 0.3
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2,0xE8,0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#A=1}"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series, [PRIMARY, ACCENT, AMBER], [2.5, 1.5, 1.2]):
        ser.format.line.color.rgb = c; ser.format.line.width = Pt(wd)
    tx(s, 9.0, 2.2, 3.85, 3.1,
       "읽는 법\n\n"
       "•  굵은 선(실행값): t=1,2,5,10 네 점이\n    유도식 곡선 위에 얹힙니다\n"
       "•  시간 상수 1/Λ = 1h — 빠른 상승\n"
       "•  t≥10이면 사실상 0.25 도달\n\n"
       "Branch 점과 Direct 점이 겹쳐\n한 개로만 보입니다(오차 0).",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 9.0, 5.65, 3.85, 0.9,
       "같은 CTMC라는 사실이 그래프에서는\n'곡선 하나'로 나타납니다.",
       size=12, color=MUTED, leading=1.3)
    footer(s, "데이터: results/branch_vs_direct_stdout.txt 실행 4점 + 17장 유도식(기준값, 0.5h 간격)")
    note(s, "유도식 시리즈는 손계산 식으로 만든 곡선(기준값)임을 반드시 구분해 말하기 — 실험 데이터가 아님.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "결론 — 같은 CTMC면 같은 확률", "오늘 증명의 3단계 정리")
    steps = [("모델", "Branch(즉시 분기)와\nDirect(timed 경쟁)"),
             ("CTMC", "둘 다 상태 3개,\n유효 전이율 0.25·0.75"),
             ("Q", "[[−1,.25,.75],\n[0,0,0],[0,0,0]] 동일"),
             ("확률", "P{#A=1} 소수 17자리\n까지 동일(오차 0)")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    rect(s, 0.55, 4.75, 12.3, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.95, 11.8, 1.15,
       "모델링의 자유 — 즉시 분기로 그릴지 timed 경쟁으로 그릴지는 작성자의 선택입니다. 확률 질문은 어느 쪽 표기로도\n"
       "같은 Q를 거쳐 같은 답을 냅니다. 다만 Q가 다르면(예: delay를 5로 바꾸면) 답은 달라집니다 — 그래서 Q를 읽는 눈이 필요합니다.",
       size=13.5, color=TEXT, leading=1.4)
    note(s, "한 줄 결론을 칠판에: 'SPN은 CTMC를 그리는 표기법'. 42장부터는 이 Q를 바꿔보는 실험.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "vanishing의 실무적 의미", "왜 굳이 시간 0의 상태를 씨는가")
    tx(s, 0.55, 1.85, 12.2, 0.5,
       "시간 0의 상태가 없으면 표현할 수 없는 것 — '정책'입니다.",
       size=16, bold=True, color=INK)
    cards = [
        ("정책·루팅", "캐시 있으면 캐시 경로, 없으면 풀 경로 — 즉시 갈림. 대기 시간을 주면 안 되는 결정", PRIMARY, TINT),
        ("실패 처리", "재시도 3회 후 포기 — 시도는 시간이 걸리지만 '그만둔다'는 즉시 판정", ACCENT, GTINT),
        ("단순함", "SPN은 사람이 읽는 그림. CTMC(Q)는 기계가 계산하는 표 — 각자의 장점 사용", AMBER, ATINT),
    ]
    for i, (t, d, c, tint) in enumerate(cards):
        y = 2.55 + i*1.35
        rect(s, 0.55, y, 12.3, 1.15, fill=tint, round_=0.05)
        tx(s, 0.85, y+0.16, 2.6, 0.4, t, size=14.5, bold=True, color=c)
        tx(s, 3.6, y+0.2, 9.0, 0.75, d, size=13, color=TEXT, leading=1.25)
    tx(s, 0.55, 6.75, 12.3, 0.5,
       "연구 사례의 SRN(1회차 10장 그림)도 같은 구조 — 정책 분기가 vanishing으로 표현되고 계산은 CTMC로 됩니다.",
       size=12.5, color=MUTED)
    note(s, "'모델링 언어(SPN)와 계산 엔진(CTMC)의 분업' — 9회차 이후 설계 비교에서 계속 쓰는 관점.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "결과 요약", "오늘 실행으로 확보한 사실")
    rows = [
        ["항목", "값", "근거"],
        ["유효 전이율", "0.25 / 0.75", "λ=1 × (1/4, 3/4) — 14장"],
        ["Q", "행합 0 확인", "15·16장"],
        ["P{#A=1} t=10", "0.249988589 (두 모델 동일)", "stdout 원본"],
        ["두 모델 차", "0 (17자리 동일)", "35–36장"],
        ["기준값과 오차", "< 7×10⁻⁸", "37장 대조표"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[2.2,3.2,2.6], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 9.15, 1.95, 3.65, 3.5, fill=GTINT, round_=0.05)
    tx(s, 9.4, 2.2, 3.2, 0.4, "다음 질문", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.4, 2.68, 3.25, 2.6,
       "오늘은 t=1..10의\n과도(transient) 값을 봤습니다.\n\n“t를 무한히 보내면?”\n— 흡수 확률 ¼·¾.\n\n되돌아오는 전이가 있는 모델의\n장기 값은 7회차 πQ=0.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.6, 8.3, 0.9,
       "F섹션에서는 가중치를 바꿔 같은 실험을 반복합니다 — 예측 먼저, 실행값은 3회차에 이미 확보돼 있습니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "E섹션 마무리. 42장부터 '조건 하나 변경' 비교 — 이 덱의 예측 문제는 3회차 실측으로 즉시 회수되는 구조.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "조건 변경 — 가중치 1:1", "예측을 먼저 적습니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 0.8,
       "변경 — GoA·GoB의 가중치를 1:3에서 1:1로. 나머지는 모두 고정.",
       size=19, bold=True, color=INK)
    steps_calc(s, 0.55, 3.35, 5.9, [
        ("분기 확률", "w 합 1+1 = 2\n→ GoA 1/2, GoB 1/2"),
        ("유효 전이율", "1 × 1/2 = 0.5\n1 × 1/2 = 0.5"),
        ("등가 Direct", "delay = 1/0.5 = 2h\nToA 2h · ToB 2h"),
        ("예측식", "P(A,t) = ½(1−e⁻ᵗ)\nt=5 → 약 0.4966"),
    ], gap=1.0)
    rect(s, 6.9, 3.35, 5.95, 1.9, fill=ATINT, round_=0.05)
    tx(s, 7.2, 3.58, 5.4, 0.4, "예측 점검 질문", size=13.5, bold=True, color=AMBER)
    tx(s, 7.2, 4.02, 5.45, 1.1,
       "① Q는 어떻게 바뀌나? (행합 0도 확인)\n② P{#A=1}(t=5)의 예측값은?\n③ t→∞에서의 흡수 확률은?",
       size=13, color=TEXT, leading=1.4)
    tx(s, 6.9, 5.5, 5.95, 0.9,
       "정답 — Q = [[−1, 0.5, 0.5], [0,0,0], [0,0,0]].\n실측 확인은 다음 장(3회차에 이미 실행해 둔 값).",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "정답 ② 0.496631 ③ 1/2·1/2. '예측 먼저' 관례 유지 — 다음 장에서 실측 공개.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "3회차 실측으로 확인", "branch_equal — 가중치 1:1을 그때 이미 실행했습니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["t (h)", "P{#A=1} 실측", "P{#B=1} 실측", "기준 ½(1−e⁻ᵗ)", "오차"]]
    for t, pa, pb in BE:
        h = 0.5*(1-math.exp(-t))
        rows.append([f"{t:g}", f"{pa:.9f}", f"{pb:.9f}", f"{h:.9f}", f"{abs(h-pa):.1e}"])
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[0.8,1.9,1.9,1.9,1.3], size=12.5, row_h=0.52, bold_col0=True)
    code_block(s, 9.1, 1.95, 3.7, 2.9, [
        "EIC",
        f"RESULT,be,1,{BE[0][1]},",
        f"  {BE[0][2]}",
        f"RESULT,be,5,{BE[1][1]},",
        f"  {BE[1][2]}",
        f"RESULT,be,20,{BE[2][1]},",
        f"  {BE[2][2]}",
    ], size=8.5, title="3회차 stdout 원본 (lecture03)")
    tx(s, 9.1, 5.0, 3.7, 0.9,
       "가중치 1:1 모델(branch_equal.mry)\n실행값 — 3회차 결과 재인용.",
       size=11.5, color=MUTED, leading=1.3)
    tx(s, 0.55, 4.35, 8.3, 1.6,
       "확인 — 42장 예측과 일치합니다.\n"
       "•  t=5: 0.496631029 — 예측 0.4966 도달  •  t=20: 0.499999999 → ½로 수렴\n"
       "•  A·B 두 열이 같은 것도 가중치 1:1의 예상 결과(대칭)\n"
       "•  이 모델의 등가 Direct는 ToA·ToB delay 2h·2h — 같은 Q를 쓰므로 같은 값을 냅니다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "데이터: lectures/lecture03/results/branch_equal_stdout.txt — 3회차 실측(가중치 1:1)")
    note(s, "42장 예측 → 3회차 데이터로 즉시 회수. 'delay 2h·2h 실행'은 과제로 — 같은 값이 나오는지 직접 확인.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "가중치 ↔ 등가 delay 사전", "λ=1일 때의 환산표 — 필요할 때 찾아 씁니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["가중치 w(A:B)", "분기 확률", "유효 전이율", "등가 Direct delay", "실측"],
        ["1 : 3", "1/4, 3/4", "0.25, 0.75", "4h, 4/3h", "오늘 (35장)"],
        ["1 : 1", "1/2, 1/2", "0.5, 0.5", "2h, 2h", "3회차 (43장)"],
        ["3 : 1", "3/4, 1/4", "0.75, 0.25", "4/3h, 4h", "대칭 — 과제 ②"],
    ]
    tbl(s, 0.55, 2.0, 12.3, rows, col_w=[2.1,1.9,2.0,2.6,1.7], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.55, 12.3, 0.5,
       "환산 규칙 — 유효 전이율 = λ·wᵢ/Σw, 등가 delay = 1/(유효 전이율). λ가 1이 아니면 모든 율에 λ를 곱합니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.15, 12.3, 1.0,
       "이 표가 말해주는 것 — “가중치 비 1:3”과 “delay 비 4 : 4/3 (= 3 : 1의 역수)”는 같은 CTMC입니다.\n"
       "delay의 비는 rate의 비의 역수라는 점(2회차)이 그대로 적용됩니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "delay 비가 율 비의 역수 — 학생이 가장 자주 틀리는 지점. 3:1 행은 과제로 예약(50장 과제 ②).")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "검증 관례 정리", "Q를 만들 때마다 확인하는 세 가지")
    chip(s, 0.55, 1.62, "기준값")
    checks = [
        ("행합 0", "Q의 모든 행에서 Σⱼq_ij = 0", "15장 — Ready행 −1+0.25+0.75"),
        ("율 보존", "한 상태에서 나가는 유효율의 합 = 원래 rate", "14장 — 0.25+0.75 = 1 = λ"),
        ("확률 보존", "흡수 모델: 흡수 확률의 합 = 1 (t→∞)", "17장 — ¼+¾ = 1"),
    ]
    for i, (t, d, ev) in enumerate(checks):
        y = 1.95 + i*1.15
        rect(s, 0.55, y, 8.3, 0.98, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
        badge(s, 0.8, y+0.16, i+1, fill=PRIMARY, size=13, d=0.34)
        tx(s, 1.35, y+0.12, 2.0, 0.35, t, size=14, bold=True, color=INK)
        tx(s, 3.4, y+0.16, 5.3, 0.6, d, size=12, color=MUTED, leading=1.2)
        tx(s, 0.85, y+0.55, 7.6, 0.35, "오늘의 예 — " + ev, size=11, color=AMBER, font=FM)
    rect(s, 9.1, 1.95, 3.7, 3.55, fill=GTINT, round_=0.05)
    tx(s, 9.35, 2.2, 3.2, 0.4, "왜 습관화하는가", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.35, 2.65, 3.25, 2.7,
       "Q가 틀리면 그 뒤의\n모든 숫자가 조용히 틀립니다.\n\nMercury는 Q를 검사하지\n않습니다 — 사람의 몫.\n\n과제의 “Q 행렬·오차표”에\n이 세 확인을 포함해 제출.",
       size=12, color=TEXT, leading=1.4)
    note(s, "검산 관례(2회차)의 Q 버전. 7·8회차에서도 같은 체크가 반복됨 — 지금 습관화.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "F", "정리 — 오늘의 계산 골격", "SPN → vanishing 제거 → 유효율 → Q → 확률")
    steps = [("marking 열거", "활성 전이로\nvanishing/tangible 분류"),
             ("유효 전이율", "λ·wᵢ/Σw\n합성해 화살표 무게"),
             ("Q", "행합 0 검산 —\n계산의 출발점"),
             ("확률", "transient 오늘,\n정상상태는 7회차")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.75, 12.3, 0.5,
       "이 골격은 상태가 많아져도 동일합니다 — 다음 회차는 이 Q로 장기 확률 π를 구합니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.3, 0.9,
       "과제 보고서 형식 — marking 표 / 유효 전이율 유도 / Q와 행합 검산 / 실행값·기준값·오차 순서로 적습니다.\n"
       "오늘 덱의 12·14·15·37장이 곧 양식입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "골격 카드 = 요약의 시각 버전. 48장 요약표와 대응. 4번 카드가 7회차 연결 고리.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "F", "다음 회차 예고 — 정상상태", "같은 Q로 장기 확률을 구합니다")
    ctmc_chain(s, 0.7, 2.15, 5.3, 3.1,
               states=[("Up", 0.12, 0.5, False, True), ("Down", 0.88, 0.5, False, False)],
               arcs=[("Up", "Down", "1/100", 0.3), ("Down", "Up", "1/10", -0.3)], d=0.72)
    tx(s, 0.7, 5.4, 5.3, 0.5, "1회차 장비 모델의 CTMC — 순환(흡수 없음)",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 6.6, 2.2, 6.2, 3.6, [
        ("흡수가 없으면", "확률이 한 상태에 몰리지 않고 순환합니다 — t→∞의 분포가 궁금해집니다"),
        ("7회차 질문", "“오래 두고 관찰하면 작동해 있는 비율은?” — 정상상태 분포 π"),
        ("도구", "πQ = 0, Σπ = 1 — Q만 있으면 손으로 풀립니다"),
        ("회수 약속", "1회차 곡선의 도착점 0.909091의 정체를 계산으로 밝힙니다"),
    ], size=13.5, gap=11)
    note(s, "1회차 52장 '유도는 7회차'의 회수 예고. 학생이 0.909091을 기억하는지 확인.")

# ---------- G/H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "G", "완성 모델·입력값 요약", "다음 회차에 이어질 개념들")
    rows = [
        ["구성", "이름", "설정", "비고"],
        ["place", "Ready·Choice·A·B / Ready·A·B", "marking (1,0,0,0) / (1,0,0)", "Choice = vanishing"],
        ["timed", "Arm 1h / ToA 4h·ToB 4/3h", "rate 1 / 0.25·0.75", "유효 전이율 일치"],
        ["immediate", "GoA w=1 · GoB w=3", "Priority 1 기본", "Branch만"],
        ["지표", "pa", "P{#A=1}", "t = 1, 2, 5, 10"],
        ["핵심 결과", "두 모델 17자리 동일", "P{#A=1}(t=10) = 0.249988589", "기준 ¼(1−e⁻ᵗ)과 일치"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.4,2.9,2.6,1.8], size=11.5, row_h=0.56, bold_col0=True)
    _branch(s, 8.95, 2.05, 3.9, 2.2, place_d=0.42, size=9)
    rect(s, 8.9, 4.45, 4.0, 2.05, fill=TINT, round_=0.05)
    tx(s, 9.15, 4.65, 3.5, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.15, 5.08, 3.55, 1.3,
       "models/ branch_vs_direct.mry\nresults/ branch_vs_direct_stdout.txt\n        execution.json\n3회차 branch_equal_stdout.txt (43장)",
       size=11, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 5.85, 8.15, 0.8,
       "다음 7회차 예고 — πQ=0으로 장기 확률(정상상태)을 구하고, 수리 delay 10↔20 비교로\n가용도 해석을 시작합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표 = 과제 'Q 행렬·오차표' 양식의 기초. 파일명·경로 그대로 제출하게 안내.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "6회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "Arm의 delay를 1h에서 2h로 바꾸면\n유효 전이율은 어떻게 되는가?",
         "λ=1/2. 유효율 0.5·(1/4)=0.125,\n0.5·(3/4)=0.375. 합 0.5=λ 보존(14장)."),
        ("Q2", "Branch에서 GoB의 가중치를 3→7로\n바꾸면 등가 Direct의 delay는?",
         "분기 1/8·7/8 → 유효율 0.125·0.875 →\ndelay 8h·8/7h. Q=[[−1,.125,.875],…](44장)."),
        ("Q3", "vanishing marking을 CTMC에 남겨두면\n어떤 일이 생기는가?",
         "머무는 시간 0인 상태가 생겨 CTMC 정의(지수\n체류)가 깨집니다. Mercury가 자동 제거(7장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.55 + (i//3)*2.95
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A,0x2C,0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 5.7, 11.6, 0.8,
       "과제 ① — 가중치 3:1 모델의 Q와 P{#A=1}(t=5)을 예측하고 실행(44장 표의 빈칸 채우기)  ·  "
       "과제 ② — Direct를 delay 2h·2h로 만들어 3회차 값(0.496631029)과 같아지는지 확인",
       size=11.5, color=RGBColor(0x9F,0xB4,0xC6), leading=1.3)
    note(s, "Q2 답 0.875=7/8. 과제 ②는 '같은 CTMC면 같은 확률'을 학생 손으로 재현하는 과제 — 예측 메모·stdout 함께 제출.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 7회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 10.5, 1.0, "다음 주제 — 정상상태 분포", size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.0, 0.8,
       "오늘 만든 Q로 장기 확률 π를 구합니다(πQ=0).\n1회차 곡선이 도착했던 0.909091의 정체를 직접 계산합니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "다음 회차 준비물: 1회차 모델(single_machine)과 오늘 Q 골격 복습. Mercury Stationary Analysis 창(7회차 핵심 화면).")
