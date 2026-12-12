# -*- coding: utf-8 -*-
"""18회차 슬라이드 26–50번 — 종합 예제 ② 대기열 용량 선택."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.util import Inches, Pt

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

import slides_a as SA
_qnet = SA._qnet
MM11, MM12, MM13, MM14 = SA.MM11, SA.MM12, SA.MM13, SA.MM14
GREEN_D = RGBColor(0x14, 0x6A, 0x3A)
AMBER_D = AMBER

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "네 파일의 diff — 총람", "실험 설계가 곧 파일 차이")
    code_block(s, 0.55, 2.05, 7.9, 2.9, [
        [("# free 초기 토큰 (용량 k)", "8FA8BC")],
        [("mm11: place free(tokens=1);   mm12: place free(tokens=2);", "E8EDF2")],
        [("mm13: place free(tokens=3);   mm14: place free(tokens=4);", "E8EDF2")],
        [("", "E8EDF2")],
        [("# metric full — 만원의 정의", "8FA8BC")],
        [("mm11: P{#buffer=1}  mm12: P{#buffer=2}", "E8EDF2")],
        [("mm13: P{#buffer=3}  mm14: P{#buffer=4}", "E8EDF2")],
        [("", "E8EDF2")],
        [("# 나머지(place·enter·loss·억제·generate·service·nq·busy) — 전부 동일", "8FA8BC")],
    ], size=10.5, title="k 시리즈 4종 — 다른 줄만 모으면 두 줄")
    rows = [
        ["k", "바뀐 곳", "개수"],
        ["1 → 2 → 3 → 4", "free(tokens=k)", "1곳"],
        ["", "metric full 식 P{#buffer=k}", "1곳"],
        ["", "RESULT 태그", "이름만"],
    ]
    tbl(s, 0.55, 5.25, 7.9, rows, col_w=[2.2,3.9,1.0], size=11, row_h=0.48, bold_col0=True)
    rect(s, 8.75, 2.05, 4.05, 3.9, fill=GTINT, round_=0.05)
    tx(s, 9.0, 2.28, 3.55, 0.4, "diff 곧 실험", size=13.5, bold=True, color=GREEN_D)
    tx(s, 9.0, 2.72, 3.6, 3.0,
       "네 모델의 차이가 두 줄이므로 —\n\n"
       "•  무엇 때문에 결과가 달라졌는지\n    논쟁의 여지가 없음\n"
       "•  누가 봐도 같은 실험 재현 가능\n"
       "•  k=5 후보가 필요해지면\n    똑같은 두 줄만 추가\n\n"
       "재현 패키지의 핵심 자산(45장).",
       size=12, color=TEXT, leading=1.4)
    note(s, "'diff=실험'이 15회차 27장에서 시작해 18회차에 와서 완성형이 됨 — 파일 관리가 곧 실험 관리.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "net 구조 — 네 후보가 같은 그림", "바꾸는 것은 토큰뿐입니다")
    chip(s, 0.55, 1.62, "모식도")
    _qnet(s, 0.7, 2.3, w=6.6, h=2.6, k=4)
    tx(s, 0.7, 5.15, 6.6, 0.4, "mm14(k=4) — 구조는 mm11과 완전히 동일한 net",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["요소", "k=1..4 공통", "k에 따라 다른 것"],
        ["place 3", "buffer·free·generated", "free 초기 토큰 = k"],
        ["즉시 2", "enter·loss", "없음"],
        ["timed 2", "generate 1.25h·service 1h", "없음"],
        ["억제 1", "free ⇢ loss", "없음"],
        ["metric 3", "full·nq·busy", "full 식의 k"],
    ]
    tbl(s, 7.6, 2.2, 5.2, rows, col_w=[1.1,2.3,1.8], size=10.5, row_h=0.56, bold_col0=True)
    tx(s, 7.6, 5.7, 5.2, 0.9,
       "'용량 선택'이 구조 설계가 아니라\n초기화 선택이라는 점 — 15회차부터\n유지된 이 모델의 가장 큰 미덕입니다.",
       size=12, color=TEXT, leading=1.3)
    note(s, "구조 불변·초기값만 변경 — 16회차 오류 진단(free=0)이 같은 지점을 찌른 이유이기도 함.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "Stationary Analysis — 결과 확인", "metric 갱신 화면(17회차와 동일 운용)")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig90_stationary_metric_updated.png", 5.35, 1.95, 7.45, 3.3)
    tx(s, 5.35, 5.3, 7.45, 0.3, "Stationary Analysis 후 metric이 갱신된 모습 (매뉴얼 Figure 90)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["실행 후 확인", "mm14 기대값"],
        ["full (만원)", "0.121847"],
        ["nq (평균 고객)", "1.563065"],
        ["busy (가동률)", "0.702523"],
        ["판정", "만족(≤0.20) — 과잉"],
    ]
    tbl(s, 0.55, 1.95, 4.5, rows, col_w=[2.3,2.2], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.0, 4.5, 1.4,
       "GUI에서는 metric 값이 그림 아래\n트리에 갱신됩니다 — CLI 기록은\nresults/의 stdout을 쓰는 것이\n관례(17회차 30장).",
       size=12, color=MUTED, leading=1.35)
    note(s, "Figure 90은 매뉴얼 예시 값 — 우리 값이 아님을 재확인. '실행 후 확인 표'가 12장 기준값과 같은지 대조 습관화.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "Experiment — K 스윕 시연", "후보 넷을 한 번에 돌립니다 (강사 시연)")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig91_stationary_experiment.png", 0.7, 2.0, 4.4, 3.2)
    tx(s, 0.7, 5.3, 4.4, 0.3, "SPN Experiment 대화상자 (매뉴얼 Figure 91)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "시연 값", "뜻"],
        ["Parameter", "K (definition)", "용량 변수"],
        ["Min / Max", "1 / 4", "후보 k=1..4"],
        ["Type / Interval", "Linear / 1", "정수 스텝"],
        ["Metric", "full (π_k)", "차단확률"],
    ]
    tbl(s, 5.55, 2.05, 7.3, rows, col_w=[2.0,2.3,3.0], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 5.55, 5.05, 7.25, 1.3,
       "결과 표·그래프에 k별 만원확률이 한눈에 — 목표 0.20 아래로 내려가는 첫 k를\n그래프에서 바로 읽을 수 있습니다(34장 차트와 같은 모양).\n"
       "CLI 네 파일은 이 스윕의 기록판 — GUI 시연 + CLI 기록의 분업(16회차 관례).",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "시연 그림은 매뉴얼 예시 — '표+그래프' 형태만 차용. 우리 값으로는 34장 차트가 같은 역할.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "run_sample.py — 판정 자동화", "실행기가 최소 k까지 골라 줍니다")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.9, 3.3, [
        [("$ cd lectures/lecture18", "8FA8BC")],
        [("$ python3 run_sample.py", "8FA8BC")],
        [("", "E8EDF2")],
        [("MODELS = [mm11, mm12, mm13, mm14]   TARGET = 0.20", "8FA8BC")],
        [("", "E8EDF2")],
        [("extra_check:", "8FA8BC")],
        [(" block[k] = 실행값(full) — k=1..4", "E8EDF2")],
        [(" best = min(k such that block[k] <= TARGET)", "7FD1A8")],
        [(" 통과 = (best == 3) and (block[mm12] > TARGET)", "7FD1A8")],
    ], size=10.5, title="run_sample.py 발췌 요약 (extra_check)")
    tx(s, 8.75, 2.2, 4.05, 3.9,
       "실행기의 extra_check —\n\n"
       "•  네 모델 실행 → k별 차단 수집\n"
       "•  최소 충족 k 계산(=3)\n"
       "•  'k=2는 실패, k=3은 성공'이라는\n    판정 자체를 자동 검증\n\n"
       "판정 논리(8장)를 코드로 옮기면\n사람의 눈이 빠져도 안심입니다 —\n재현 패키지의 완성형.",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "'판정도 검증 대상' — 13장 손 판정표와 extra_check 결과가 일치함을 결과 장(36장)에서 확인.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "조작 정리와 전환", "실행 앞 상태 점검")
    rows = [
        ["준비물", "상태", "역할"],
        ["mm11·mm12", "기존(15회차)", "k=1·2 실행값 재인용"],
        ["mm13", "기존(16회차)", "k=3 — 오늘의 선택 후보"],
        ["mm14", "오늘 신규", "k=4 — 과잉 검증용"],
        ["기준값", "12장 표 완비", "예측 먼저 — 대조 대기"],
        ["판정기", "run_sample extra_check", "최소 k 자동 검증"],
    ]
    tbl(s, 0.55, 1.95, 8.15, rows, col_w=[2.2,2.6,3.3], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.15, 8.15, 0.8,
       "실험의 4분의 3은 기존 기록, 새 파일은 하나 — 이것이 기록을 쌓은 사람의 속도입니다.\n이제 표와 차트로 답합니다.",
       size=14, bold=True, color=INK, leading=1.3)
    rect(s, 8.95, 2.0, 3.9, 3.5, fill=ATINT, round_=0.05)
    tx(s, 9.2, 2.22, 3.4, 0.4, "결과 읽기 순서", size=13.5, bold=True, color=AMBER)
    tx(s, 9.2, 2.68, 3.45, 2.6,
       "① 4행 비교표(33장)\n"
       "② 차단 차트 + 목표선(34장)\n"
       "③ 평균·처리율 차트(35장)\n"
       "④ 선택 근거 판정표(36장)\n"
       "⑤ 대조·검산(37·38장)\n\n"
       "표→그림→판정→검증의 순서가\n곧 보고서 순서(18장).",
       size=12, color=TEXT, leading=1.45)
    note(s, "약 95분 경과. 결과 섹션이 보고서 3–5쪽의 재료 목록과 1:1 — 읽는 순서 자체가 문서 구조.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 결과 — 원본 출력", "네 줄, 전부 stdout 그대로")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.0, 7.9, 4.3, [
        "EIC",
        "RESULT,mm11,0,0.4444444444444444,",
        "  0.4444444444444444,0.4444444444444444",
        "EIC",
        "RESULT,mm12,0,0.26229506351396237,",
        "  0.8524589876883859,0.5901639241744235",
        "EIC",
        "RESULT,mm13,0,0.17344169698786943,",
        "  1.2249321452147592,0.6612465886524607",
        "EIC",
        "RESULT,mm14,0,0.12184667573941732,",
        "  1.563064938271657,0.7025225657205457",
    ], size=10.5, title="results/*_stdout.txt 네 파일의 RESULT 행")
    tx(s, 8.75, 2.15, 4.05, 4.2,
       "읽는 순간의 눈 —\n\n"
       "•  mm11·mm12 — 15회차\n"
       "•  mm13 — 16회차 실행값\n"
       "•  mm14 — 오늘의 새 줄\n\n"
       "첫 열(만원)만 슬쩍 보면:\n0.4444 → 0.2623 → 0.1734 →\n0.1218 — 목표 0.20은 세\n번째와 네 번째 사이.\n"
       "형식은 RESULT,태그,0,full,nq,busy.",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "'눈으로 먼저 판정' — 첫 열 스캔만으로 k=3이 첫 만족임이 보임. 그 다음 표가 형식화.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "결과 — 4행 비교표", "보고서 4쪽의 본문 표")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["k", "만원확률(실행값)", "평균 고객(명)", "가동률", "처리율(명/h)", "판정"],
        ["1", "0.444444", "0.444444", "0.444444", "0.444444", "탈락"],
        ["2", "0.262295", "0.852459", "0.590164", "0.590164", "탈락"],
        ["3", "0.173442", "1.224932", "0.661247", "0.661247", "선택"],
        ["4", "0.121847", "1.563065", "0.702523", "0.702523", "과잉"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[0.5,2.3,2.1,1.8,2.1,1.1], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.85, 12.0, 1.7, [
        ("처리율 = busy×μ(=1) 파생", "stdout에는 busy까지 — μ·λ 곱은 기록에 계산식으로 남깁니다(38장)"),
        ("k=4의 세 값이 오늘의 새 실측", "0.121847·1.563065·0.702523 — 12장 기준값과 대조(37장)"),
        ("판정 열", "0.20 기준 — run_sample extra_check가 같은 판정을 자동 출력(30장)"),
    ], size=12.5, gap=8)
    note(s, "판정 열이 표의 결론 — 13장 손 판정과 실행값 판정이 같은지 확인하는 것이 이 장의 검증 포인트.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "차트 ① — 차단확률과 목표선", "목표와 만나는 지점이 답입니다")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("만원확률 π_k (실행값)")
    s2 = cd.add_series("목표 0.20")
    for k, (f, n, b) in ((1, MM11), (2, MM12), (3, MM13), (4, MM14)):
        s1.add_data_point(k, f)
    s2.add_data_point(1, 0.20); s2.add_data_point(4, 0.20)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES, Inches(0.55), Inches(1.95),
                            Inches(7.9), Inches(4.55), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 0.5
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2,0xE8,0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "차단확률"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "용량 k"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series, [PRIMARY, AMBER], [2.5, 1.5]):
        ser.format.line.color.rgb = c; ser.format.line.width = Pt(wd)
    tx(s, 8.85, 2.2, 3.95, 3.3,
       "읽는 법\n\n"
       "•  파랑 곡선이 앰버 목표선을\n    처음으로 내려다보는 k=3\n"
       "•  k=2(0.2623)는 선 위 — 탈락\n"
       "•  k=4는 더 내려가지만 목표는\n    이미 채움 — 여유일 뿐\n\n"
       "차트 하나가 판정 전부를 말합니다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "데이터 — results/mm11..mm14_stdout.txt 실측 · 목표선 0.20(예시 목표, 6장)")
    note(s, "'교차 지점 = 선택' 그림 — 13장 판정표의 그래프 버전. 보고서 4쪽의 대표 그림으로 채택 권장.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "차트 ② — 대가의 축", "평균 고객은 계속 늘고 처리율은 포화됩니다")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("평균 고객 E{#buffer} (명)")
    s2 = cd.add_series("처리율 X (명/h)")
    for k, (f, n, b) in ((1, MM11), (2, MM12), (3, MM13), (4, MM14)):
        s1.add_data_point(k, n); s2.add_data_point(k, b)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES, Inches(0.55), Inches(1.95),
                            Inches(7.9), Inches(4.55), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 1.8
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2,0xE8,0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "명 · 명/h"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "용량 k"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series, [AMBER, GREEN_D], [2.5, 2.5]):
        ser.format.line.color.rgb = c; ser.format.line.width = Pt(wd)
    tx(s, 8.85, 2.2, 3.95, 3.3,
       "읽는 법\n\n"
       "•  앰버 평균 고객 — 가파른 직선\n    (0.44→1.56명): 대가의 축\n"
       "•  초록 처리율 — λ=0.8에 눕는\n    포화 곡선: 덤의 축\n"
       "•  두 그래프의 성격 차이가\n    '최소 k' 원칙의 그림 근거\n\n"
       "34장과 같은 페이지에 두면\n선택 스토리가 완성됩니다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "데이터 — 실측(mm11..mm14) · 처리율 = busy×μ 파생 계산")
    note(s, "'직선 vs 포화' 대비가 트레이드오프의 본질 — 평균 고객은 k에 거의 비례해 늘지만 차단·처리율의 개선은 줄어듦.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "선택 근거 — k=3", "보고서 5쪽의 판정표")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["항목", "k=2", "k=3", "k=4"],
        ["차단확률(실행값)", "0.262295", "0.173442", "0.121847"],
        ["목표 ≤ 0.20", "미달 (초과 0.062)", "달성 (여유 0.027)", "달성 (여유 0.078)"],
        ["최소 충족", "—", "예 → k* = 3", "아니오"],
        ["평균 고객(대가)", "0.852459명", "1.224932명", "1.563065명"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.6,3.0,3.4,3.2], size=12, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 5.15, 12.2, 0.5,
       "판정 문장 — “k=2는 목표 미달, k=3이 목표를 만족하는 최소 후보이므로 k=3을 선택한다.”",
       size=15, bold=True, color=INK)
    tx(s, 0.55, 5.7, 12.2, 1.2,
       "근거의 구조 — ① 실행값(사실) ② 목표와의 비교(판정) ③ 최소성(원칙) ④ 대가(공시). 네 요소가 갖춰지면\n"
       "누가 읽어도 같은 결론에 도달합니다 — 반복 가능한 설계 판단의 문법입니다. extra_check(30장)가 ①·②·③을 자동 검증했습니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "판정 문장이 보고서 결론 문단(15장 초안)의 실행값 버전 — 소수점만 갱신해 완성. '4요소' 체크리스트로 다른 설계에도 적용.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "기준값 대조표", "손계산 vs 실행 — k=1..4 전 지표")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["k", "만원(기준/실행)", "평균(기준/실행)", "가동(기준/실행)"],
        ["1", "0.444444 / 0.444444", "0.444444 / 0.444444", "0.444444 / 0.444444"],
        ["2", "0.262295 / 0.262295", "0.852459 / 0.852459", "0.590164 / 0.590164"],
        ["3", "0.173442 / 0.173442", "1.224932 / 1.224932", "0.661247 / 0.661247"],
        ["4", "0.121847 / 0.121847", "1.563065 / 1.563065", "0.702523 / 0.702523"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[0.5,3.8,3.95,3.95], size=12, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.9, 12.2, 0.5,
       "열두 값 전부 소수 6자리 일치(오차 <3×10⁻⁸, direct 수치오차) — 선택의 재료가 전부 검증된 숫자입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.5, 12.2, 0.9,
       "k=4의 기준값은 12장에서 처음 계산한 값 — 실행값(0.12184667573941732 외)과 일치하며\n"
       "공식의 예측 범위가 후보 집합 전체로 확장되었음을 확인합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "run_sample CHECKS 4항목(mm12·mm13·mm14 차단, k=3 평균) tol 5e-8 자동 통과 — 15·16회차 대조의 최종 확장판.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "검산 — 처리율 두 경로 × 4후보", "모든 k에서 관계가 닫힙니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["k", "μ×busy (실행값 busy)", "λ(1−π_k)", "일치?"],
        ["1", "1 × 0.444444 = 0.444444", "0.8 × 0.555556 = 0.444444", "예"],
        ["2", "1 × 0.590164 = 0.590164", "0.8 × 0.737705 = 0.590164", "예"],
        ["3", "1 × 0.661247 = 0.661247", "0.8 × 0.826558 = 0.661247", "예"],
        ["4", "1 × 0.702523 = 0.702523", "0.8 × 0.878153 = 0.702523", "예"],
    ]
    tbl(s, 0.55, 2.0, 7.9, rows, col_w=[0.5,3.0,3.2,0.9], size=11.5, row_h=0.56, bold_col0=True)
    rect(s, 8.7, 2.0, 4.1, 3.2, fill=GTINT, round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "관계 검산의 의미", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.95, 2.7, 3.65, 2.3,
       "값 검산(37장)은 '숫자가 맞는가',\n관계 검산은 '숫자들끼리 모순이\n없는가'를 봅니다.\n\n"
       "4개 후보 전부에서 두 경로가\n일치 — π·metric·모델이 하나의\n일관된 세계를 이룹니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.4, 7.9, 1.0,
       "파생 계산 관례 — 두 경로 모두 stdout에 없는 계산(μ·λ 곱). 계산식을 표에 그대로 남겨\n재현자가 따라 칠 수 있게 하는 것이 17회차에서 정한 보고서 규칙입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'값 검증+관계 검증' 2층 — 16회차 검증 3층 중 수치 층의 세부. 선택 문제는 근거 숫자의 무결성이 생명.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "트레이드오프 해석 — k=4를 안 고른 이유", "여유와 과잉 사이")
    rows = [
        ["지표", "k=3 (선택)", "k=4 (기각)", "k=4를 고르면 얻는 것"],
        ["차단확률", "0.173442", "0.121847", "−0.052 (이미 만족한 밑으로)"],
        ["평균 고객", "1.224932명", "1.563065명", "+0.338명 (대기 공간·체류 부담)"],
        ["공간", "대기석 2", "대기석 3", "+1석 (매장 1칸)"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.7,2.0,2.0,6.5], size=12, row_h=0.6, bold_col0=True)
    bullets(s, 0.62, 4.7, 12.0, 1.7, [
        ("기각의 논리", "목표 0.20이 요구하지 않은 개선 — 비용(공간·평균 대기)만 확실하게 늘어남(최소 충족 원칙)"),
        ("단, 여유가 가치 있는 경우", "λ가 불확실하거나 목표가 곧 강화될 전망이면 k=4의 여유 0.078은 '보험'이 됩니다"),
        ("그 판단의 도구", "λ 시나리오(42장)와 감도 분석(16회차) — 오늘은 목표가 주어진 문제로 k=3으로 답합니다"),
    ], size=12.5, gap=8)
    note(s, "'안 고른 이유'를 쓰는 보고서가 신뢰를 얻음 — 대안 검토 기록. 42장이 '여유'의 실제 시험(λ×2)이 됨.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "결과 요약 — 선택 카드", "보고서 결론의 최종형")
    rect(s, 0.55, 1.9, 4.6, 3.4, fill=GTINT, round_=0.06)
    tx(s, 0.85, 2.15, 4.1, 0.4, "결정", size=14, bold=True, color=GREEN_D)
    tx(s, 0.85, 2.6, 4.1, 1.0, "k = 3", size=46, bold=True, color=INK)
    tx(s, 0.85, 3.75, 4.15, 1.4,
       "차단 0.173442 ≤ 0.20 (첫 만족)\n평균 고객 1.224932명 감수\n처리율 0.661247명/h",
       size=13, color=TEXT, leading=1.45)
    rows = [
        ["근거", "값", "출처"],
        ["k=2 미달", "0.262295 > 0.20", "실행값 mm12"],
        ["k=3 달성", "0.173442 ≤ 0.20", "실행값 mm13"],
        ["최소성", "만족 후보 중 최소", "판정 원칙(8장)"],
        ["전 지표 검증", "12값 6자리 일치", "37·38장"],
    ]
    tbl(s, 5.5, 1.95, 7.3, rows, col_w=[2.1,2.7,2.5], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.6, 12.25, 0.9,
       "선택(k=3)은 예측(13장)과 실행(36장)이 같은 결론에 도달하면서 확정되었습니다 —\n"
       "모델이 먼저 답을 예고하고, 실행이 서명한 셈입니다.",
       size=13.5, bold=True, color=INK, leading=1.35)
    note(s, "s05 예약 카드의 확정판 — 초록 카드가 두 번 등장(예약→확정)하며 '예측-실행 일치'의 구조를 시각화.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "조건 명시 — 결론의 유효 범위", "보고서 마지막 전제 장")
    rect(s, 0.55, 1.95, 7.4, 2.9, fill=WHITE, line=PRIMARY, lw=1.4, round_=0.05)
    tx(s, 0.85, 2.2, 6.9, 0.4, "전제 조건 문장 (보고서 게재용)", size=13.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.68, 6.95, 2.0,
       "“본 선택(k=3)은 다음 조건에서 유효하다 —\n"
       "  · 도착률 λ = 0.8/h (평균 간격 1.25h)\n"
       "  · 서비스율 μ = 1/h (평균 1h), 단일 서버\n"
       "  · 도착·서비스 지수분포 가정\n"
       "  · 목표 차단확률 0.20 (예시 목표)”",
       size=13.5, color=TEXT, leading=1.5)
    rows = [
        ["조건이 깨지면", "일어나는 일"],
        ["λ 상승", "π 재계산 — k 재선택 (42장)"],
        ["μ 상승", "ρ 감소 — 더 작은 k 가능(16회차 B)"],
        ["목표 강화", "더 큰 k 필요 (0.15면 k=4)"],
        ["비지수 도착", "π 공식 무효 — 시뮬레이션(12·13회차)"],
    ]
    tbl(s, 8.25, 1.95, 4.55, rows, col_w=[1.6,2.95], size=11, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.15, 12.2, 0.9,
       "조건 명시는 결론의 약점이 아니라 사용 설명서입니다 — 어디까지 믿고, 어디서부터 다시\n계산해야 하는지를 다음 사람에게 넘깁니다. 42장에서 첫 조건(λ)을 직접 시험합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "17회차 43장(한계)의 대응물 — 조건 명시가 '다음 계산 지점'까지 지정하는 표. 42장에서 λ 행을 직접 시험.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "예측 회수 — λ가 2배가 되면", "k=3의 유효 기간 시험 (16장 회수)")
    chip(s, 0.55, 1.62, "예측")
    rows = [
        ["k", "ρ=1.6 비율의 π_k", "≤ 0.20 ?", "판정"],
        ["1", "1.6/2.6 = 0.615385", "아니오", "탈락"],
        ["2", "2.56/5.16 = 0.496124", "아니오", "탈락"],
        ["3", "4.096/9.256 = 0.442519", "아니오", "탈락 — k=3 붕괴"],
        ["4", "6.5536/15.8096 = 0.414625", "아니오", "탈락"],
        ["k→∞", "(ρ−1)/ρ = 0.375", "아니오", "용량으론 불가능"],
    ]
    tbl(s, 0.55, 2.0, 7.4, rows, col_w=[0.7,2.9,1.4,2.4], size=11.5, row_h=0.5, bold_col0=True)
    rect(s, 8.25, 2.0, 4.55, 3.6, fill=ATINT, round_=0.05)
    tx(s, 8.5, 2.25, 4.05, 0.4, "결론의 사망 선고와 재설계", size=13.5, bold=True, color=AMBER)
    tx(s, 8.5, 2.72, 4.1, 2.7,
       "ρ>1이면 k를 아무리 늘려도\n차단은 0.375 아래로 못 내려갑니다.\n\n"
       "재선택의 축이 바뀝니다 —\n"
       "•  μ 올리기(서버 증설·인력)\n•  λ 관리(예약·평시 분산)\n\n"
       "조건 명시(41장)가 예언했던 대로 —\n'다시 계산해야 하는 지점'입니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.85, 12.2, 0.7,
       "16장 예측 회수 — k=3 선택은 λ=0.8에서만 정답. 설계 결론은 조건을 적은 종이와 함께 유효합니다.",
       size=13.5, bold=True, color=INK)
    note(s, "ρ>1 극한 (ρ−1)/ρ 유도는 분모의 등비급수 합(15회차 44장)에서 — 유도는 15·16회차 범위를 재사용.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "과정 전체 회고", "1회차 장비 한 대에서 18회차 설계 결정까지")
    rows = [
        ["회차", "한 줄", "남은 자산"],
        ["1–2", "Petri net 기초·경쟁", "marking·delay→rate·보존"],
        ["3–5", "즉시 전이·자원·불변량", "억제 arc·Token Game 진단"],
        ["6–8", "CTMC·π·보상", "상세평형·metric 문법"],
        ["9–11", "비교·과도·흡수", "개선량 표·생존확률"],
        ["12–14", "시뮬레이션·분포", "신뢰구간·워밍업·Erlang"],
        ["15–16", "유한 대기열·민감도", "π_k 공식·스윕·오류 진단"],
        ["17–18", "종합 예제 ①·②", "뼈대 5단·오늘의 선택 k=3"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[1.2,4.2,6.8], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 6.1, 12.2, 0.9,
       "처음의 질문은 “이 장비가 왜 멈추나”였고, 마지막 질문은 “몇 자리를 지을까”였습니다.\n"
       "같은 도구(place·전이·π·보상)가 자라서 설계 판단을 내리고 있습니다 — 이 성장 경로가 과정의 산출물입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "회고 표가 SYLLABUS 목차와 1:1 — 학생 자신의 '자산 목록'으로 읽게 하기. 프로젝트 주제 선정의 재료.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "정리 — 설계 사이클의 골격", "두 종합 예제가 남긴 공통 뼈대")
    steps = [("목표·질문", "차단 ≤ 0.20\n후보 k=1..4"),
             ("모델·예측", "π_k 공식으로\n전후보 계산"),
             ("실행·대조", "run_sample\n기준값·판정 자동"),
             ("선택", "최소 충족 k=3\n+ 대가 공시"),
             ("조건·재현", "유효 범위·λ 시나리오\n실행 명령")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*2.5
        rect(s, x, 2.2, 2.3, 1.9, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+0.92, 2.4, i+1, fill=PRIMARY, size=14, d=0.38)
        tx(s, x+0.1, 2.9, 2.1, 0.35, t, size=12, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.08, 3.25, 2.14, 0.75, d, size=10, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
        if i < 4:
            arrow(s, x+2.31, 3.1, x+2.49, 3.1, color=PRIMARY, w=1.8)
    rect(s, 0.55, 4.5, 12.25, 1.4, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.7, 11.7, 1.1,
       "17회차 뼈대(질문→모델→검산→해석→한계)에 '목표'와 '선택'이 이름으로 들어온 것 — 이 사이클에 본인의 질문을\n"
       "끼우면 그것이 최종 프로젝트입니다. 주제는 도구가 아니라 질문에서 나옵니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "두 종합 예제의 골격 비교로 마무리 정리 — 17(측정형) vs 18(선택형). 프로젝트 안내(47장)로 직결.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "재현 패키지 — 관례 총정리", "다른 사람이 따라 할 수 있게")
    rows = [
        ["구성", "관례", "이 수업의 예"],
        ["실행 명령", "한 줄로 재실행 가능", "python3 run_sample.py (java -cli)"],
        ["모델 기록", "파일 원문 보존", "models/mm11..mm14.mry"],
        ["결과 원본", "stdout·stderr·execution.json", "results/ — 자릿수 손대지 않음"],
        ["기준값 대조", "값·오차·출처 세트", "37장 표 + run_sample CHECKS"],
        ["판정 논리", "코드로 공개", "extra_check — 최소 k 자동"],
        ["보고서", "4–6쪽 (18장 뼈대)", "질문·모델·검산·결과·선택·한계"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[1.7,3.6,6.9], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.6, 12.2, 0.9,
       "“코드·실행 명령·결과·4–6쪽 보고서·10분 발표” — SYLLABUS 모듈 8의 재현 세트에서 오늘 실습이 채운 몫을\n"
       "점검했습니다. 남은 것은 여러분의 질문과 발표입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "관례 6행이 곧 체크리스트 — 과제·프로젝트 제출 전 스스로 체크. '자릿수 손대지 않음'은 1회차부터의 서약.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "확인 문제", "덱 안에 해설이 있습니다")
    qs = [
        ("Q1", "목표가 0.15로 강화되면 최소 k는?",
         "k=3의 0.173442 > 0.15 → 탈락.\nk=4의 0.121847 ≤ 0.15 → k*=4.\n(13장 판정 절차의 반복)"),
        ("Q2", "k=4를 선택하지 않은 이유를\n두 지표로 서술하라.",
         "차단 개선 −0.052는 목표가 요구\n안 함(이미 만족) + 평균 고객\n+0.338명·공간 1석의 확실한 비용(39장)."),
        ("Q3", "λ=1.6/h일 때 k를 10으로 늘리면\n차단확률은 0.20을 깰 수 있는가?",
         "못 깬다 — ρ>1이면 극한이\n(ρ−1)/ρ = 0.375. 용량이 아니라\nμ·λ 축의 재설계가 필요(42장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.55 + (i % 3)*4.15
        rect(s, x, 2.0, 3.9, 3.7, fill=TINT if i % 2 == 0 else GTINT, round_=0.06)
        tx(s, x+0.25, 2.25, 1.0, 0.4, no, size=18, bold=True, color=PRIMARY)
        tx(s, x+0.25, 2.75, 3.4, 1.1, q, size=13.5, bold=True, color=INK, leading=1.3)
        tx(s, x+0.25, 4.0, 3.45, 1.55, "해설 — " + a, size=11.5, color=MUTED, leading=1.35)
    tx(s, 0.55, 6.1, 12.2, 0.6,
       "해설 근거 — Q1은 13장 판정표, Q2는 39장, Q3은 42장. 세 문제 모두 '목표·조건이 움직일 때'입니다.",
       size=12.5, color=MUTED)
    note(s, "Q1에서 '목표가 답을 정한다' 재확인. Q3 k=10: 1.6^10/(Σ) — 극한 논증으로 충분하다는 게 핵심 답.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "과제와 최종 프로젝트", "18회 실습의 다음 단계")
    tasks = [
        ("과제 — 목표 감도", "목표를 0.10·0.15·0.25로 바꿔 최소 k를 각각 판정.",
         "0.10: k=5, 0.15: k=4, 0.25: k=3"),
        ("과제 — 비용 곡선", "차단 감소(고객당 손실 원가 가정)와 대기석 비용을 곱해 k별 총비용 표 작성.",
         "손익분기 k 계산"),
        ("최종 프로젝트", "본인의 설계 질문으로 설계 사이클(44장) 완주 — 코드·실행 명령·결과·4–6쪽 보고서·10분 발표.",
         "SYLLABUS 모듈 8"),
    ]
    for i, (t, d, hint) in enumerate(tasks):
        y = 1.85 + i*1.5
        rect(s, 0.55, y, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, 0.85, y+0.22, i+1, fill=PRIMARY, size=14, d=0.38)
        tx(s, 1.45, y+0.18, 4.0, 0.4, t, size=15, bold=True, color=INK)
        tx(s, 1.45, y+0.62, 8.0, 0.5, d, size=12.5, color=MUTED)
        tx(s, 9.6, y+0.5, 2.95, 0.6, hint, size=11.5, color=AMBER, font=F)
    footer(s, "프로젝트 예상 8–12시간(SYLLABUS) — 주제는 43장 자산 목록에서, 골격은 44장 사이클에서 가져옵니다")
    note(s, "과제 1 정답 검증: 0.10 → k=5(0.0888), 0.15 → k=4(0.1218), 0.25 → k=3(0.1734). 프로젝트 예비 주제 3개를 구두로 던져주면 좋음.")

# ---------- H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "18회차 마무리 — 과정의 한 줄", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "48 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.4, 11.6, 1.3,
       "“π 비율 (1:ρ:…:ρᵏ)이 목표 0.20을 처음 넘는 k=3을 알려 주었다 —\n모델은 숫자를, 선택은 조건을, 보고서는 둘 다 적는다.”",
       size=21, bold=True, color=WHITE, leading=1.35)
    items = [
        ("목표", "차단확률 ≤ 0.20 — 측정 가능한 목표"),
        ("비교", "k=1..4 만원 0.4444 / 0.2623 / 0.1734 / 0.1218"),
        ("선택", "k=3 — 최소 충족, 대가 평균 1.22명"),
        ("검증", "12값 6자리 일치 + 처리율 관계 닫힘"),
        ("조건", "λ=0.8·μ=1에서 유효 — 2배면 재설계"),
    ]
    for i, (t, d) in enumerate(items):
        x = 0.9 + (i % 3)*3.95; y = 3.3 + (i//3)*1.6
        rect(s, x, y, 3.65, 1.3, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.22, y+0.18, 3.2, 0.35, t, size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.22, y+0.56, 3.25, 0.65, d, size=10.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.25)
    note(s, "마지막 한 줄 요약 — '모델은 숫자를, 선택은 조건을' 문장을 18회 과정의 남는 말로.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "18회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "k=3 모델에서 metric 식을 P{#buffer=2}로\n그대로 두면 무엇을 측정하게 되는가?",
         "k=4라면 0.64/3.3616=0.190395로\n'2명 상태' 확률 — 만원(4)이 아니라\nk=2값과 비슷해 위장(24장)."),
        ("Q2", "동일 목표에서 μ를 1→1.2로 올리면\n(ρ'=2/3) k=2의 만원은?",
         "비율 (1 : 2/3 : 4/9), 분모 19/9 = 2.1111\nπ₂ = (4/9)/(19/9) = 4/19 ≈ 0.2105\n— 목표 0.20에 살짝 미달."),
        ("Q3", "재현 패키지 6구성(45장) 중 오늘\n처음 도입된 것은?",
         "'판정 논리의 코드 공개' —\nextra_check가 최소 k를 자동\n검증(30장·36장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.15, q, size=12.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "Q2 풀이 힌트 — ρ'=2/3, 비율 (1 : 2/3 : 4/9), 분모 19/9 = 2.1111, π₂ = (4/9)/(19/9) = 4/19 ≈ 0.2105.",
       size=11.5, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q2 답 4/19=0.210526 — 목표 0.20에 살짝 미달해 k 재판정 필요(μ만으로는 부족). 계산 과정을 함께 공개.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.75, 8.0, 0.35, "과제 · 재현 관례 — 과정을 닫으며", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.75, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.35, 11.4, 0.9,
       "다음 단계는 강의가 아니라 여러분의 질문입니다 — 최종 프로젝트로 이어집니다.",
       size=22, bold=True, color=WHITE, leading=1.3)
    items = [
        ("제출 세트", "모델 파일(.mry) · stdout 원본 · 예측 메모 ·\n4–6쪽 보고서(18장 뼈대)"),
        ("실행 명령", "python3 run_sample.py — 판정(extra_check)까지\n재현되어야 합니다"),
        ("보고서 필수 3택", "질문·목표 / 선택 근거(실행값) / 조건 명시 —\n셋 중 하나라도 빠지면 미완성"),
        ("10분 발표", "결론 문장(15장) 먼저 — 표·그림은 그 뒤에"),
    ]
    for i, (t, d) in enumerate(items):
        x = 0.9 + (i % 2)*5.95; y = 2.6 + (i//2)*1.75
        rect(s, x, y, 5.6, 1.5, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.16, 5.1, 0.35, t, size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.58, 5.15, 0.8, d, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.4, 0.6,
       "18회에 걸친 여정이 묻는 것 — “이제 여러분의 시스템에 무엇을 물을 것인가?”",
       size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    note(s, "마지막 장은 과제·재현 관례로 마무리 — SYLLABUS 모듈 8의 세트(코드·실행 명령·결과·4–6쪽 보고서·10분 발표) 인용.")
