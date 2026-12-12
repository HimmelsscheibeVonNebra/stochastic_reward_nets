# -*- coding: utf-8 -*-
"""11회차 슬라이드 26–50번."""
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
    header(s, 26, "D", "GUI 모델과 CLI 모델", "같은 net을 .mry로 쓰면 이렇게 됩니다")
    chip(s, 0.55, 1.62, "모식도")
    code_block(s, 0.55, 2.05, 7.3, 3.7, [
        [("SPN NoRep {", "E8EDF2")],
        [(" place Up(tokens=1);", "E8EDF2")],
        [(" place Down(tokens=0);", "E8EDF2")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);", "E8EDF2")],
        [(" metric surv = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Up=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("evalTime=50.0;", "7FD1A8")],
        [("main {", "8FA8BC")],
        [(" for evalTime in [50.0,100.0,150.0,200.0,300.0,400.0] {", "E8EDF2")],
        [("  s = solve(NoRep,surv);", "E8EDF2")],
        [("  println(\"RESULT,norep,\"..evalTime..\",\"..s);", "E8EDF2")],
        [(" }", "8FA8BC")],
        [("}", "8FA8BC")],
    ], size=10.5, title="norep_up.mry (실제 파일 전문)")
    tx(s, 8.15, 2.2, 4.7, 3.6,
       "1회차 대비 새로운 점 —\n\n"
       "•  timed 전이가 Fail 하나뿐(Repair 없음)\n"
       "•  지표는 P{#Up=1} 하나 — 뜻은 생존확률(8장)\n"
       "•  for 루프로 관찰 시점 6개를 한 번에\n\n"
       "GUI와 CLI는 같은 모델(1회차 대응).\n검증 기록이 남는 CLI로 실행값을 만듭니다.",
       size=13, color=TEXT, leading=1.45)
    note(s, "모델 이름 NoRep의 'Rep'는 Repair의 부재를 뜻함. 이름이 질문을 기억하게 한다 — 네이밍 관례.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "곡선용 모델 — norep_curve", "그래프를 위해 시점을 17개로 늘립니다")
    code_block(s, 0.55, 2.05, 7.3, 3.3, [
        [("SPN NoRepC {", "E8EDF2")],
        [(" place Up(tokens=1);  place Down(tokens=0);", "E8EDF2")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);", "E8EDF2")],
        [(" metric surv = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Up=1}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("main {", "8FA8BC")],
        [(" for evalTime in [0.0,25.0,50.0,75.0,100.0,125.0,150.0,175.0,", "7FD1A8")],
        [("   200.0,225.0,250.0,275.0,300.0,350.0,400.0,450.0,500.0] {", "7FD1A8")],
        [("  s = solve(NoRepC,surv);", "E8EDF2")],
        [("  println(\"RESULT,norepc,\"..evalTime..\",\"..s);", "E8EDF2")],
        [(" }", "8FA8BC")],
        [("}", "8FA8BC")],
    ], size=10.5, title="norep_curve.mry — 0–500h, 17시점")
    tx(s, 8.15, 2.2, 4.7, 3.5,
       "왜 모델을 두 개로 나누나 —\n\n"
       "•  표용(norep_up): 시점 6개 — 결과표 읽기에 충분\n"
       "•  곡선용(norep_curve): 25h 간격 17점 — 부드러운\n"
       "    감쇠 곡선(32장)\n\n"
       "모델 정의는 완전히 같고 시점 목록만 다릅니다.\n'질문에 맞는 관찰 설계'도 모델링입니다.",
       size=13, color=TEXT, leading=1.45)
    note(s, "run_sample.py가 두 모델을 모두 실행·대조함. 곡선 파일이 있어야 32장 차트·35장 면적 검산이 실측 기반이 됨.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "실행 방법", "한 줄 명령 — 1회차와 동일한 절차")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.3, 2.6, [
        [("$ java -jar Mercury6.2.jar -cli models/norep_up.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,norep,50,0.6065309050000001", "E8EDF2")],
        [("RESULT,norep,100,0.36787957200000004", "E8EDF2")],
        [("  ...  (총 6개 시점)", "8FA8BC")],
    ], size=11, title="실행 명령과 출력 시작")
    tx(s, 8.15, 2.2, 4.7, 3.6,
       "패키지 실행기 —\n\n"
       "  python3 run_sample.py\n\n"
       "3개 모델(norep_up·norep_curve·rep_up)을\n실행하고 기준값 e^(−λt)과 자동 대조합니다.\n"
       "원본 stdout은 results/에 보존됩니다.",
       size=13, color=TEXT, leading=1.45)
    rect(s, 0.55, 5.0, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.2, 11.7, 0.95,
       "출력 형식 — RESULT,모델태그,시각,값. 값은 P{#Up=1}(생존확률).\n"
       "자릿수는 Mercury가 출력하는 대로 보존합니다(1회차 관례) — 표에서는 6자리 반올림해 함께 표기합니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "강의실에서는 run_sample.py 실행 장면 + results/ 파일 열어보기로 충분.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "Transient Analysis 창에서도", "GUI에서는 이 창이 같은 계산을 합니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 0.7, 2.05, 6.6, 4.5)
    tx(s, 0.7, 6.6, 6.6, 0.3, "Transient Analysis 창 (매뉴얼 Figure 94) — Uniformization, Time, Precision",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["설정", "오늘 값", "설명"],
        ["Method", "Uniformization", "수치해석(기본)"],
        ["Time", "50 → 400", "관찰 시점(h), 6회 반복"],
        ["Precision", "10⁻⁷ (기본)", "결과 자릿수의 근거"],
    ]
    tbl(s, 7.6, 2.2, 5.25, rows, col_w=[1.3,1.7,2.2], size=12, row_h=0.56, bold_col0=True)
    tx(s, 7.6, 4.7, 5.25, 1.4,
       "GUI에서는 Expression에 P{#Up=1}을 고르고\nTime을 6번 바꿔 Run.\nCLI의 for 루프가 이 반복을 대신합니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "과도 해석 창의 세 번째 재방문(1·2·10회차). 이 수치해석 결과가 12회차에서 '참값' 역할로 재등장한다고 예고.")

# ---------- E·F. 실행과 결과 ----------
def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "F", "실행 결과 — 생존확률 표", "P{#Up=1} 실측 6시점과 유도 대조")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["시각 t (h)", "실측 P(Up)", "유도 e^(−0.01t)", "절대 오차", "생존율(%)"]]
    for t, v in _rows("norep_up"):
        rows.append([f"{t:g}", f"{v:.6f}", f"{math.exp(-0.01*t):.6f}",
                     f"{abs(v-math.exp(-0.01*t)):.1e}", f"{v*100:.2f}%"])
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.2,1.8,1.9,1.4,1.3], size=12.5, row_h=0.46, bold_col0=True)
    code_block(s, 8.4, 1.95, 4.4, 2.6, [
        "EIC",
        "RESULT,norep,50,0.6065309050000001",
        "RESULT,norep,100,0.36787957200000004",
        "RESULT,norep,200,0.135335027",
        "RESULT,norep,400,0.018315149000000003",
    ], size=9.5, title="stdout 원본 발췌")
    tx(s, 8.4, 4.75, 4.4, 1.4,
       "실측·유도가 소수 6자리 일치.\nt=400h 생존은 1.8% —\n평균 4배 시간에 살아 있는 장비는\n100대 중 2대 꼴입니다.",
       size=12.5, color=MUTED, leading=1.3)
    footer(s, "유도 열은 15장 손계산 표의 값 — 이제 실측 열이 옆에 놓였습니다")
    note(s, "'기준값 대조' 완성 장. 오차가 1e-9 수준인 것 — e^(−λt)가 이 모델의 정확한 답이라는 뜻(31장).")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "F", "왜 6자리까지 일치하는가", "이 모델은 닫힌해가 있고 Mercury는 그것을 계산합니다")
    bullets(s, 0.62, 1.95, 6.3, 3.6, [
        ("닫힌해", "2상태 흡수 CTMC의 해는 정확히 e^(−λt) — 근사가 아니라 수학적 답"),
        ("Mercury의 계산", "Uniformization 수치해석, 정밀도 10⁻⁷ — 닫힌해를 그 정밀도로 재현"),
        ("오차의 정체", "30장 표의 1e-9 잔차는 수치 정밀도이지 모델 오차가 아님"),
        ("역할 분담 예고", "다음 12회차에서 이 값이 '참값'이 되고 시뮬레이션이 맞혀 봅니다"),
    ], size=14, gap=11)
    rect(s, 7.2, 1.95, 5.6, 2.6, fill=GTINT, round_=0.05)
    tx(s, 7.5, 2.2, 5.1, 0.4, "검증의 사다리", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.5, 2.7, 5.1, 1.7,
       "①  손계산(유도) — 사람의 답\n"
       "②  Mercury 수치해석 — 기계의 답\n"
       "①과 ②가 일치 → 모델·식·실행 모두 신뢰\n"
       "(2회차에서 완성한 사다리의 흡수 버전)",
       size=13, color=TEXT, leading=1.45)
    tx(s, 0.55, 5.3, 12.2, 0.9,
       "일치하는 이유를 말로 설명할 수 있으면 '돌려놓고 믿는' 단계를 넘어섭니다 —\n"
       "보고서에는 이 장의 논리를 한 문단으로 적도록 권합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "수치 정밀도(1e-7)와 모델 오차의 구분 — 2회차 36장의 '오차 출처 설명' 관례 계속.")

def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "F", "생존곡선 — 실측 17점", "0.606531 · 0.367880 · 0.135335 … 감쇠의 전체 모습")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("무수리 생존 S(t) 실측")
    for t, v in _rows("norep_curve"):
        s1.add_data_point(t, v)
    s2 = cd.add_series("반감기 69.3h 기준선")
    s2.add_data_point(69.31, 0); s2.add_data_point(69.31, 0.55)
    s3 = cd.add_series("기준선 0.5")
    s3.add_data_point(0, 0.5); s3.add_data_point(500, 0.5)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2,0xE8,0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "생존확률 S(t)"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series, [PRIMARY, AMBER, AMBER], [2.75, 1.2, 1.2]):
        ser.format.line.color.rgb = c; ser.format.line.width = Pt(wd)
    tx(s, 9.0, 2.2, 3.85, 3.0,
       "읽는 법\n\n"
       "•  출발 S(0)=1, 단조 감소\n"
       "•  69.3h에서 0.5 통과(반감기)\n"
       "•  100h마다 대략 1/e 배 —\n"
       "    0.607→0.223→0.082…\n"
       "•  500h에서 0.007 — 사실상 종말",
       size=13, color=TEXT, leading=1.4)
    tx(s, 9.0, 5.5, 3.85, 0.9,
       "곡선이 매끈한 이유 — 매 순간\n같은 비율로 죽는 무기억 세계.",
       size=12, color=MUTED, leading=1.3)
    footer(s, "데이터: results/norep_curve_stdout.txt — 0–500h 17점(실제 실행값)")
    note(s, "기준선 0.5와 교차 시점 ≈69.3h를 눈으로 확인시키는 장. 33장 해석·35장 면적 검산의 데이터.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "F", "곡선 해석 — 시정수와 등비", "매 100h마다 정확히 1/e 배입니다")
    rows = [
        ["t (h)", "S(t) 실측", "100h 전 값과의 비", "비율"],
        ["50", "0.606531", "—", "—"],
        ["150", "0.223130", "0.606531", "0.367879 (=1/e)"],
        ["250", "0.082085", "0.223130", "0.367879 (=1/e)"],
        ["350", "0.030197", "0.082085", "0.367879 (=1/e)"],
        ["450", "0.011109", "0.030197", "0.367879 (=1/e)"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[1.0,1.8,2.2,2.3], size=12.5, row_h=0.5, bold_col0=True)
    bullets(s, 0.62, 5.15, 7.2, 1.6, [
        ("등비 구조", "S(t+100)=S(t)·e^(−1) — λt가 1 늘 때마다 같은 배율"),
        ("시정수 100h", "감쇠 척도 = delay = MTTF — 세 숫자가 하나(λ)에서 나옴"),
        ("반감기 69.3h", "17장 손계산을 곡선 위에서 확인(32장 기준선)"),
    ], size=13, gap=8)
    rect(s, 8.3, 2.0, 4.5, 4.3, fill=TINT, round_=0.05)
    tx(s, 8.55, 2.25, 4.0, 0.4, "지수 감쇠의 특성", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.55, 2.7, 4.05, 3.4,
       "어느 구간에서 보아도 같은 배율 —\n'이미 오래 버텼다'는 정보가\n생존 전망을 바꾸지 않습니다\n(무기억, 2회차).\n\n"
       "실제 장비가 마모된다면 이 곡선은\n더 가파라져야 합니다 — 그런 모델이\n14회차 위상형 분포입니다.",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "등비 검산은 실측값 나눗셈으로 — 계산기 하나면 되는 검증. 14회차 예고로 마감.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "F", "한 모델, 세 가지 읽기", "S(t) · F(t) · f(t) — 같은 분포의 다른 얼굴")
    rows = [
        ["함수", "식", "뜻", "t=100 값"],
        ["생존 S(t)", "e^(−λt)", "아직 무고장", "0.367880"],
        ["누적 F(t)", "1−e^(−λt)", "첫 고장 완료(=CDF)", "0.632120"],
        ["밀도 f(t)", "λe^(−λt)", "단위시간당 고장 밀도", "0.003679 /h"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.5,1.9,2.7,1.6], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.4, 7.6, 0.5, "검산 — S(t)+F(t)=1 : 0.367880+0.632120=1.000000 (모든 t)",
       size=13.5, bold=True, color=INK)
    rect(s, 8.3, 1.95, 4.5, 4.2, fill=GTINT, round_=0.05)
    tx(s, 8.55, 2.2, 4.0, 0.4, "Mercury로 잰 것은?", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.55, 2.65, 4.05, 3.3,
       "P{#Up=1} = S(t) 를 잰 것.\n\n"
       "P{#Down=1}을 지표로 넣으면 F(t),\n두 지표의 합은 늘 1 — marking\n보존의 확률 버전(36장).\n\n"
       "f(t)는 지표가 아니라 미분 —\nF의 기울기로 읽습니다.",
       size=12.5, color=TEXT, leading=1.45)
    footer(s, "F(t)=P(T≤t) — 7장에서 정의한 확률변수 T의 CDF가 바로 이것입니다")
    note(s, "신뢰성공학 용어(생존함수/CDF/hazard)의 첫 정식 소개. f(100)=0.0037/h는 '이 시점의 순간 고장 밀도' 정도로.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "F", "MTTF = 곡선의 면적 — 실측 검산", "16장 유도 E[T]=1/λ를 실측 곡선으로 확인")
    chip(s, 0.55, 1.62, "실행값")
    steps_calc(s, 0.55, 2.25, 6.0, [
        ("방법", "norep_curve 17점으로 사다리꼴\n면적 근사(0–500h)"),
        ("0–300h", "25h 간격 12구간 → 95.52 h"),
        ("300–500h", "50h 간격 4구간 → 4.39 h"),
        ("꼬리 추가", "500h 이후 ∫≈S(500)/λ=0.67 h"),
    ], gap=1.02)
    rect(s, 6.95, 2.15, 5.85, 1.8, fill=GTINT, round_=0.06)
    tx(s, 7.25, 2.38, 5.3, 0.4, "합계 — 면적 ≈ 100.6 h", size=15, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.25, 2.85, 5.3, 1.0,
       "95.52 + 4.39 + 0.67 = 100.58 h.\n유도값 1/λ = 100 h와 일치 —\n차이 0.6h는 이산 근사(사다리꼴) 오차.",
       size=13, color=TEXT, leading=1.35)
    tx(s, 0.55, 6.0, 12.2, 1.0,
       "의미 — 실행 결과에서 곡선 전체를 읽으면 평균(입력했던 delay=100)까지 되찾습니다.\n"
       "'입력 → 곡선 → 평균'이 닫히는 것은 모델·실행·유도가 하나의 이야기라는 증거입니다.",
       size=13.5, color=TEXT, leading=1.35)
    footer(s, "데이터: results/norep_curve_stdout.txt 17점 — 파생 계산(면적)은 손 계산기·스크립트로")
    note(s, "사다리꼴 값은 슬라이드 계산기로 검산 가능한 수준. '곡선 아래 면적=평균' 직관이 이 장의 수확.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "F", "보존 검산 — S+F=1", "확률의 합이 늘 1임을 실측으로 확인")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["t (h)", "P{#Up=1} 실측", "1−S(t) 파생", "유도 F(t)=1−e^(−λt)", "차이"]]
    for t, v in _rows("norep_up"):
        f_ = 1 - v
        rows.append([f"{t:g}", f"{v:.6f}", f"{f_:.6f}", f"{1-math.exp(-0.01*t):.6f}", "0.000000"])
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.1,1.9,1.7,2.2,1.2], size=12.5, row_h=0.46, bold_col0=True)
    rect(s, 8.45, 2.0, 4.35, 2.8, fill=GTINT, round_=0.05)
    tx(s, 8.7, 2.25, 3.85, 0.4, "무엇을 검증했나", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.7, 2.7, 3.9, 1.9,
       "•  두 marking 확률의 합 = 1\n    (토큰 보존의 확률 버전)\n\n"
       "•  파생값 1−S가 유도 CDF와 일치\n\n"
       "→  '아직 Up'의 여밄이 곧 '이미 Down'.",
       size=12, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.2, 7.6, 0.8,
       "파생 열은 손으로 만든 것 — Mercury 출력은 S뿐이라는 점을 기록에 남기세요(2회차 관례).",
       size=12.5, color=MUTED)
    note(s, "P{#Down=1} 지표를 추가했다면 실측으로 0 대신 정상 비교 가능 — 과제 안내(49장)와 연결.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "F", "실무 읽기 — 보증 기간 설계", "생존확률은 그대로 사업 언어가 됩니다")
    rows = [
        ["기한 t", "생존 S(t) 실측", "해석 (100대 출하 가정)"],
        ["100 h", "0.367880", "약 37대 무고장 — 보증 100h이면 63대 클레임 잠재"],
        ["200 h", "0.135335", "13대 수준 — 대부분 첫 고장 경험"],
        ["400 h", "0.018315", "2대 — 사실상 전원 고장 경험"],
        ["500 h", "0.006737", "1대 미만 — 무수리 가정의 한계 지점"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.3,2.2,8.7], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.05, 12.2, 0.5,
       "보증 기간을 100h로 잡을지 200h로 잡을지는 이 표 하나로 논의가 시작됩니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.7, 12.2, 1.0,
       "단, 무수리 모델의 가정을 잊지 말 것 — 실제 장비는 고장 나면 수리되어 돌아옵니다.\n"
       "'첫 고장까지'와 '운영 전체'를 어떻게 볼지가 다음 장들의 주제입니다(42장~).",
       size=13, color=MUTED, leading=1.3)
    note(s, "SLA·워런티 언어로 환산하는 습관. 500h 값 0.006737은 norep_curve 마지막 점(곡선 파일 인용).")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "F", "기준값 대조표 — 총정리", "오늘 결과 검증, 유도 vs 실행")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값(손계산)", "실제 실행값(Mercury)", "절대 오차"],
        ["S(50h)", "e^(−0.5) = 0.606531", "0.606531", "< 1×10⁻⁹"],
        ["S(100h)", "e^(−1) = 0.367879", "0.367880", "1×10⁻⁷ (정밀도)"],
        ["S(200h)", "e^(−2) = 0.135335", "0.135335", "< 1×10⁻⁹"],
        ["반감기 t(S=0.5)", "ln2/λ = 69.31 h", "곡선 교차 확인(32장)", "—"],
        ["MTTF = 면적", "1/λ = 100 h", "사다리꼴 100.6 h(35장)", "0.6 (근사 오차)"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.4,3.2,3.6,2.0], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.4, 12.2, 0.9,
       "오차의 출처를 적는 것이 관례(2회차~) — 여기서는 ① 수치 정밀도 10⁻⁷, ② 면적의 이산 근사.\n"
       "둘 다 '모델이 틀렸다'가 아니라 '계산의 성질'임을 구분해서 설명합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "과제 보고서의 대조표 양식. S(100h)의 1e-7 차이는 사실 e^(−1)의 참값 0.3678794와 Mercury 0.3678796의 차이.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "F", "관찰 노트 — 무수리 모델", "오늘 남긴 기록의 목록")
    rows = [
        ["기록", "위치", "내용"],
        ["모델", "models/norep_up.mry", "표용 6시점 — 결과표의 근거"],
        ["모델", "models/norep_curve.mry", "곡선용 17시점 — 차트·면적 검산"],
        ["실행", "results/*_stdout.txt", "RESULT 행 원본(자릿수 보존)"],
        ["기준", "15장 표", "e^(−λt) 유도값 — 대조의 상대"],
        ["검산", "35·36장", "면적≈100h, S+F=1"],
    ]
    tbl(s, 0.55, 1.95, 8.15, rows, col_w=[1.1,3.1,4.4], size=12, row_h=0.52, bold_col0=True)
    rect(s, 9.0, 1.95, 3.8, 2.5, fill=ATINT, round_=0.05)
    tx(s, 9.25, 2.2, 3.3, 0.4, "한 줄 결론", size=13.5, bold=True, color=AMBER)
    tx(s, 9.25, 2.65, 3.35, 1.6,
       "무수리 지수 모델의 시간은\nS(t)=e^(−λt) 하나로 요약되고,\nMercury가 그 값을 그대로 돌려줍니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.4, 8.15, 0.9,
       "다음 질문 — 이 '운명'의 곡선은 수리 전이 하나로 얼마나 달라질까?\n비교 실험으로 넘어갑니다(42장~).",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "기록 목록=재현성 체크리스트. 파일명을 언급해 학생이 패키지를 열어보게 유도.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "F", "예측 회수 — 18장 문제", "λ가 절반이면 곡선이 두 배 느어집니다")
    chip(s, 0.55, 1.7, "예측")
    steps_calc(s, 0.55, 2.3, 5.9, [
        ("예측 문제", "평균 200h(λ=0.005 h⁻¹)의\nt=200h 생존은?"),
        ("λt 계산", "0.005×200 = 1"),
        ("즉시 해석", "λt=1 → e^(−1)\n(14장 t=100과 같은 값)"),
        ("답", "S(200)=e^(−1)=0.367879"),
    ], gap=1.02)
    rect(s, 6.9, 2.15, 5.95, 2.2, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "추가 예측도 확인", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.2, 2.85, 5.4, 1.4,
       "t=100h이면 λt=0.5 → e^(−0.5)=0.606531.\n"
       "오늘 실측의 t=50 값(0.606531)과 정확히 같습니다 —\n"
       "λt가 같으면 생존확률은 같습니다(15장 등비 관찰).",
       size=13, color=TEXT, leading=1.35)
    tx(s, 0.55, 6.05, 12.2, 0.9,
       "구조적 교훈 — 시간을 λ로 나눈 '무차원 시간' λt만이 본질입니다. delay를 두 배로 늘리는 것은\n"
       "곡선을 수평으로 두 배 늘리는 것과 같습니다. 실제 모델 실행은 과제(49장)입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'무차원 시간' 개념은 이후 모든 회차에서 재사용. 과제로 실측 대조까지 시키면 예측→확인 사이클 완성.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "F", "전환 — 수리가 있다면", "같은 장비, 다른 정책, 다른 운명")
    tx(s, 0.55, 1.9, 12.2, 0.8,
       "여기까지의 곡선은 '고장 나면 끝'이라는 가정의 결과였습니다.\n"
       "정비 인력이 붙는 순간 이야기가 어떻게 바뀌는지 비교 실험으로 확인합니다.",
       size=15, bold=True, color=INK, leading=1.35)
    stat(s, 1.0, 3.4, 5.2, "e^(−λt) → 0", "무수리 — t→∞ 생존 0 (오늘 실측)", color=AMBER, size=34, lsize=13)
    stat(s, 7.2, 3.4, 5.2, "10/11 = 0.9091", "수리 있음 — 7회차 정상상태 가용도", color=ACCENT, size=34, lsize=13)
    tx(s, 0.55, 5.6, 12.2, 0.8,
       "같은 지표식 P{#Up=1}, 같은 시간축 — 전이 하나의 차이가 만드는 대비입니다. 45장에서 두 곡선을 겹칩니다.",
       size=13.5, color=MUTED)
    note(s, "비교 실험(42장~)의 다리. 7회차 값 10/11을 기억하는 학생에게는 '그 값의 과도 과정'이라는 프레임.")

# ---------- G. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "G", "조건 변경 실험 — 개요", "수리 전이 하나를 다시 넣습니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 0.8,
       "변경 — Repair(delay=10h)와 arc 2개를 추가. 나머지는 모두 고정.",
       size=19, bold=True, color=INK)
    rows = [
        ["항목", "기준 모델(norep)", "변경 모델(rep)"],
        ["timed 전이", "Fail 100h 1개", "Fail 100h + Repair 10h"],
        ["arc", "2개(한 방향)", "4개(순환)"],
        ["Down", "흡수(이중 원)", "재기동 가능 — 흡수 아님"],
        ["P{#Up=1}의 뜻", "생존확률 S(t)", "시점 가용도 A(t) (8장)"],
        ["예측 t→∞", "0", "10/11 = 0.909091 (7회차)"],
    ]
    tbl(s, 0.55, 3.4, 7.9, rows, col_w=[1.9,2.9,3.1], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 8.7, 3.4, 4.1, 2.6, fill=ATINT, round_=0.05)
    tx(s, 8.95, 3.62, 3.6, 0.4, "예측 점검 질문", size=13.5, bold=True, color=AMBER)
    tx(s, 8.95, 4.05, 3.65, 1.85,
       "•  초반(t≈0)은 어느 쪽이\n   더 높을까? (힌트: 초기 Up)\n"
       "•  두 곡선은 몇 시간쯤\n   갈라설까? (Repair 시정수 10h)",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "'초반은 같다(아직 고장 전) → 갈라선다 → 각자의 운명' 예측 유도. 정답은 45장 차트에서 확인.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "G", "변경 모델 — 한 줄 추가", ".mry의 diff가 곧 실험 설계")
    code_block(s, 0.55, 2.0, 7.3, 2.5, [
        [("SPN Rep {", "E8EDF2")],
        [(" place Up(tokens=1);  place Down(tokens=0);", "E8EDF2")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);", "E8EDF2")],
        [(" timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);", "7FD1A8")],
        [(" metric avail = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Up=1}\");", "E8EDF2")],
        [(" ... (main은 시점 4개 외 동일)", "8FA8BC")],
    ], size=10.5, title="rep_up.mry — 초록 줄만 추가")
    ctmc_chain(s, 8.6, 2.2, 4.2, 2.6,
               states=[("Up", 0.18, 0.5, False, True), ("Down", 0.82, 0.5, False, False)],
               arcs=[("Up", "Down", "0.01", 0.26), ("Down", "Up", "0.1", 0.26)], d=0.56, size=10)
    tx(s, 8.35, 4.85, 4.7, 0.5, "이중 원이 사라졌습니다 — 순환 CTMC",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 4.9, 7.3, 1.4,
       "지표 이름을 surv에서 avail로 바꾼 이유 — 이제 이 값은 생존확률이 아니라 시점 가용도입니다(8장).\n"
       "모델 파일에 의미를 새기는 것도 문서화의 일부입니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "1회차 모델로 정확히 돌아온다는 점 강조 — '1회차 P{#Up=1}은 가용도였다'가 8장 정의의 회수.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "G", "rep 실행 결과 — 수렴", "0.909462 → 0.909091, 네 시점이면 충분합니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["시각 t (h)", "실측 P(Up)", "기준 10/11", "편차"]]
    for t, v in _rows("rep_up"):
        rows.append([f"{t:g}", f"{v:.6f}", "0.909091", f"{v-10/11:+.6f}"])
    tbl(s, 0.55, 1.95, 6.9, rows, col_w=[1.4,1.9,1.8,1.8], size=13, row_h=0.5, bold_col0=True)
    code_block(s, 7.7, 1.95, 5.1, 1.9, [
        "EIC",
        "RESULT,rep,50,0.909462481",
        "RESULT,rep,100,0.9090924770000001",
        "RESULT,rep,200,0.909091003",
        "RESULT,rep,400,0.909091003",
    ], size=10, title="stdout 원본 발췌")
    bullets(s, 7.7, 4.1, 5.1, 2.2, [
        ("수렴 속도", "시정수 1/(λ+μ)=9.1h — 50h(≈5.5τ)면 소수 셋째까지 도달"),
        ("7회차 회수", "정상상태 해석 10/11을 과도가 먼저 도달해 확인"),
        ("t=400", "편차 1e-9 — 사실상 정상상태"),
    ], size=12.5, gap=9)
    tx(s, 0.55, 5.35, 6.9, 0.9,
       "무수리 모델과 같은 표 형식, 정반대의 행방 —\n같은 지표식이 어떻게 0.909091에 머무는지는 다음 차트가 보여줍니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "10회차(과도해석)에서 이미 본 수렴의 '왜 10/11인가' 질문을 7회차 유도로 연결. 편차 +는 위로, −는 아래로 부호 표기.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "G", "운명 대비 — 두 곡선, 한 축", "0으로 감쇠 vs 0.909091 수렴")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("무수리 생존 S(t)")
    for t, v in _rows("norep_curve"):
        s1.add_data_point(t, v)
    s2 = cd.add_series("수리 있음 가용도 A(t)")
    for t, v in _rows("rep_up"):
        s2.add_data_point(t, v)
    s3 = cd.add_series("기준선 10/11")
    s3.add_data_point(0, 10/11); s3.add_data_point(500, 10/11)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2,0xE8,0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#Up=1}"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series, [AMBER, ACCENT, PRIMARY], [2.5, 2.5, 1.2]):
        ser.format.line.color.rgb = c; ser.format.line.width = Pt(wd)
    tx(s, 9.0, 2.2, 3.85, 3.1,
       "읽는 법\n\n"
       "•  출발은 둘 다 1 — 아직 첫 고장 전\n"
       "•  갈라짐은 첫 고장 이후:\n"
       "    노랑(무수리)은 내려가고\n"
       "    초록(수리)은 되돌아온다\n"
       "•  초록의 평평함 = 정상상태 10/11\n"
       "•  노랑의 0 = 언젠가 반드시 고장",
       size=13, color=TEXT, leading=1.4)
    tx(s, 9.0, 5.55, 3.85, 0.8,
       "한눈에 보는 '정비 계약의 가치' —\n이 대비가 오늘의 하이라이트입니다.",
       size=12, color=MUTED, leading=1.3)
    footer(s, "데이터: norep_curve 17점 + rep_up 4점 (results/ 원본) — 같은 축 0..1")
    note(s, "두 곡선의 초반 일치(≈50h까지 시각적으로 겹침)도 포인트 — 갈라짐은 첫 고장 이후부터. 8장 정의의 그림 버전.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "해석 — 같은 식, 다른 운명", "생존확률과 가용도의 구분을 실험으로 확정")
    rows = [
        ["", "무수리 norep", "수리 있음 rep"],
        ["곡선의 행방", "0 으로 감쇠", "0.909091 수렴"],
        ["P{#Up=1}의 의미", "생존확률 S(t)=P(첫 고장>t)", "시점 가용도 A(t)=P(t에 작동)"],
        ["들어간 이력", "첫 고장까지 한 구간", "고장·수리 반복 전체"],
        ["t→∞ 답", "0 — 운명은 정해짐", "10/11 — 운명은 순환"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.8,3.0,3.1], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.7, 1.95, 4.1, 2.7, fill=ATINT, round_=0.05)
    tx(s, 8.95, 2.18, 3.6, 0.4, "정비 계약의 가치", size=13.5, bold=True, color=AMBER)
    tx(s, 8.95, 2.62, 3.65, 1.9,
       "수리 전이 하나(평균 10h)가\n면적 100h의 일회성 생명을\n무한 운용·가용도 0.909로 바꿉니다.\n"
       "비용(정비 인력) 대비 효과(가동 연장)를\n같은 그림에서 논할 수 있습니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.15, 12.2, 1.1,
       "8장의 정의가 실험으로 닫혔습니다 — 지표식은 같아도 모델이 뜻을 결정합니다.\n"
       "보고서에 지표를 쓸 때 '이 값은 무엇의 확률인가'를 한 문장으로 적는 것이 오늘의 최종 규칙입니다.",
       size=13.5, color=TEXT, leading=1.35)
    note(s, "'정비 계약' 스토리로 기억 남기기. 4회차(공유 인력)·9회차(인력 추가 설계)로 이어지는 계보의 출발점.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "정리 — 오늘의 계산 골격", "흡수 CTMC → 생존곡선 → 대조")
    steps = [("환산", "delay 100h\n→ λ=0.01 h⁻¹"),
             ("생존식", "S(t)=e^(−λt)\n반감기 69.3h·MTTF 100h"),
             ("실측 대조", "6자리 일치\n(30·38장)"),
             ("운명 대비", "Repair 추가 →\n0 vs 0.909091 (45장)")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.75, 12.2, 0.5, "이 골격은 14회차(위상형 수리)·15회차(대기열 흡수)에서 그대로 재등장합니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "검산 관례 정리 — 유도(기준값)와 실행(실측)을 나란히 두고, 오차의 출처(정밀도·근사)를 말로 설명.\n"
       "여기에 '지표의 문장화'(이 값은 무엇의 확률인가)가 오늘 추가되었습니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "골격 카드=요약의 시각 버전. 48장 요약표와 대응.")

# ---------- H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "H", "완성 모델·입력값 요약", "다음 회차에 이어질 개념들")
    rows = [
        ["구성", "이름", "설정", "비고"],
        ["place", "Up / Down", "marking 1 / 0", "Down=흡수(norep)"],
        ["timed transition", "Fail / (Repair)", "Exponential 100 / 10 (h)", "rep 모델만 Repair 존재"],
        ["지표", "surv / avail", "P{#Up=1}", "transient 50–500h"],
        ["핵심 결과", "0.367880 (t=100h)", "기준 e^(−1)=0.367879", "6자리 일치"],
        ["대조 결과", "rep → 0.909091", "기준 10/11 (7회차)", "운명 대비 45장"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.8,2.2,3.0,2.2], size=11.5, row_h=0.56, bold_col0=True)
    pn_model(s, 8.95, 2.1, 3.9, 2.5,
             places=[("Up", 0.12, 0.5, 1), ("Down", 0.88, 0.5, 0)],
             transitions=[("Fail", 0.5, 0.5, "timed", "100h")],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None)],
             place_d=0.5, size=10)
    rect(s, 8.9, 4.75, 3.95, 1.75, fill=TINT, round_=0.05)
    tx(s, 9.15, 4.95, 3.5, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.15, 5.38, 3.5, 1.1,
       "models/ norep_up·norep_curve·rep_up.mry\nresults/ *_stdout.txt · execution.json",
       size=10.5, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 5.85, 8.15, 0.8,
       "다음 12회차 예고 — 오늘의 0.367880을 '참값'으로 두고, 무작위 실험(몬테카를로)으로 같은 숫자를 맞혀 봅니다.\n"
       "신뢰구간과 √N 법칙이 새 주인공입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표=과제 '실행 기록' 양식. 12회차가 '시뮬레이션 3부작'(12·13·14 중 앞 2개)의 시작임을 예고.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "11회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "평균 200h 무수리 모델의\nt=200h 생존확률은?",
         "λt=0.005×200=1 → e^(−1)=0.367879.\n'평균의 시점'의 생존은 언제나 37% (18·40장)."),
        ("Q2", "평균 100h인데 100h에 생존이\n왜 50%가 아닌가?",
         "중앙값은 69.3h=ln2/λ — 절반은 그 전에\n고장. 평균은 오른꼬리에 끌려 100h (17장)."),
        ("Q3", "rep 모델의 P{#Up=1}은 t→∞에\n0.909091로 남는다. 무수리와 다른 이유는?",
         "수리 전이가 Down에서 나가는 길을 만들어\n흡수가 깨짐 — 같은 식, 다른 의미(8·46장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "과제 — ① λ=0.005 모델(delay=200)을 만들어 18장 예측과 대조  ② P{#Down=1} 지표 추가 후 S+F=1 실측 확인  ③ 결과 표에 '유도/실측/오차/출처' 네 열 완성",
       size=11.5, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q1이 지시서 예측 문제의 정답. 과제 ①은 40장 예측의 실측 마무리, ②는 36장 파생 검산의 실측 버전.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 12회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 11.0, 1.0, "다음 주제 — 과도 시뮬레이션과 신뢰구간",
       size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.5, 0.9,
       "Mercury 수치해석을 참값으로 두고, 무작위 표본 N개로 같은 확률을 다시 잽니다.\n"
       "추정값은 흔들리고 신뢰구간이 그 흔들림을 말합니다 — 오차는 √N으로 줄어듭니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "준비물: 오늘 norep_up.mry 열어보기 + run_sample.py 실행 경험. 12회차는 이 패키지 구조상 Mercury 시뮬레이터가 아니라 Python 몬테카를로를 씀을 예고.")
