# -*- coding: utf-8 -*-
"""10회차 슬라이드 27–52번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.util import Inches, Pt

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # lecture10 루트
RUN1 = os.path.join(os.path.dirname(RUN), "lecture01")                      # 1회차 결과(재인용)


def _read(model, root=RUN):
    pts = []
    for ln in open(f"{root}/results/{model}_stdout.txt"):
        if ln.startswith("RESULT,"):
            f = ln.strip().split(",")
            pts.append((float(f[2]), float(f[3])))
    return pts

CVI = [(0.0, 0.0), (1.0, 0.094696233), (2.0, 0.179528351), (3.0, 0.255523858),
       (4.0, 0.323603226), (5.0, 0.384591053), (6.0, 0.439226031), (7.0, 0.488169907),
       (8.0, 0.532015507), (9.0, 0.571293893), (10.0, 0.606480812)]


def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "⑥-2 곡선 차트 — 0…60h", "Curve 실행 결과(points_down·curve_down 실측)를 그립니다")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    ser = cd.add_series("P{#Up=1} — 고장 시작")
    for t, v in _read("curve_down"):
        ser.add_data_point(t, v)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.2), Inches(4.7), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2, 0xE8, 0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#Up=1}"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for sr in ch.plots[0].series:
        sr.format.line.color.rgb = ACCENT
        sr.format.line.width = Pt(2.5)
    tx(s, 9.05, 2.15, 3.8, 3.1,
       "읽는 법\n\n"
       "•  t=0 에서 0으로 출발(고장 시작)\n"
       "•  초반 가파르게 — 수리(μ=0.1)가\n"
       "    유일한 탈출구라 기울기 0.1\n"
       "•  60h 에 0.907854 — 아직 정상값\n"
       "    0.909091에는 살짝 못 미침\n\n"
       "0…10h 구간(진한 부분)이 오늘\n적분의 대상입니다(다음 장).",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 9.05, 5.6, 3.8, 1.0,
       "데이터 — results/curve_down_stdout.txt\n0–40h 1h, 이후 2h 간격 51점(실행값).\n차트 패턴은 1회차 곡선 슬라이드와 동일.",
       size=11, color=MUTED, leading=1.3)
    note(s, "계획서 시범 41장. '0..10 구간 적분 면적 강조는 설명 텍스트로' — 차트 안 음영 대신 우측 텍스트로 안내.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "⑦ 사다리꼴 적분 — 도식과 한 구간 계산", "곡선 아래 면적을 밴드로 셈합니다")
    chip(s, 0.55, 1.62, "모식도")
    # 전체 곡선 + 10개 밴드
    x0, y0, w, h = 0.7, 2.3, 5.9, 2.9
    def X(t): return x0 + t / 10 * w
    def Y(v): return y0 + h - v / 0.7 * h
    for i in range(10):
        t1, v1 = CVI[i]; t2, v2 = CVI[i + 1]
        line(s, X(t1), y0 + h, X(t1), Y(v1), color=RGBColor(0xB9,0xCD,0xD6), w=1.2)
        line(s, X(t1), Y(v1), X(t2), Y(v2), color=RGBColor(0xB9,0xCD,0xD6), w=2.2)
        line(s, X(t2), Y(v2), X(t2), y0 + h, color=RGBColor(0xB9,0xCD,0xD6), w=1.2)
    line(s, x0, y0 + h, x0 + w + 0.1, y0 + h, color=INK, w=1.8)
    line(s, x0, y0 + h, x0, y0 - 0.1, color=INK, w=1.8)
    for i in range(len(CVI) - 1):
        t1, v1 = CVI[i]; t2, v2 = CVI[i + 1]
        line(s, X(t1), Y(v1), X(t2), Y(v2), color=PRIMARY, w=2.6)
    for t in (0, 5, 10):
        tx(s, X(t) - 0.3, y0 + h + 0.08, 0.6, 0.25, f"{t}", size=10.5, color=MUTED,
           align=PP_ALIGN.CENTER, font=F)
    tx(s, x0 - 0.28, Y(0.5), 1.2, 0.25, "0.5", size=10.5, color=MUTED, font=F)
    tx(s, 0.7, 5.45, 5.9, 0.3, "1h 간격 사다리꼴 10개 — 파랑=실측 곡선, 회색=근사 밴드",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
    steps_calc(s, 7.0, 2.15, 5.8, [
        ("한 구간 확대: [9, 10]", "면적 = (P(9)+P(10))/2 × Δt\n= (0.571294+0.606481)/2 × 1 = 0.588887"),
        ("전체 합산", "10개 구간의 합 = 3.571888\n(1h 사다리꼴 결과)"),
        ("참값과 비교", "기준 3.577447 대비 −0.005559\n오목한 곡선 → 사다리꼴은 과소"),
        ("처방", "간격을 줄이거나(0.1h)\n곡선 근사를 쓴다(Simpson) — 29장"),
    ], gap=1.05)
    footer(s, "계획서 시범 구성 — “한 구간을 확대해 계산하고 전체 구간에 합산. 시간 간격을 줄여 수렴을 확인한다”")
    note(s, "P(9)=0.571293893, P(10)=0.606480812 — 실측값. 합 3.571888은 실측 데이터의 파생 계산값임을 표에 명시.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "⑦-2 Simpson과 수렴", "간격을 줄이면 값이 모입니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["방법 · 격자", "점 수", "적분값", "기준 3.577447과의 차"],
        ["사다리꼴 · 1h", "11", "3.571888", "−0.005559  (과소)"],
        ["Simpson · 1h", "11", "3.577442", "−0.000005"],
        ["Simpson · 0.1h", "101", "3.577447", "≈ 0  (일치)"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[2.2,0.9,1.6,2.9], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.5, 7.5, 1.5,
       "읽는 법 — 같은 11점으로도 Simpson(포물선)이 훨씬 가깝고, 격자를 10배 촘촘히 하면\n"
       "소수 여섯째 자리에서 기준값과 일치합니다. 방법(직선/포물선)과 간격(1h/0.1h) 중\n"
       "어느 것을 바꿔도 참값에 수렴 — 17장 예측의 답입니다.",
       size=13, color=TEXT, leading=1.4)
    rect(s, 8.45, 2.0, 4.35, 2.8, fill=GTINT, round_=0.05)
    tx(s, 8.7, 2.22, 3.85, 0.4, "Simpson 한눈에", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.7, 2.68, 3.9, 1.95,
       "홀수 개(2n+1개) 격자점을\n포물선 조각 n개로 잇습니다.\n\n계수가 1, 4, 2, 4, … , 4, 1 —\n가운데를 번갈아 4와 2로 곱해\nΔt/3을 곱합니다.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 8.45, 5.0, 4.35, 1.3,
       "오차의 정체 — 사다리꼴의 −0.005559는\n곡선의 휨(곡률)에서 온 것. 간격 Δt를\n절반으로 줄이면 이 오차는 대략 1/4로\n줄어듭니다(2차 수렴).",
       size=12, color=MUTED, leading=1.35)
    footer(s, "표의 값은 실측 곡선 데이터(curve_down·grid_fine)로 계산한 파생값 — stdout에는 점 값만 기록됩니다")
    note(s, "'같은 점 수로 방법만 바꿔도 오차 1000분의 1'이 Simpson 소개의 한 줄 요약. 38장에서 실행기 검증 인용.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "⑧ 지표 비교표 — 확률 vs 시간", "같은 곡선의 두 답, 단위로 구분합니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "시점 확률", "기대 가동시간"],
        ["질문", "“10시간 뒤에 작동 중인가?”", "“10시간 동안 얼마나 작동했나?”"],
        ["식", "P{#Up=1}(t=10)", "∫₀¹⁰ P{#Up=1}(t) dt"],
        ["값 (기준)", "0.606481", "3.577447 h"],
        ["값 (실측)", "0.606480812 (실행)", "3.577447 (0.1h Simpson)"],
        ["단위", "없음 — 확률(0…1)", "h — 시간"],
        ["Mercury", "Transient Point 출력", "곡선 적분으로 계산"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.6,4.6,4.8], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.95, 12.2, 0.85,
       "계획서 시범 구성의 마지막 단계 — “시점 확률 0.606481과 첫 10시간의 기대 가동시간 3.577447시간을 단위와 함께 비교”합니다.\n"
       "보고서에 두 숫자를 나란히 쓸 때 이 표의 구분(질문·식·단위)을 그대로 가져가세요.",
       size=13, color=TEXT, leading=1.35)
    note(s, "'확률은 시점, 시간은 구간' — 10장 개념의 정착 장. 실측 열 출처: 24장(실행)·29장(Simpson).")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", ".mry 세 벌 — 관찰 계획의 CLI 버전", "같은 모델, 시점 목록만 다릅니다")
    chip(s, 0.55, 1.62, "모식도")
    code_block(s, 0.55, 1.95, 7.6, 3.15, [
        [("SPN PtD {", "E8EDF2")],
        [(" place Up(tokens=0);", "7FD1A8")],
        [(" place Down(tokens=1);", "7FD1A8")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);", "E8EDF2")],
        [(" timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);", "E8EDF2")],
        [(" metric p = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Up=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("for evalTime in [1.0,2.0,...,10.0,15.0,20.0] {", "8FA8BC")],
        [(" p = solve(PtD,p);  println(\"RESULT,ptd,\"..evalTime..\",\"..p);", "E8EDF2")],
        [("}", "8FA8BC")],
    ], size=10.5, title="models/points_down.mry (실제 파일 — 초록 = 고장 시작 marking)")
    rows = [
        ["파일", "for 루프의 시점 목록", "역할"],
        ["points_down.mry", "1,2,…,10,15,20 (12점)", "시점 표 (33장)"],
        ["curve_down.mry", "0,1,…,40,42,…,60 (51점)", "곡선 (27장)"],
        ["grid_fine.mry", "0,0.1,…,10 (101점)", "적분 수렴 (38장)"],
    ]
    tbl(s, 8.45, 1.95, 4.35, rows, col_w=[1.5,1.9,1.6], size=10.5, row_h=0.62, bold_col0=True)
    tx(s, 8.45, 4.6, 4.35, 1.9,
       "세 파일의 SPN 블록은\n완전히 같습니다.\n\n다른 것은 evalTime\n목록 한 줄 — 관찰 계획\n(19장)이 곧 파일 차이.\n\n9회차 diff(한 줄)와\n같은 구조입니다.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.3, 7.6, 1.0,
       "evalTime 변수가 metric의 time= 에 들어가 for 루프로 돌립니다(1회차 49장 패턴).\n"
       "초록 두 줄 (0,1)이 21장의 Place Properties 입력과 정확히 대응합니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "SPN 블록이 1회차와 사실상 동일(tokens만 반대)임을 짚어 주면 부담 해제. cvd/grf 태그만 다름.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 방법", "세 모델을 같은 명령으로 — run_sample.py가 검증까지")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.0, 7.3, 2.5, [
        [("$ java -jar Mercury6.2.jar -cli points_down.mry", "8FA8BC")],
        [("$ java -jar Mercury6.2.jar -cli curve_down.mry", "8FA8BC")],
        [("$ java -jar Mercury6.2.jar -cli grid_fine.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,ptd,10,0.606480812", "E8EDF2")],
        [("RESULT,cvd,10,0.606480812   ← 같은 값", "E8EDF2")],
        [("RESULT,grf,10,0.606480812   ← 같은 값", "E8EDF2")],
    ], size=10.5, title="실행 명령과 출력 (stdout 원본)")
    tx(s, 8.15, 2.15, 4.7, 2.4,
       "패키지 실행기 —\n\n"
       "  python3 run_sample.py\n\n"
       "세 모델 실행 + 기준값 자동 대조\n(t=5·10·20, 곡선 t=10 일치)\n+ Simpson 적분 두 종 검증.\n원본 stdout은 results/에 보존.",
       size=13, color=TEXT, leading=1.45)
    rect(s, 0.55, 4.8, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.0, 11.7, 1.15,
       "세 실행이 t=10에서 같은 값을 내는 것도 검증입니다 — 시점(Point) 실행과 곡선(Curve) 실행이\n"
       "같은 해석이라는 증거이고, GUI의 창 결과·파일 출력이 CLI의 RESULT 줄과 일치함을 24·26장에서 봤습니다.\n"
       "이어서 실측 표 전체를 읽습니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "run_sample.py의 CHECKS: ptd 5/10/20 + cvd t=10 일치 + extra(적분 2종). 출력 인용은 38장.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "실행 결과 ① — 시점 표 전체", "points_down 실측 12점 (stdout 원본값)")
    chip(s, 0.55, 1.62, "실행값")
    ptd = _read("points_down")
    rows = [["시점 t (h)", "P{#Up=1} 실측", "시점 t (h)", "P{#Up=1} 실측"]]
    half = 6
    for i in range(half):
        t1, v1 = ptd[i]; t2, v2 = ptd[i + half]
        rows.append([f"{t1:g}", f"{v1!r}", f"{t2:g}", f"{v2!r}"])
    tbl(s, 0.55, 1.95, 7.7, rows, col_w=[1.3,2.5,1.3,2.5], size=11.5, row_h=0.42, bold_col0=True)
    code_block(s, 8.5, 1.95, 4.3, 2.7, [
        "EIC",
        "RESULT,ptd,1,0.094696233",
        "RESULT,ptd,5,0.384591053",
        "RESULT,ptd,10,0.606480812",
        "RESULT,ptd,15,0.7345000890000001",
        "RESULT,ptd,20,0.808360788",
    ], size=10.5, title="stdout 원본 발췌 (실제 출력)")
    tx(s, 8.5, 4.85, 4.3, 1.6,
       "읽는 법 — 값이 계속 오르지만\n오름폭은 줄어듭니다(0→0.095,\n…, 15→20 사이 +0.074).\n수렴 목표는 0.909091(7회차).",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.1, 7.7, 1.2,
       "t=10의 0.606480812는 24장 GUI 시점 결과와 같은 값 — 두 경로가 하나의 숫자로 만납니다.\n"
       "표의 값은 Mercury 출력 자릿수를 그대로 옮겼습니다(15h의 긴 소수도 원본 그대로).",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "12행 전체 실측 표. 16장 종이 연습(t=5·20)의 답이 이 표에서 확정.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "기준값 대조 — 시점 확률", "손계산 vs 실행, 세 시점")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["시점", "해석 기준값 (13장 식)", "실제 실행값 (Mercury)", "절대 오차"],
        ["t = 5 h", "0.909091·(1−0.576950) = 0.384591", "0.384591053", "< 1×10⁻⁷"],
        ["t = 10 h", "0.909091·(1−0.332871) = 0.606481", "0.606480812", "≈ 1.9×10⁻⁷"],
        ["t = 20 h", "0.909091·(1−0.110803) = 0.808361", "0.808360788", "< 1×10⁻⁷"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.2,4.6,3.0,1.6], size=12.5, row_h=0.62, bold_col0=True)
    tx(s, 0.55, 4.6, 12.2, 0.5,
       "확인 — 세 시점 모두 소수 6자리 일치. 오차는 Precision 10⁻⁷과 같은 자릿수(수치 정밀도가 출처).",
       size=14, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 0.55, 5.15, 12.2, 1.2,
       "16장 종이 연습 회수 — t=5: 0.384591(□), t=20: 0.808361(e^(−2.2)=0.110803 사용) 모두 실측과 일치.\n"
       "과도해석의 검산 구조는 정상상태(9회차 33장)와 같습니다 — 기준값, 실측값, 절대 오차, 오차 출처 네 가지를\n"
       "항상 함께 기록합니다(계획서 검산 관례).",
       size=13, color=MUTED, leading=1.4)
    note(s, "'오차 출처 = 해석 정밀도'임을 말로 붙이는 것이 관례 완성. 다음 장은 곡선 전체를 읽는 눈.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "실행 결과 ② — 곡선 읽기", "curve_down 실측, 키 시점 표와 세 가지 해석")
    chip(s, 0.55, 1.62, "실행값")
    cvd = dict(_read("curve_down"))
    keys = [0, 5, 10, 20, 30, 40, 60]
    rows = [["시점 t (h)"] + [f"{k}" for k in keys],
            ["P{#Up=1} 실측"] + [f"{cvd[float(k)]:.6f}" for k in keys]]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.5] + [0.87]*7, size=11.5, row_h=0.46, bold_col0=True)
    bullets(s, 0.62, 3.35, 7.5, 3.0, [
        ("초반 기울기 0.1", "t=0 근처 증가율이 μ=0.1/h — Down을 벗어나는 유일한 사건이 수리\n(16장 질문 1의 답)"),
        ("완만해지는 오름", "0.606481(10h) → 0.808361(20h) → 0.907854(60h) — 정상값 0.909091에 접근"),
        ("60h에도 미달", "차이 0.909091−0.907854 = 0.001237 = 0.909091·e^(−0.11·60)\n(0.909091×0.001360 — 7장 차이식의 잔여)"),
    ], size=13, gap=11)
    rect(s, 8.45, 2.0, 4.35, 4.6, fill=GTINT, round_=0.05)
    tx(s, 8.7, 2.25, 3.85, 0.4, "P(t)=0.5 지점 (16장 질문 2)", size=13, bold=True,
       color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.7, 2.72, 3.9, 3.6,
       "0.909091·(1−e^(−0.11t)) = 0.5\n→ 1−e^(−0.11t) = 0.55\n→ t = ln(1/0.45)/0.11\n   = 0.7985/0.11 ≈ 7.26h\n\n실측에서도 t=7에서 0.488170,\nt=8에서 0.532016 — 사이에서\n0.5를 지나갑니다(약 7.3h).\n\n'언제쯤 절반쯤 회복되나'에도\n같은 곡선이 답합니다.",
       size=12, color=TEXT, leading=1.4)
    note(s, "t=7.26h의 유도는 선택 심화 — 곡선이 '질문 기계'임을 보여주는 예로 충분.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "곡선 확대 — 적분 구간 0…10h", "grid_fine 실측 101점과 기준선")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    ser = cd.add_series("P{#Up=1} — 0.1h 격자 실측")
    for t, v in _read("grid_fine"):
        ser.add_data_point(t, v)
    ref = cd.add_series("t=10 기준선 0.606481")
    ref.add_data_point(0, 0.606480812); ref.add_data_point(10, 0.606480812)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.2), Inches(4.7), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 0.7
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2, 0xE8, 0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#Up=1}"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    cols = [ACCENT, AMBER]
    for sr, c in zip(ch.plots[0].series, cols):
        sr.format.line.color.rgb = c
        sr.format.line.width = Pt(2.5)
    ch.plots[0].series[1].format.line.width = Pt(1.3)
    tx(s, 9.05, 2.15, 3.8, 3.2,
       "적분 구간 — 이 곡선과\nt축 사이의 면적(0…10h)이\n기대 가동시간입니다.\n\n"
       "•  밑변 10h, 높이는 0에서\n"
       "    0.606481까지 상승\n"
       "•  면적 3.577447h = 평균\n"
       "    높이 0.357745\n"
       "•  그래서 “10h 중 35.8%\n"
       "    작동”이 곧 적분값",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 9.05, 5.65, 3.8, 0.9,
       "데이터 — results/grid_fine_stdout.txt\n(0–10h, 0.1h 간격 101점 실측).\n38장에서 이 데이터로 수렴을 봅니다.",
       size=11, color=MUTED, leading=1.3)
    note(s, "면적 음영은 차트로 그리지 않고 텍스트로 안내(지시). '평균 높이 = 면적/밑변' 직관이 45장 예측의 도구.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "격자 교차 검증 — 두 실행이 같은 곡선 위에", "grid_fine ⊃ curve_down 정수 시점")
    chip(s, 0.55, 1.62, "실행값")
    cvd = dict(_read("curve_down"))
    grf = dict(_read("grid_fine"))
    rows = [["시점 t (h)", "1h 격자 실측 (cvd)", "0.1h 격자 실측 (grf)", "일치"]]
    for t in (0, 1, 5, 9, 10):
        a, b = cvd[float(t)], grf[float(t)]
        rows.append([f"{t}", f"{a!r}", f"{b!r}", "o" if a == b else "불일치"])
    tbl(s, 0.55, 2.0, 7.8, rows, col_w=[1.1,2.6,2.6,0.8], size=11, row_h=0.46, bold_col0=True)
    rect(s, 8.55, 2.0, 4.25, 2.7, fill=GTINT, round_=0.05)
    tx(s, 8.8, 2.22, 3.75, 0.4, "검증 내용", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.8, 2.68, 3.8, 1.9,
       "교집합 11개 시점(0…10h 정수)\n전부에서 두 실행값이\n비트 단위로 일치합니다.\n\n관찰 간격만 다른 실행은\n같은 해석을 재생산합니다.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.95, 7.8, 1.8,
       "왜 하는가 — 적분값의 재료가 두 벌(1h용 curve_down, 0.1h용 grid_fine)이므로, 두 데이터가\n"
       "같은 곡선 위에 있다는 것을 먼저 확인해야 수렴 비교(38장)가 의미를 갖습니다.\n"
       "32장의 t=10 세 값 일치(ptd·cvd·grf)도 같은 검증의 한 조각입니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "실측 대 실측의 교차 검증 — 기준값 없이 모델·실행의 일관성을 확인하는 관례(재현성).")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "적분 수렴 표와 실행기 검증", "17장 예측의 답 — 실측 데이터로")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["방법 · 격자", "점 수", "적분값 (실측 데이터 계산)", "기준 3.577447과의 차"],
        ["사다리꼴 · 1h", "11", "3.571888", "−0.005559"],
        ["사다리꼴 · 0.1h", "101", "3.577391", "−0.000056"],
        ["Simpson · 1h", "11", "3.577442", "−0.000005"],
        ["Simpson · 0.1h", "101", "3.577447", "≈ 0 (일치)"],
    ]
    tbl(s, 0.55, 2.0, 7.8, rows, col_w=[2.0,0.8,3.0,2.0], size=12, row_h=0.52, bold_col0=True)
    code_block(s, 8.55, 2.0, 4.25, 2.55, [
        "# run_sample.py 자동 대조 출력",
        "첫 10h 기대 가동시간",
        "  적분(1h 격자, 11점):",
        "    3.577442h / 기준 3.577447h",
        "  적분(0.1h 격자, 101점):",
        "    3.577447h / 기준 3.577447h",
        "  -> OK (허용오차 내)",
    ], size=10, title="실행기 검증 인용")
    tx(s, 8.55, 4.75, 4.25, 1.7,
       "실행기(run_sample.py)가 같은\n계산을 자동 대조합니다 —\nSimpson 결과와 기준값이\n소수 6자리 일치하면 OK.",
       size=12, color=MUTED, leading=1.35)
    tx(s, 0.55, 4.9, 7.8, 1.6,
       "읽는 법 — 방법을 바꾸거나(사다리꼴→Simpson) 간격을 줄이거나(1h→0.1h) 하면 값이 한 방향(참값)으로\n"
       "몰립니다. 17장 예측 ③의 확인입니다. 사다리꼴의 오차는 간격을 10분의 1로 줄이면 약 100분의 1로\n"
       "줄어드는데(−0.005559 → −0.000056), 이 비율이 '2차 수렴'의 실측 증거입니다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "파생 계산 명시 — 적분값은 stdout의 점 값들로 계산한 것(Mercury가 직접 주는 값 아님). 실행기가 같은 계산을 자동 검증")
    note(s, "run_sample 인용 문구는 실제 extra_check 출력 형식과 동일하게. 사다리꼴 0.1h 값 3.577391도 실측 파생.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "점과 면적 — 두 지표의 관계", "같은 곡선, 두 가지 읽기")
    chip(s, 0.55, 1.62, "모식도")
    # 도식: 곡선 + 한 점 강조 + 면적 표시
    x0, y0, w, h = 0.7, 2.25, 5.9, 2.9
    def X(t): return x0 + t / 10 * w
    def Y(v): return y0 + h - v / 0.7 * h
    line(s, x0, y0 + h, x0 + w + 0.1, y0 + h, color=INK, w=1.8)
    line(s, x0, y0 + h, x0, y0 - 0.1, color=INK, w=1.8)
    for i in range(len(CVI) - 1):
        t1, v1 = CVI[i]; t2, v2 = CVI[i + 1]
        line(s, X(t1), Y(v1), X(t2), Y(v2), color=PRIMARY, w=2.6)
    line(s, X(10), y0 + h, X(10), Y(0.606481), color=AMBER, w=2.0)
    circle(s, X(10), Y(0.606481), 0.14, fill=AMBER, line=None)
    tx(s, X(10) - 1.5, Y(0.606481) - 0.36, 1.9, 0.3, "0.606481 (t=10)", size=11, bold=True,
       color=AMBER, align=PP_ALIGN.RIGHT)
    tx(s, x0 + 1.15, y0 + h - 0.55, 2.6, 0.35, "면적 = 3.577447h", size=12.5, bold=True,
       color=PRIMARY, align=PP_ALIGN.CENTER)
    tx(s, 0.7, 5.4, 5.9, 0.3, "점(주황) = 시점 확률 · 곡선 아래(파랑) = 기대 가동시간",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
    cards = [
        ("시점 확률", "0.606481", "곡선의 '높이' 한 점 — t가 움직이면 값이 움직입니다(미분의 세계)", AMBER),
        ("기대 가동시간", "3.577447 h", "곡선의 '면적' — 구간이 늘면 값이 쌓입니다(적분의 세계)", PRIMARY),
    ]
    for i, (t, v, d, c) in enumerate(cards):
        y = 2.1 + i * 1.5
        rect(s, 7.05, y, 5.75, 1.3, fill=WHITE, line=c, lw=1.5, round_=0.06)
        tx(s, 7.3, y + 0.13, 2.1, 0.35, t, size=13.5, bold=True, color=c)
        tx(s, 7.3, y + 0.5, 2.6, 0.5, v, size=18, bold=True, color=c, font=F)
        tx(s, 9.95, y + 0.18, 2.75, 1.0, d, size=11, color=MUTED, leading=1.25)
    rect(s, 7.05, 5.2, 5.75, 1.15, fill=GTINT, round_=0.05)
    tx(s, 7.3, 5.4, 5.25, 0.8,
       "한 줄 요약 — “높이를 물으면 확률, 면적을 물으면 시간.”\n어느 쪽 질문인지 먼저 정하는 것이 오늘의 첫 단계였습니다(6장).",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "미분/적분 언어는 은유로만 — '높이/면적' 그림이 오늘의 요약 그림. 50장 한 줄과 연결.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "검산 종합 — 오늘의 대조표", "기준값 · 실측값 · 오차 · 출처를 한 표에")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값", "실측/계산값", "절대 오차", "오차 출처"],
        ["P(5h)", "0.384591", "0.384591053", "< 1×10⁻⁷", "수치 정밀도"],
        ["P(10h)", "0.606481", "0.606480812", "≈ 1.9×10⁻⁷", "수치 정밀도"],
        ["P(20h)", "0.808361", "0.808360788", "< 1×10⁻⁷", "수치 정밀도"],
        ["∫₀¹⁰ P dt", "3.577447", "3.577447 (Simpson 0.1h)", "≈ 0", "격자 간격(수렴 확인)"],
        ["교차 검증", "— (실측 대 실측)", "cvd·grf 11개 시점 일치", "0", "재현성 확인"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.7,2.2,3.7,1.7,2.4], size=12, row_h=0.54, bold_col0=True)
    tx(s, 0.55, 5.3, 12.2, 0.5,
       "다섯 줄 전부 '네 가지(기준·실측·오차·출처)'를 갖췄습니다 — 이것이 계획서의 검산 관례입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.85, 12.2, 0.9,
       "적분 행의 오차 출처는 정밀도가 아니라 격자 간격 — 간격을 줄인 변화(38장)로 수렴을 보여\n"
       "허용오차를 정당화합니다. 수치 적분 기록의 양식(격자·방법·값·오차)이 그대로 과제 양식입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "9회차 대조표 형식의 과도·적분 버전. '오차 출처' 열이 검산표의 영혼 — 학생 표에서 가장 먼저 볼 곳.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "실행 기록 정리", "오늘 남긴 파일과 각자의 역할")
    rows = [
        ["기록", "파일", "역할"],
        ["시점 표", "results/points_down_stdout.txt", "기준값 대조(33–34장)의 근거"],
        ["곡선", "results/curve_down_stdout.txt", "차트(27장)·적분 재료"],
        ["세밀 격자", "results/grid_fine_stdout.txt", "수렴 실험(37–38장)"],
        ["GUI 곡선 파일", "results/T-TransientAnalysis.txt", "Transient Curve의 파일 출력(26장)"],
        ["모델", "points_down · curve_down · grid_fine", "models/ 의 .mry 3종(31장)"],
        ["검증", "run_sample.py", "기준값·적분 자동 대조(32·38장)"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[1.6,5.2,3.6], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.75, 12.2, 0.85,
       "재현성 — 이 파일들만 있으면 누구나 같은 표·차트·적분값을 다시 만들 수 있습니다.\n"
       "과제 제출은 “예측 메모 + stdout 원본 + 계산 과정(격자·방법)” 세 가지를 묶는 것이 원칙입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "기록 정리 장은 과제 안내(49장)의 직전 다리. 파일명을 그대로 언급해 탐색 부담을 줄인다.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "예측 — 작동 시작이면?", "초기 marking 하나를 되돌리는 실험")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 1.0,
       "Q. 같은 모델을 작동 시작 M0=(1,0)으로 돌리면 —\nP(10h)은? 그리고 ∫₀¹⁰ P dt는 얼마일까요?",
       size=20, bold=True, color=INK, leading=1.3)
    rows = [
        ["항목", "고장 시작 (오늘)", "작동 시작 (예측)"],
        ["P(0)", "0", "1"],
        ["P(10h)", "0.606481", "0.939352 (1회차 실측 재인용)"],
        ["∫₀¹⁰ P dt", "3.577447 h", "□ — 훨씬 클 텐데 얼마?"],
    ]
    tbl(s, 0.55, 3.6, 7.4, rows, col_w=[1.5,2.6,3.1], size=13, row_h=0.56, bold_col0=True)
    rect(s, 8.25, 3.6, 4.55, 2.0, fill=ATINT, round_=0.05)
    tx(s, 8.5, 3.82, 4.05, 0.4, "예측 힌트", size=13.5, bold=True, color=AMBER)
    tx(s, 8.5, 4.28, 4.1, 1.2,
       "정상값은 같은 0.909091.\n고장 시작 곡선의 '위쪽 거울'로\n생각해 보세요 — 대략의 면적을\n먼저 감으로 적어 둡니다.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.85, 12.2, 0.8,
       "곡선 비교는 다음 장(43장), 적분값의 답은 44장에서 계산해 확인합니다.",
       size=13.5, color=MUTED)
    note(s, "학생 예상(9h 안팎)을 받아 두기 — 실제 9.642h. '거울' 직관으로 10−3.577=6.42를 떠올리면 반은 맞음(44장).")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "두 곡선 — 같은 시간 축에", "1회차 curve_up 실측 재인용 + 오늘 curve_down")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("작동 시작 (1회차 실측)")
    for t, v in _read("curve_up", root=RUN1):
        s1.add_data_point(t, v)
    s2 = cd.add_series("고장 시작 (오늘 실측)")
    for t, v in _read("curve_down"):
        s2.add_data_point(t, v)
    s3 = cd.add_series("기준선 10/11 = 0.909091")
    s3.add_data_point(0, 10/11); s3.add_data_point(60, 10/11)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.2), Inches(4.7), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2, 0xE8, 0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#Up=1}"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c in zip(ch.plots[0].series, [PRIMARY, ACCENT, AMBER]):
        ser.format.line.color.rgb = c
        ser.format.line.width = Pt(2.5)
    ch.plots[0].series[2].format.line.width = Pt(1.3)
    tx(s, 9.05, 2.15, 3.8, 3.3,
       "읽는 법\n\n"
       "•  파랑(작동 시작): 1에서\n"
       "    내려와 도착\n"
       "•  초록(고장 시작): 0에서\n"
       "    올라가 도착\n"
       "•  두 곡선의 차이는 정확히\n"
       "    e^(−0.11t) (7장)\n"
       "    t=10: 0.939352−0.606481\n"
       "    = 0.332871 = e^(−1.1)  o",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 9.05, 5.75, 3.8, 0.9,
       "정상상태(7–9회차)가 보던 세계는\n'도착점'. 과도(오늘)는 '경로'를 봅니다.",
       size=12, color=MUTED, leading=1.3)
    footer(s, "데이터 — 1회차 curve_up_stdout.txt + 10회차 curve_down_stdout.txt (모두 실제 실행값)")
    note(s, "1회차 52장의 재방문. 이번엔 '왜 같아지는가(0.11)'까지 말할 수 있음 — 7장 차이식이 곧 답.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "비교 해석 — 적분도 다릅니다", "42장 예측 회수: ∫₀¹⁰ 작동 시작")
    chip(s, 0.55, 1.62, "실행값")
    stats = [
        ("고장 시작 ∫₀¹⁰", "3.577447 h", "오늘 실측 곡선의 Simpson(0.1h급 정밀도)", ACCENT),
        ("작동 시작 ∫₀¹⁰", "9.642256 h", "1회차 실측 곡선 11점 Simpson — 파생 계산", PRIMARY),
        ("차이", "6.064809 h", "= (1−e^(−1.1))/0.11 — 두 곡선 차 e^(−0.11t)의 적분", AMBER),
    ]
    for i, (t, v, d, c) in enumerate(stats):
        y = 1.9 + i * 1.28
        rect(s, 0.55, y, 7.9, 1.12, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        tx(s, 0.85, y+0.13, 2.9, 0.35, t, size=13.5, bold=True, color=MUTED)
        tx(s, 0.85, y+0.5, 2.9, 0.5, v, size=18, bold=True, color=c, font=F)
        tx(s, 3.95, y+0.28, 4.35, 0.7, d, size=11.5, color=MUTED, leading=1.25)
    rect(s, 8.75, 1.9, 4.05, 3.6, fill=GTINT, round_=0.06)
    tx(s, 9.0, 2.12, 3.55, 0.4, "정리", size=14, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.0, 2.6, 3.6, 2.7,
       "정상상태는 두 시작이\n같은 값(0.909091)을 공유하지만\n\n과도·누적은 다릅니다 —\n첫 10h의 가동시간이\n3.58h vs 9.64h로 세 배 차이.\n\n“처음이 중요한 질문”에는\n과도해석이 필요합니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.85, 12.2, 0.8,
       "검산 — 차이 9.642256 − 3.577447 = 6.064809. 두 곡선의 차 e^(−0.11t)를 0…10h에서 적분하면\n(1−e^(−1.1))/0.11 = 0.667129/0.11 = 6.064809 — 세 경로(실측·실측·유도)가 일치합니다.",
       size=13, color=MUTED, leading=1.35)
    footer(s, "작동 시작 적분은 1회차 실측 데이터의 파생 계산값 — 오늘 실행으로 새로 만든 것은 아님을 기록에 명시")
    note(s, "'42장 예측 회수' 장. 10−3.577=6.42 예상은 근접했지만 정확히는 6.065 차이 — 이유: 작동 시작 곡선도 1보다 아래에서 시작해 내려옴.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "예측 — 구간을 0…20h로 늘리면?", "적분값의 성장을 예측합니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 1.0,
       "Q. 같은 고장 시작 곡선에서 적분 구간을 [0,10]에서 [0,20]으로 두 배로 늘리면\n기대 가동시간은 얼마가 될까요? (3.577447의 두 배일까요?)",
       size=19, bold=True, color=INK, leading=1.3)
    opts = [
        ("① ≈ 7.15h", "정확히 두 배 — 곡선 모양과 무관"),
        ("② ≈ 10.8h", "두 배 이상 — 뒤쪽 10h는 곡선이 높아 더 많이 쌓임"),
        ("③ ≈ 18.2h", "거의 20h에 가깝게 — 20h쯤엔 늘 작동"),
    ]
    for i, (t, d) in enumerate(opts):
        x = 0.55 + i*4.15
        rect(s, x, 3.9, 3.9, 1.25, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        tx(s, x+0.22, 4.08, 3.5, 0.4, t, size=14.5, bold=True, color=PRIMARY)
        tx(s, x+0.22, 4.47, 3.55, 0.6, d, size=11.5, color=MUTED, leading=1.2)
    tx(s, 0.55, 5.5, 12.2, 0.9,
       "힌트 — 10h의 값이 0.606481, 20h의 값이 0.808361(33장 표). 뒤쪽 구간의 평균 높이가 더 높습니다.\n"
       "유도와 실측 대조는 다음 장(46장)에서 — 공식 한 줄로 답합니다.",
       size=13.5, color=TEXT, leading=1.35)
    note(s, "정답 ② 10.833h. '평균 높이×밑변' 감각(36장)이면 충분히 맞힐 수 있는 문제.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "F", "예측 회수 — ∫₀²⁰ = 10.833h", "공식 유도와 실측 곡선(Simpson) 대조")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 6.3, [
        ("공식 대입", "0.909091·[20 + (e^(−2.2)−1)/0.11]\n= 0.909091·[20 − 8.083608]"),
        ("계산", "= 0.909091 × 11.916392\n= 10.833084"),
        ("실측 대조", "curve_down 0…20h Simpson\n= 10.833078 — 소수 4자리 일치"),
        ("구간 분해", "앞 10h 3.577447 + 뒤 10h 7.255631\n뒤쪽이 두 배 이상 쌓임"),
    ], gap=1.05)
    rect(s, 7.15, 2.15, 5.65, 2.0, fill=GTINT, round_=0.06)
    tx(s, 7.4, 2.38, 5.15, 0.4, "45장 예측 회수", size=14, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.4, 2.85, 5.2, 1.15,
       "정답 ② — 10.833h로 두 배(7.15h)를 크게 넘습니다.\n"
       "구간을 늘릴수록 곡선이 0.909091에 가까워져\n쌓이는 속도도 그 값에 접근합니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 7.15, 4.35, 5.65, 1.6, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.4, 4.55, 5.2, 1.25,
       "큰 s 에 대한 감각 — ∫₀ˢ P dt ≈ 0.909091·s (15장).\n"
       "s=20 예측: 18.18보다 10.83이 작은 이유는 초반\n기울기(아직 회복 전). s가 크면 비중이 사라집니다.",
       size=12, color=TEXT, leading=1.3)
    footer(s, "실측 대조값 10.833078은 curve_down 실측 데이터(21점)의 Simpson 계산 — 파생값 기록 관례")
    note(s, "'초반 손실 = 0.909091·20 − 10.833 = 7.35h' 관점도 좋음 — 회복 전 구간의 기회비용.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "F", "정리 — 과도·누적의 계산 골격", "환산 → 식 → 적분 → 수치 검증")
    steps = [("환산", "λ+μ = 0.11 /h\n시정수 ≈ 9.09h"),
             ("시점 식", "P(t)=0.909091(1−e^(−0.11t))\n경계 검산 4종 통과"),
             ("적분", "∫₀ˢ P dt\n= 0.909091[s+(e^(−0.11s)−1)/0.11]"),
             ("수치 검증", "Simpson 1h→0.1h\n3.577442 → 3.577447"),
             ("대조", "실측 12점·곡선 51점·\n교차 검증까지 일치")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*2.55
        rect(s, x, 2.2, 2.3, 2.5, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+0.92, 2.42, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.1, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.06, 1.2, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.3)
        if i < 4:
            arrow(s, x+2.32, 3.4, x+2.54, 3.4, color=PRIMARY, w=2.0)
    tx(s, 0.55, 5.15, 12.2, 0.5,
       "이 골격은 장비 수·인력 수가 늘어나도 그대로입니다 — 다만 3상태 이상은 식이 아닌 해석기에 맡깁니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.7, 12.2, 0.9,
       "식을 못 구하는 모델(9회차의 M/M/r//N 같은)에도 ③은 유효합니다 — 곡선만 있으면 적분은 우리 손으로\n"
       "됩니다. 오늘 배운 '곡선 → 면적'이 확장 가능한 이유입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "골격 5단계 카드. 3상태 과도해석은 식 대신 Mercury 실행으로 — 12회차 시뮬레이션과 연결되는 길.")

# ---------- G. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "G", "완성 모델·입력값 요약", "다음 회차에 이 파일들로 이어갑니다")
    rows = [
        ["구성", "설정", "비고"],
        ["모델", "Up(0), Down(1), Fail 100h, Repair 10h", "1회차 모델 — marking만 고장 시작"],
        ["지표", "P{#Up=1}", "transient — Point/Curve"],
        ["관찰", "시점 12개 · 곡선 0–60h(51점) · 격자 0.1h(101점)", "세 .mry로 실행"],
        ["핵심 결과 ①", "P(10h) = 0.606480812", "기준 0.606481과 일치"],
        ["핵심 결과 ②", "∫₀¹⁰ P dt = 3.577447 h", "Simpson 0.1h에서 기준값과 일치"],
        ["비교", "작동 시작 P(10)=0.939352, ∫=9.642h", "초기 marking의 효과"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.7,4.0,2.5], size=11.5, row_h=0.5, bold_col0=True)
    draw_pn(s, 9.35, 1.95, s=0.62, up=0, down=1, names=True)
    rect(s, 8.95, 4.35, 3.9, 2.15, fill=TINT, round_=0.05)
    tx(s, 9.2, 4.55, 3.4, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.2, 4.98, 3.5, 1.45,
       "models/ points_down·curve_down·grid_fine.mry\nresults/ *_stdout.txt · T-TransientAnalysis.txt\nrun_sample.py (자동 대조 실행기)",
       size=10.5, color=TEXT, font=F, leading=1.4)
    tx(s, 0.55, 5.8, 8.15, 0.8,
       "다음 11회차 예고 — Repair를 없애 '처음 고장에 멈추는' 모델로 바꾸면 생존확률 e^(−λt)와\n평균 흡수시간(MTTA)이 등장합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표 = 과제 '적분 수렴 표' 제출 양식의 뼈대. T-TransientAnalysis.txt도 기록물로 제출.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 49, "G", "과제 안내", "개인 실습 — 예측을 먼저 적고 실행")
    tasks = [
        ("과제 ① — 작동 시작 적분", "1회차 curve_up 데이터(또는 재실행)로 ∫₀¹⁰을 Simpson 계산하고 9.642256h와 대조.",
         "격자 11점 사용"),
        ("과제 ② — 구간 확장", "∫₀³⁰을 공식으로 예측하고 curve_down 실측의 Simpson과 비교. 15장 감각으로 sanity check.",
         "예: 0.909091·30 = 27.27보다 작아야"),
        ("과제 ③ — 수렴 표 작성", "사다리꼴·Simpson × 1h·0.5h·0.1h의 6행 표를 만들어 오차 추세를 기록(38장 양식).",
         "오차 출처 열 포함"),
    ]
    for i, (t, d, hint) in enumerate(tasks):
        y = 1.85 + i*1.5
        rect(s, 0.55, y, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, 0.85, y+0.22, i+1, fill=PRIMARY, size=14, d=0.38)
        tx(s, 1.45, y+0.18, 4.4, 0.4, t, size=15, bold=True, color=INK)
        tx(s, 1.45, y+0.62, 8.1, 0.5, d, size=12.5, color=MUTED)
        tx(s, 9.7, y+0.55, 2.9, 0.5, hint, size=11, color=AMBER, font=F)
    footer(s, "제출 — 예측 메모 + stdout 원본 + 계산 과정(격자·방법·오차). run_sample.py --model grid_fine 식의 단일 실행도 가능")
    note(s, "과제 ② 예상 답: 0.909091·[30+(e^{−3.3}−1)/0.11] = 24.96h 근처 — 학생이 유도하게 둠.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "10회차 마무리 — 오늘의 한 줄", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 52", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.35, 11.6, 1.35,
       "“시점의 높이가 확률이고, 구간의 면적이 시간이다 —\nP(10h) = 0.606481,  ∫₀¹⁰ P dt = 3.577447h.”",
       size=24, bold=True, color=WHITE, leading=1.35)
    items = [
        ("구분", "과도=시간 t의 질문, 정상=장기 비율"),
        ("시작", "초기 marking이 유한 t의 답을 결정"),
        ("적분", "P(t)의 면적 = 기대 가동시간 (단위 h)"),
        ("수치", "Simpson·격자 축소로 기준값에 수렴"),
        ("실행", "Point=한 점, Curve=전체 곡선+파일"),
    ]
    for i, (t, d) in enumerate(items):
        x = 0.9 + (i % 3)*3.95; y = 3.25 + (i//3)*1.6
        rect(s, x, y, 3.65, 1.3, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.22, y+0.18, 3.2, 0.35, t, size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.22, y+0.58, 3.25, 0.6, d, size=11, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.5, 11.6, 0.6,
       "검산 관례도 한 단계 늘었습니다 — 값 대조에 더해 '격자를 줄인 수렴 기록'까지 남깁니다.",
       size=13, color=RGBColor(0xC7,0xD3,0xDE))
    note(s, "높이/면적 한 줄이 오늘의 요약(39장 그림과 짝). 칠판에 남겨 다음 회차 시작 때 다시 읽기.")

def s51(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "10회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "51 / 52", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "P(20h)과 ∫₀²⁰ P dt는 각각 얼마인가?",
         "P(20h)=0.808361(33장 표), ∫₀²⁰=10.833h\n(46장 유도·실측 일치). 확률과 시간, 단위가 다릅니다."),
        ("Q2", "오늘 곡선에서 사다리꼴 적분은 왜 항상\n기준값보다 작았나?",
         "곡선이 위로 볼록(오목 증가)이라 직선 근사가\n곡선 아래를 지나기 때문. 간격을 줄이면 3.577391로\n접근 — 29·38장 수렴 표의 정체(②)."),
        ("Q3", "작동 시작과 고장 시작, 정상상태에서의\n작동 확률은?",
         "둘 다 0.909091 — 초기 marking은 과도(유한 t)에만\n영향(7장). 차이는 e^(−0.11t)로 사라집니다."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.05, 3.2, 1.4, "해설 — " + a, size=11, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "과제 ①·②·③(49장) 제출 — 예측 메모와 stdout 원본, 수렴 표를 함께.",
       size=12, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q2의 오목/볼록 표현은 '증가하면서 완만해지는(위로 볼록)' 곡선으로 구두 보정. 해설 근거: 33·46·29·38·7장.")

def s52(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 11회차에서 계속", size=15, bold=True,
       color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 10.5, 1.0, "다음 주제 — 흡수와 최초 도달", size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.2, 1.0,
       "Repair를 지워 '처음 고장에 멈추는' 모델을 만듭니다. 생존확률 e^(−λt), 최초 고장 시각,\n"
       "평균 흡수시간(MTTA) — Transient 창의 “Mean Time to Absorption” 체크박스를 오늘 봤습니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "52 / 52", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "다음 회차 준비물: 오늘 points_down.mry 열어 Repair 줄을 지우면 어떻게 되는지 미리 생각해 오기.")
