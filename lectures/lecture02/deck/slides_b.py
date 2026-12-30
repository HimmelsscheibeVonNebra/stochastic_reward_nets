# -*- coding: utf-8 -*-
"""2회차 슬라이드 26–50번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.util import Inches, Pt

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _rows(model):
    out = []
    for ln in open(f"{RUN}/results/{model}_stdout.txt"):
        if ln.startswith("RESULT,"):
            f = ln.strip().split(",")
            out.append((float(f[2]), *[float(v) for v in f[3:]]))
    return out

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "M0에서의 경쟁 관찰", "활성 조건으로 두 전이 모두 켜짐을 확인")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.75, 2.2, 5.9, 3.4,
             places=[("Working", 0.1, 0.5, 1), ("Down1", 0.93, 0.12, 0), ("Down2", 0.93, 0.88, 0)],
             transitions=[("Fail1", 0.5, 0.12, "timed", "Fail1"), ("Fail2", 0.5, 0.88, "timed", "Fail2")],
             arcs=[("Working", "Fail1", "io", None), ("Fail1", "Down1", "io", None),
                   ("Working", "Fail2", "io", None), ("Fail2", "Down2", "io", None)],
             place_d=0.6, size=11)
    tx(s, 0.75, 5.5, 5.9, 0.4, "활성 전이 2개 — 초록 둘", size=13.5, bold=True,
       color=RGBColor(0x14,0x6A,0x3A), align=PP_ALIGN.CENTER)
    rows = [
        ["전이", "활성 조건", "현재", "판정"],
        ["Fail1", "#Working ≥ 1", "#Working = 1", "활성 (초록)"],
        ["Fail2", "#Working ≥ 1", "#Working = 1", "활성 (초록)"],
    ]
    tbl(s, 6.9, 2.3, 5.95, rows, col_w=[1.1,1.7,1.5,1.6], size=13, row_h=0.56, bold_col0=True)
    tx(s, 6.9, 4.35, 5.95, 1.9,
       "17장 질문 회수 —\n"
       "•  질문 1 (delay 100, 100 동일): 활성 2개, 첫 발화 1/2 : 1/2\n"
       "•  질문 2 (진 시계의 운명): 발화하지 못한 채 사라짐 — Token Game에서도\n"
       "   선택되지 않은 전이는 아무 변화 없음\n\n"
       "활성 조건만 알면 Token Game 결과는 전부 예측 가능합니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "질문 1 답은 3회차에서 실측(1:1 → 0.499999999)으로 재등장한다고 예고.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "발화 후 — 경쟁은 끝납니다", "둘 중 하나만 이기고, 나머지는 무효")
    chip(s, 0.55, 1.62, "모식도")
    for i, (win, mark) in enumerate([("Fail1 승리", "(0,1,0)"), ("Fail2 승리", "(0,0,1)")]):
        pn_model(s, 0.7 + i*3.25, 2.3, 3.0, 2.7,
                 places=[("Working", 0.1, 0.5, 0), ("Down1", 0.93, 0.12, 1 if i == 0 else 0),
                         ("Down2", 0.93, 0.88, 0 if i == 0 else 1)],
                 transitions=[("F1", 0.5, 0.12, "timed", None), ("F2", 0.5, 0.88, "timed", None)],
                 arcs=[("Working", "F1", "io", None), ("F1", "Down1", "io", None),
                       ("Working", "F2", "io", None), ("F2", "Down2", "io", None)],
                 place_d=0.48, size=9)
        tx(s, 0.7 + i*3.25, 5.0, 3.0, 0.55, f"{win}\nmarking {mark}", size=12.5, bold=True,
           color=PRIMARY, align=PP_ALIGN.CENTER, leading=1.25)
    rect(s, 7.2, 2.15, 5.6, 2.9, fill=ATINT, round_=0.05)
    tx(s, 7.45, 2.4, 5.1, 0.4, "여기서 중요한 관찰", size=14, bold=True, color=AMBER)
    tx(s, 7.45, 2.85, 5.15, 2.1,
       "•  어느 쪽을 발화시키든 그 후에는 초록 전이가 하나도 없습니다.\n\n"
       "•  '경쟁'은 구조가 아니라 확률로 결정됩니다 — Token Game은\n"
       "    두 결말을 '보여줄' 뿐 어느 쪽이 일어나기 쉬운지 말하지 않습니다.\n\n"
       "•  33% vs 67%의 답은 다음 섹션의 transient 실행에서.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "Token Game 한계(1회차 43장)의 경쟁 버전 — CLI 실행으로 넘어가는 다리 장.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "GUI 모델과 CLI 모델", "같은 net을 .mry로 쓰면 이렇게 됩니다")
    chip(s, 0.55, 1.62, "모식도")
    code_block(s, 0.55, 2.05, 7.3, 4.3, [
        [("evalTime=10.0;", "7FD1A8")],
        [("SPN Race {", "E8EDF2")],
        [(" place Working(tokens=1);", "E8EDF2")],
        [(" place Down1(tokens=0);", "E8EDF2")],
        [(" place Down2(tokens=0);", "E8EDF2")],
        [(" timedTransition Fail1(inputs=[Working], outputs=[Down1], delay=100);", "E8EDF2")],
        [(" timedTransition Fail2(inputs=[Working], outputs=[Down2], delay=50);", "E8EDF2")],
        [(" metric p1 = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Down1=1}\");", "E8EDF2")],
        [(" metric p2 = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Down2=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("for evalTime in [10.0,50.0,100.0,200.0,500.0] {", "8FA8BC")],
        [(" p1 = solve(Race,p1);", "E8EDF2")],
        [(" println(\"RESULT,race,\"..evalTime..\",\"..p1..\",\"..p2);", "E8EDF2")],
        [("}", "8FA8BC")],
    ], size=10.5, title="race.mry (실제 파일 전문)")
    tx(s, 8.15, 2.2, 4.7, 4.0,
       "1회차 대비 새로운 문법 —\n\n"
       "•  metric이 2개(p1, p2): 흡수 상태마다 하나씩\n"
       "•  for 루프로 관찰 시점 5개를 한 번에\n"
       "•  println에 값 2개를 이어 출력\n\n"
       "GUI와 CLI는 같은 모델입니다(1회차에서 배운 대응).\n"
       "검증 기록이 남는 CLI로 실행값을 만듭니다.",
       size=13, color=TEXT, leading=1.45)
    note(s, "stdout의 RESULT 행이 곧 다음 장 결과 표. 실행은 패키지 run_sample.py가 재현.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "실행 방법", "한 줄 명령 — 1회차와 동일한 절차")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.3, 2.6, [
        [("$ java -jar Mercury6.2.jar \\", "8FA8BC")],
        [("    -cli race.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,race,10,0.086393881,0.17278781000000001", "E8EDF2")],
        [("RESULT,race,50,0.258956423,0.5179133450000001", "E8EDF2")],
        [("  ...  (총 5개 시점)", "8FA8BC")],
    ], size=11, title="실행 명령과 출력 시작")
    tx(s, 8.15, 2.2, 4.7, 3.6,
       "패키지 실행기 —\n\n"
       "  python3 run_sample.py\n\n"
       "동봉 Java 8을 자동 탐지해 5개 모델을\n실행하고 기준값과 자동 대조합니다.\n"
       "원본 stdout은 results/에 보존됩니다.",
       size=13, color=TEXT, leading=1.45)
    rect(s, 0.55, 5.0, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.2, 11.7, 0.95,
       "출력 형식 — RESULT,모델태그,시각,값1,값2. p1=P{#Down1=1}, p2=P{#Down2=1}.\n"
       "자릿수는 Mercury가 출력하는 대로 보존합니다(1회차 관례).",
       size=13, color=TEXT, leading=1.3)
    note(s, "강의실에서는 run_sample.py 실행을 보여주고 stdout 파일을 열어 보면 충분.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "Transient Analysis 창에서도", "GUI에서는 이 창이 같은 계산을 합니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 0.7, 2.05, 6.6, 4.5)
    tx(s, 0.7, 6.6, 6.6, 0.3, "Transient Analysis 창 (매뉴얼 Figure 94) — Uniformization, Time, Precision",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["설정", "오늘 값", "설명"],
        ["Method", "Uniformization", "수치해석(기본)"],
        ["Time", "10 → 500", "관찰 시점(h), 5회 반복"],
        ["Precision", "10⁻⁷ (기본)", "결과 자릿수의 근거"],
    ]
    tbl(s, 7.6, 2.2, 5.25, rows, col_w=[1.3,1.7,2.2], size=12, row_h=0.56, bold_col0=True)
    tx(s, 7.6, 4.7, 5.25, 1.3,
       "GUI에서는 metric의 Expression(P{#Down1=1})을\n고르고 Time을 바꿔 Run — 5번.\n"
       "CLI의 for 루프가 이 반복을 대신합니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "1회차에서 본 창의 '재방문'. Time=500으로 바꾸는 것만 새로움.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "조작 정리와 전환", "여기까지 만든 것")
    rows = [
        ["구성", "설정", "비고"],
        ["place 3개", "Working(1), Down1(0), Down2(0)", "marking (1,0,0) 시작"],
        ["timed 2개", "Fail1 delay=100, Fail2 delay=50", "Exponential, 우선순위 기본"],
        ["arc 4개", "두 전이가 Working 공유", "경쟁 조건"],
        ["Token Game", "활성 2개 확인, 발화 → 흡수", "구조 검증 완료"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.5,3.4,2.9], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.0, 7.9, 0.8,
       "이제 남은 질문은 숫자 하나입니다 — 실제로 1/3과 2/3이 나오는가?\n결과를 읽습니다.",
       size=14, bold=True, color=INK, leading=1.3)
    stat(s, 8.8, 2.3, 4.0, "1/3 : 2/3", "유도한 첫 발화 확률 — 실측 대조 대기", color=AMBER, size=32, lsize=13)
    note(s, "약 105분 경과. 실행·해석 35분 + 비교·마무리로.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 결과 — 흡수 확률 표", "P{#Down1=1} · P{#Down2=1} · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["시각 t (h)", "P(Down1) 실측", "P(Down2) 실측", "합계", "1 − 합계 = '아직'"]]
    for t, p1, p2 in _rows("race"):
        rows.append([f"{t:g}", f"{p1:.6f}", f"{p2:.6f}", f"{p1+p2:.6f}", f"{1-p1-p2:.6f}"])
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.3,1.9,1.9,1.5,2.0], size=12.5, row_h=0.46, bold_col0=True)
    code_block(s, 8.4, 1.95, 4.4, 3.2, [
        "EIC",
        "RESULT,race,10,0.086393881,",
        "  0.17278781000000001",
        "RESULT,race,200,0.332506348,",
        "  0.665015063",
        "RESULT,race,500,0.33333109800000005,",
        "  0.666668738",
    ], size=10, title="stdout 원본 발췌")
    tx(s, 8.4, 5.35, 4.4, 1.0,
       "t=500h에서 소수 넷째 자리까지\n1/3=0.3333, 2/3=0.6667에 도달했습니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "합계 열과 '아직' 열은 손으로 만든 파생 열임을 구두로 명확히 — stdout엔 p1,p2만 있음.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "결과 해석 — 접근의 구조", "유한 시간의 값이 왜 1/3보다 작은가")
    tx(s, 0.55, 1.8, 12.2, 0.5,
       "P(Down1, t) = (1/3)(1 − e^(−0.03t))   — '탈출 확률 × 승자 비율'",
       size=17, bold=True, color=INK, font=F)
    rows = [
        ["시각", "실측 P(Down1)", "유도 (1/3)(1−e^(−0.03t))", "실측 P(Down2)", "유도 (2/3)(1−e^(−0.03t))"],
        ["10 h", "0.086394", "0.086394", "0.172788", "0.172788"],
        ["100 h", "0.316737", "0.316738", "0.633476", "0.633475"],
        ["200 h", "0.332506", "0.332507", "0.665015", "0.665014"],
        ["500 h", "0.333331", "0.333333", "0.666669", "0.666666"],
    ]
    tbl(s, 0.55, 2.4, 12.2, rows, col_w=[1.2,2.3,3.0,2.3,3.0], size=12.5, row_h=0.5, bold_col0=True)
    bullets(s, 0.62, 5.15, 12.0, 1.6, [
        ("유한 t의 의미", "아직 아무 고장도 안 난 확률 e^(−0.03t)만큼 '덜' 도착 — t=200h에서 0.25%"),
        ("수렴 속도", "시정수 1/0.03 ≈ 33h — 대략 100h이면 95%, 200h이면 99.75% 결정"),
        ("검산 관례", "실측과 유도의 차이 — t=200h까지 약 10⁻⁶, t=500h에서 약 2×10⁻⁶ (출처는 36장)"),
    ], size=13, gap=8)
    note(s, "유도 열 값은 15장 표의 식으로 계산한 것(손계산), 실측 열은 stdout. 구분 표시가 계획서 원칙.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "보존 검산 — '아직' 확률", "확률의 합이 늘 1임을 실측으로 확인")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["t (h)", "P(Down1)", "P(Down2)", "P(Working)=1−p1−p2", "e^(−0.03t) 유도"]]
    for t, p1, p2 in _rows("race"):
        rows.append([f"{t:g}", f"{p1:.6f}", f"{p2:.6f}", f"{1-p1-p2:.6f}", f"{math.exp(-0.03*t):.6f}"])
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.2,1.7,1.7,2.2,1.9], size=12.5, row_h=0.46, bold_col0=True)
    rect(s, 8.45, 2.0, 4.35, 2.8, fill=GTINT, round_=0.05)
    tx(s, 8.7, 2.25, 3.85, 0.4, "무엇을 검증했나", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.7, 2.7, 3.9, 1.9,
       "•  세 marking 확률의 합 = 1 (토큰 보존의 확률 버전)\n\n"
       "•  파생값 1−p1−p2가 유도식 e^(−0.03t)와 일치\n\n"
       "→ 모델·유도·실행이 서로를 확인합니다.",
       size=12, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.1, 7.6, 0.8,
       "파생 계산은 표 계산기·스크립트로 — Mercury 출력은 p1, p2뿐이라는 점을 기록에 남기세요.",
       size=12.5, color=MUTED)
    note(s, "16장 보존 논의의 실측 회수. '1−합계' 열이 곧 P{#Working=1}이기도 함(metric을 추가했다면).")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "두 곡선 — 시간에 따른 접근", "0에서 출발해 1/3·2/3으로 갑니다")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("P(Down1) — 1/3로")
    s2 = cd.add_series("P(Down2) — 2/3로")
    for t, p1, p2 in _rows("race_curve"):
        s1.add_data_point(t, p1); s2.add_data_point(t, p2)
    s3 = cd.add_series("기준선 1/3"); s3.add_data_point(0, 1/3); s3.add_data_point(250, 1/3)
    s4 = cd.add_series("기준선 2/3"); s4.add_data_point(0, 2/3); s4.add_data_point(250, 2/3)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 0.8
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2,0xE8,0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "흡수 확률"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series,
                          [PRIMARY, ACCENT, AMBER, AMBER], [2.5, 2.5, 1.2, 1.2]):
        ser.format.line.color.rgb = c; ser.format.line.width = Pt(wd)
    tx(s, 9.0, 2.2, 3.85, 2.9,
       "읽는 법\n\n"
       "•  파랑 P(Down1): 0 → 1/3 접근\n"
       "•  초록 P(Down2): 0 → 2/3 접근\n"
       "•  두 곡선의 비는 출발 직후부터\n"
       "    늘 1 : 2 — '탈출 × 비율' 구조\n"
       "•  약 100h부터 사실상 결정",
       size=13, color=TEXT, leading=1.4)
    tx(s, 9.0, 5.6, 3.85, 0.9,
       "초반 기울기가 총 rate 0.03 h⁻¹ —\n가파를수록 경쟁이 빨리 끝납니다.",
       size=12, color=MUTED, leading=1.3)
    footer(s, "데이터: results/race_curve_stdout.txt — 0–250h, 5h 간격 23점(실제 실행값)")
    note(s, "'비율 불변'이 관찰 포인트 — 어느 시점에서 나눠도 p2/p1=2. 방향 감각 정리.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "기준값 대조표", "오늘 결과 검증 — 유도 vs 실행")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값(손계산)", "실제 실행값(Mercury)", "절대 오차"],
        ["첫 발화 확률 P(Fail1)", "1/3 = 0.333333", "0.333331 (t=500h)", "2.2×10⁻⁶"],
        ["첫 발화 확률 P(Fail2)", "2/3 = 0.666667", "0.666669 (t=500h)", "2.1×10⁻⁶"],
        ["P(Down1, t=10h)", "0.086394", "0.086394", "< 1×10⁻⁶"],
        ["P(Down2, t=100h)", "0.633475", "0.633476", "< 1×10⁻⁶"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[3.0,2.8,3.4,1.6], size=12.5, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 5.15, 12.2, 0.5,
       "'실행값'은 t=500h의 흡수 확률 — 유한 시간의 몫은 e^(−15)/3 ≈ 1.0×10⁻⁷뿐이고, 2×10⁻⁶의 대부분은 수치해석 오차입니다.",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 5.75, 12.2, 1.0,
       "검산 관례(계획서) — 수치해석은 기준값과 절대 오차를 기록하고, 오차의 '출처'를 설명합니다.\n"
       "유한 시간 탓이라면 두 값이 모두 기준보다 작아야 하는데, P(Fail2)는 오히려 큽니다 — 남은 차이는 계산에서 온 것입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "유한 시간의 몫(1.0e-7)을 식으로 계산해 전체 차이(2e-6)와 견주면 나머지가 수치해석 오차임을 알 수 있다 — 이 구분이 이 장의 핵심 학습.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "'왜 1/3인가' 한 장 요약", "시간 비와 확률 비는 반대 방향")
    rect(s, 0.55, 1.8, 6.0, 2.2, fill=TINT, round_=0.06)
    tx(s, 0.85, 2.02, 5.5, 0.4, "시간으로 말하면", size=14.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.5, 5.5, 1.4,
       "Fail1은 평균 100h에 한 번, Fail2는 평균 50h에 한 번.\n"
       "Fail2가 '두 배 자주' — 시간 비 2 : 1.",
       size=14, color=TEXT, leading=1.35)
    rect(s, 6.8, 1.8, 6.0, 2.2, fill=GTINT, round_=0.06)
    tx(s, 7.1, 2.02, 5.5, 0.4, "확률로 말하면", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.1, 2.5, 5.5, 1.4,
       "먼저 발화할 확률은 1/3 : 2/3.\n"
       "자주 나는 쪽이 이길 확률도 정확히 두 배.",
       size=14, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.3, 12.25, 1.6, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.5, 11.7, 1.25,
       "역설처럼 들리는 지점 — '평균 100시간'이지 '100시간 뒤에 딱'이 아닙니다(무기억). 매 순간 두 시계의 상대 속도만 유의미하고,\n"
       "그 비가 0.01 : 0.02 = 1 : 2로 유지되므로 승률도 1 : 2. delay가 큰 쪽도 세 번에 한 번은 이깁니다(동시에 발화할 확률은 0).",
       size=13.5, color=TEXT, leading=1.4)
    footer(s, "일반화 — 경쟁하는 k개 timed 전이: P(i 승) = λᵢ/Σλ. 3·6회차에서 같은 골격이 재등장합니다")
    note(s, "학생 오개념('평균 100h니까 100h 근처에서 진다') 교정 장. 필요하면 질문으로 끌어내기.")

# ---------- F. 비교·확장 ----------
def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "F", "조건 변경 실험 — 개요", "18장 예측을 이제 검증합니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 0.9,
       "변경 — Fail2의 delay 50h → 25h. 나머지는 모두 고정.",
       size=20, bold=True, color=INK)
    rows = [
        ["항목", "기준 모델", "변경 모델", "고정 여부"],
        ["Fail1 delay", "100 h", "100 h", "고정"],
        ["Fail2 delay", "50 h", "25 h", "변경"],
        ["rate 비", "0.01 : 0.02", "0.01 : 0.04", "—"],
        ["예측 첫 발화", "1/3 : 2/3", "□ : □", "18장에서 계산"],
    ]
    tbl(s, 0.55, 3.5, 7.6, rows, col_w=[1.9,2.0,2.0,1.9], size=13, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 6.15, 7.6, 0.5, "통제된 비교 — 바꾸는 것 하나, 기록하는 것 둘(예측·실행).",
       size=13, bold=True, color=PRIMARY)
    rect(s, 8.4, 3.5, 4.4, 2.6, fill=ATINT, round_=0.05)
    tx(s, 8.65, 3.72, 3.9, 0.4, "예측 점검 질문", size=13.5, bold=True, color=AMBER)
    tx(s, 8.65, 4.15, 3.95, 1.85,
       "λ₂ = 1/25 = 0.04.\n비율 1 : 4를 정규화하면?\n\n합 5로 나눈 몫 — 1/5와 4/5.\n실행값은 다음 두 장.",
       size=13, color=TEXT, leading=1.4)
    note(s, "예측을 먼저 — 정답 1/5·4/5는 44장에서 공개.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "F", "변경 모델 — 한 줄 차이", ".mry의 diff가 곧 실험 설계")
    code_block(s, 0.55, 2.0, 7.3, 2.15, [
        [("SPN Race25 {", "E8EDF2")],
        [(" place Working(tokens=1);", "E8EDF2")],
        [(" place Down1(tokens=0);  place Down2(tokens=0);", "E8EDF2")],
        [(" timedTransition Fail1(inputs=[Working], outputs=[Down1], delay=100);", "E8EDF2")],
        [(" timedTransition Fail2(inputs=[Working], outputs=[Down2], delay=25);", "7FD1A8")],
        [(" ... (metric·main은 동일)", "8FA8BC")],
    ], size=10.5, title="race25.mry — 초록 줄만 변경")
    code_block(s, 8.15, 2.0, 4.65, 2.15, [
        [("$ java -jar Mercury6.2.jar -cli race25.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,race25,200,0.19998976300000001,", "E8EDF2")],
        [("  0.7999649360000001", "E8EDF2")],
        [("RESULT,race25,500,0.199996379,0.80000362", "E8EDF2")],
    ], size=10.5, title="실제 실행 출력")
    tx(s, 0.55, 4.5, 12.2, 0.5, "GUI라면 — Timed Transition Properties의 Delay 필드 50 → 25 한 곳만 고치고 같은 해석 실행.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.15, 12.2, 1.0,
       "재현성 — 모델 파일 한 줄의 차이로 결과가 어떻게 달라지는지 기록으로 남습니다.\n"
       "이것이 이 수업 패키지가 CLI(.mry)를 함께 쓰는 이유입니다(1회차에서 배운 대응).",
       size=13, color=MUTED, leading=1.3)
    note(s, "run_sample.py가 race25까지 자동 대조함을 언급 — 과제 재현 가이드.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "F", "변경 결과 대조", "예측 1/5·4/5 vs 실행")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["시각", "P(Down1) 실측", "유도 (1/5)(1−e^(−0.05t))", "P(Down2) 실측", "유도 (4/5)(1−e^(−0.05t))"],
        ["100 h", "0.198652", "0.198652", "0.794610", "0.794610"],
        ["200 h", "0.199990", "0.199991", "0.799965", "0.799964"],
        ["500 h", "0.199996", "0.200000", "0.800004", "0.800000"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.1,2.2,3.2,2.2,3.2], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.4, 12.2, 0.5,
       "확인 — Fail2를 더 자주 나게 하자 승률이 2/3 → 4/5로 올라갔습니다. 예측과 실행 일치.",
       size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    bullets(s, 0.62, 5.15, 12.0, 1.5, [
        ("수렴도 빨라짐", "총 rate 0.03 → 0.05 h⁻¹, 시정수 33h → 20h — t=100h이면 사실상 결정"),
        ("구조 불변", "탈출 확률 × 비율 구조는 그대로 — 파라미터만 바뀌면 식만 갱신하면 됩니다"),
    ], size=13, gap=8)
    note(s, "예측→실행→일치의 사이클 한 바퀴 완성. 7회차(정상상태 파라미터 변경)의 예행 연습.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "F", "1회차 모델은 왜 경쟁이 아닌가", "활성 marking이 같아야 경쟁입니다")
    chip(s, 0.55, 1.62, "모식도")
    draw_pn(s, 0.8, 2.3, s=0.78, up=1, down=0, names=True)
    tx(s, 0.8, 5.3, 5.85, 0.3, "1회차 모델 — 순환", size=13, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    pn_model(s, 7.1, 2.2, 5.4, 3.0,
             places=[("Working", 0.1, 0.5, 1), ("Down1", 0.93, 0.12, 0), ("Down2", 0.93, 0.88, 0)],
             transitions=[("F1", 0.5, 0.12, "timed", None), ("F2", 0.5, 0.88, "timed", None)],
             arcs=[("Working", "F1", "io", None), ("F1", "Down1", "io", None),
                   ("Working", "F2", "io", None), ("F2", "Down2", "io", None)],
             place_d=0.55, size=10)
    tx(s, 7.1, 5.3, 5.4, 0.3, "오늘 모델 — 경쟁 후 흡수", size=13, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    bullets(s, 0.62, 5.7, 12.0, 1.2, [
        ("왼쪽", "Fail은 (1,0)에서, Repair는 (0,1)에서만 활성 — 같은 순간에 둘 다 활성인 적 없음"),
        ("오른쪽", "Fail1·Fail2는 (1,0,0)에서 동시 활성 — 이것이 경쟁의 정의"),
    ], size=13, gap=7)
    note(s, "'경쟁=같은 marking에서 동시 활성' 정의 확정. 상태 그래프(10장)에서는 한 상태에서 나가는 화살표 2개.")

def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "경쟁이 실제 시스템에서", "같은 골격의 다른 질문들")
    cards = [
        ("고장 모드 경쟁", "전원·통신·디스크 — 어느 부품이 장비를 멈추는가", PRIMARY, TINT),
        ("복구 경로 선택", "캐시 복구 vs 재다운로드 — 무엇이 먼저 끝나는가", ACCENT, GTINT),
        ("보험·신뢰성", "두 부품 중 먼저 죽는 쪽이 정비 비용을 결정", AMBER, ATINT),
    ]
    for i, (t, d, c, tint) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 2.0, 3.9, 2.2, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.25, 3.4, 0.4, t, size=15, bold=True, color=c)
        tx(s, x+0.25, 2.75, 3.45, 1.3, d, size=13, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.6, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.8, 11.7, 1.15,
       "오늘의 경쟁은 timed 전이끼리였습니다. 하지만 실제 시스템의 갈림길 대부분은 '시간 0에 즉시' 갈라집니다 —\n"
       "캐시가 있으면 즉시 캐시 경로, 없으면 풀(pull) 경로. 이 즉시 분기의 가중치와 우선순위가 다음 3회차 주제입니다.",
       size=13.5, color=TEXT, leading=1.4)
    note(s, "연구 사례(1회차 10장 그림)의 cached/mirror 분기가 3회차 문법으로 정확히 구현됨을 예고.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "정리 — 오늘의 계산 골격", "환산 → 경쟁 → 비율")
    steps = [("환산", "delay 100h·50h\n→ rate 0.01·0.02 h⁻¹"),
             ("총강도", "Λ = 0.03 h⁻¹\n시정수 1/Λ ≈ 33h"),
             ("비율", "λ₁:λ₂ = 1:2\n→ 1/3 : 2/3"),
             ("시간 전개", "(k/3)(1−e^(−0.03t))\n→ 실측과 일치")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.75, 12.2, 0.5, "이 골격은 3회차(가중치 분기), 6회차(CTMC 전이율)에서 그대로 재등장합니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "검산 관례도 정착 — 유도(기준값)와 실행(실측)을 나란히 두고, 오차의 출처(유한 t·수치 정밀도)를 말로 설명.\n"
       "과제 보고서는 이 표 형식을 따릅니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "골격 카드 = 요약 슬라이드의 시각 버전. 48장 요약표와 대응.")

# ---------- G. 마무리 ----------
def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "G", "완성 모델·입력값 요약", "다음 회차에 이어질 개념들")
    rows = [
        ["구성", "이름", "설정", "비고"],
        ["place", "Working / Down1 / Down2", "marking 1 / 0 / 0", "흡수 둘"],
        ["timed transition", "Fail1 / Fail2", "Exponential 100 / 50 (h)", "경쟁 — 같은 입력 place"],
        ["지표", "p1, p2", "P{#Down1=1}, P{#Down2=1}", "transient, 관찰 10–500h"],
        ["핵심 결과", "0.333331 / 0.666669", "t=500h 흡수 확률", "기준 1/3·2/3와 일치"],
        ["변형", "race25", "Fail2 delay 25h", "1/5·4/5 확인"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.7,2.4,2.9,1.9], size=11.5, row_h=0.56, bold_col0=True)
    pn_model(s, 8.95, 2.1, 3.9, 2.5,
             places=[("W", 0.1, 0.5, 1), ("D1", 0.93, 0.12, 0), ("D2", 0.93, 0.88, 0)],
             transitions=[("F1", 0.5, 0.12, "timed", None), ("F2", 0.5, 0.88, "timed", None)],
             arcs=[("W", "F1", "io", None), ("F1", "D1", "io", None),
                   ("W", "F2", "io", None), ("F2", "D2", "io", None)],
             place_d=0.46, size=9)
    rect(s, 8.9, 4.75, 3.95, 1.75, fill=TINT, round_=0.05)
    tx(s, 9.15, 4.95, 3.5, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.15, 5.38, 3.5, 1.1,
       "models/ race.mry · race_curve.mry · race25.mry\nresults/ *_stdout.txt · execution.json",
       size=11, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 5.85, 8.15, 0.8,
       "다음 3회차 예고 — 시간이 0인 '즉시 전이'로 갈림길을 만들고, 가중치가 분기 확률을,\n우선순위가 경쟁 규칙을 바꿉니다. 오늘 골격(비율→정규화)이 그대로 쓰입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표 = 과제 '실행 기록' 양식. 3회차 예고의 '비율→정규화 재등장' 강조.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "G", "과제 안내", "개인 실습 — 예측을 먼저 적고 실행")
    tasks = [
        ("과제 ① — 비율 바꾸기", "Fail2 delay를 100h로(둘 다 100h) 만들어 실행. 첫 발화 확률 예측 후 대조.", "예: 1/2·1/2"),
        ("과제 ② — 역습 시나리오", "Fail1 delay 100h, Fail2 delay 400h. P(Fail1)을 예측하고 t=200h 값과 비교.", "예: 4/5·1/5, t=200h에서 얼마?"),
        ("과제 ③ — 기록 관행", "오늘 결과 표에 '유도 / 실측 / 오차 / 오차 출처' 네 열을 채워 제출.", "36장 형식"),
    ]
    for i, (t, d, hint) in enumerate(tasks):
        y = 1.85 + i*1.5
        rect(s, 0.55, y, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, 0.85, y+0.22, i+1, fill=PRIMARY, size=14, d=0.38)
        tx(s, 1.45, y+0.18, 4.2, 0.4, t, size=15, bold=True, color=INK)
        tx(s, 1.45, y+0.62, 8.3, 0.5, d, size=12.5, color=MUTED)
        tx(s, 9.9, y+0.55, 2.7, 0.5, hint, size=11.5, color=AMBER, font=F)
    footer(s, "제출 — 모델 파일·stdout·예측 메모. run_sample.py --model race 처럼 단일 모델 실행도 가능")
    note(s, "과제 2 답: 4/5·1/5. t=200h: (4/5)(1−e^(−0.0125·200))=e^(−2.5) 기반 계산 — 학생이 유도하게 둠.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "확인 문제", "덱 안에 해설이 있습니다")
    qs = [
        ("Q1", "Fail1 delay 100h, Fail2 delay 100h.\n첫 발화 확률은?",
         "1/2 · 1/2 — rate가 같으면 비율 1:1.\n(3회차 실측 0.499999999로 재확인 예정)"),
        ("Q2", "오늘 실측에서 t=10h의 P(Down1)은\n0.0864로 아직 1/3보다 훨씬 작다. 왜?",
         "아직 아무 고장도 안 난 확률 e^(−0.3)=0.741이\n크기 때문 — 탈출 확률 0.259 × 1/3."),
        ("Q3", "delay에 0.01을 입력하면 어떤 모델이 되는가?",
         "평균 0.01h(36초)마다 고장 — 100h가 아니라\n만 배 빠른 모델. delay는 평균시간이지 rate가 아니다."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.55 + (i % 3)*4.15
        rect(s, x, 2.0, 3.9, 3.7, fill=TINT if i % 2 == 0 else GTINT, round_=0.06)
        tx(s, x+0.25, 2.25, 1.0, 0.4, no, size=18, bold=True, color=PRIMARY)
        tx(s, x+0.25, 2.75, 3.4, 1.1, q, size=13.5, bold=True, color=INK, leading=1.3)
        tx(s, x+0.25, 4.0, 3.45, 1.55, "해설 — " + a, size=11.5, color=MUTED, leading=1.35)
    tx(s, 0.55, 6.1, 12.2, 0.6,
       "해설은 각각 17장·10장·6장에 근거가 있습니다 — 덱을 다시 읽으며 확인하세요.",
       size=12.5, color=MUTED)
    note(s, "확인 문제 원칙(계획서): 해설이 덱 안에 있어야 함. 각 문제의 근거 장 번호로 self-check 유도.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "다음 회차 예고", "즉시 전이 — 시간 0의 갈림길")
    pn_model(s, 0.7, 2.15, 5.6, 3.2,
             places=[("Choice", 0.1, 0.5, 1), ("A", 0.9, 0.15, 0), ("B", 0.9, 0.85, 0)],
             transitions=[("GoA", 0.5, 0.15, "imm", "가중치 1"), ("GoB", 0.5, 0.85, "imm", "가중치 3")],
             arcs=[("Choice", "GoA", "io", None), ("GoA", "A", "io", None),
                   ("Choice", "GoB", "io", None), ("GoB", "B", "io", None)],
             place_d=0.58, size=11)
    tx(s, 0.7, 5.35, 5.6, 0.4, "검은 막대 = immediate transition", size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 6.8, 2.2, 6.0, 3.6, [
        ("오늘과 다른 점", "timed(흰 막대)가 시간을 두고 경쟁했다면, immediate(검은 막대)는 시간 0에 발화"),
        ("가중치", "같은 우선순위에서 1:3이면 1/4·3/4 — 오늘의 '비율→정규화'와 같은 골격"),
        ("우선순위", "하나라도 높으면 가중치와 무관하게 그쪽이 독식 — 경쟁 규칙 자체가 바뀜"),
        ("어디에 쓰나", "정책·경로 선택: 캐시 있으면 캐시, 없으면 풀 — 모델의 if문"),
    ], size=13.5, gap=11)
    note(s, "다음 회차 첫 30분은 이 그림에서 출발. 3회차 모델 branch_weight.mry 미리 열어두면 좋음.")

def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "2회차 마무리 — 오늘의 한 줄", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "48 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.4, 11.6, 1.3,
       "“경쟁하는 전이의 승률은 rate의 비 —\nλ₁/(λ₁+λ₂), 나머지는 시간이 결정한다.”",
       size=24, bold=True, color=WHITE, leading=1.35)
    items = [
        ("환산", "delay 100h·50h → 0.01·0.02 h⁻¹"),
        ("유도", "첫 발화 1/3·2/3, 전개식 (k/3)(1−e^(−0.03t))"),
        ("실행", "t=500h 0.333331·0.666669 — 1/3·2/3와 차이 약 2×10⁻⁶"),
        ("검증", "확률 합=1(보존), 오차 출처 구분(유한 t·수치해석)"),
        ("확장", "delay 25h 변경 → 1/5·4/5 예측·확인"),
    ]
    for i, (t, d) in enumerate(items):
        x = 0.9 + (i % 3)*3.95; y = 3.3 + (i//3)*1.6
        rect(s, x, y, 3.65, 1.3, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.22, y+0.18, 3.2, 0.35, t, size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.22, y+0.58, 3.25, 0.6, d, size=11, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    note(s, "한 줄 요약은 과정 전체에서 반복될 공식. 칠판에 남겨두고 3회차 시작 때 다시 읽기.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "2회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "세 timed 전이가 경쟁: delay 100h, 200h, 300h.\n각각이 먼저 발화할 확률은?",
         "rate 0.01 : 0.005 : 0.00333 → 합 0.01833.\n확률 6/11 : 3/11 : 2/11. (rate 비 6:3:2)"),
        ("Q2", "P(Down1, t) + P(Down2, t) = 0.5인 시각은?\n(대략으로 좋다)",
         "1−e^(−0.03t)=0.5 → t = ln2/0.03 ≈ 23h.\n'탈출 절반' 시각은 시정수×ln2."),
        ("Q3", "경쟁에서 이긴 뒤 진 전이의 시계는?",
         "취소된다 — 발화하지 못하고 사라짐.\n무기억성 덕분에 다음 경쟁에 흔적이 남지 않는다."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "과제 ①·②·③(45장) 제출 — 예측 메모와 stdout 원본을 함께.",
       size=12, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q1은 과제 2(4/5·1/5)보다 한 단계 위. Q2의 ln2×시정수는 11회차 생존확률과 연결.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 3회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 10.5, 1.0, "다음 주제 — 즉시 전이의 가중치와 우선순위",
       size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.0, 0.8,
       "시간이 0인 갈림길. 가중치 1:3이 1/4·3/4를 만들고, 우선순위가 경쟁 규칙을 바꿉니다.\n오늘의 '비율 → 정규화' 골격이 그대로 이어집니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "다음 회차 준비물: 오늘 race.mry 열어보기 + 매뉴얼 Immediate Transition Properties(3회차 덱에서 다시).")
