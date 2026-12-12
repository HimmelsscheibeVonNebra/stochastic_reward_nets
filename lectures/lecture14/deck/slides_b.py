# -*- coding: utf-8 -*-
"""14회차 슬라이드 26–50번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_MARKER_STYLE
from pptx.util import Inches, Pt

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _rows(model):
    out = []
    for ln in open(f"{RUN}/results/{model}_stdout.txt"):
        if ln.startswith("RESULT,"):
            f = ln.strip().split(",")
            out.append((float(f[2]), float(f[3])))
    return out

def _cdf1(t): return 1 - math.exp(-t/10)
def _cdf2(t): return 1 - math.exp(-t/5) * (1 + t/5)

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "Token Game — 순서 확인", "Erlang은 반드시 Mid를 거칩니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig98_token_game_on.png", 0.6, 2.05, 7.0, 3.9)
    tx(s, 0.6, 6.05, 7.0, 0.3, "Token Game On (매뉴얼 Figure 98) — 활성 전이 초록",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["marking", "활성 전이", "발화 결과"],
        ["(1,0,0) Down", "S1만", "→ (0,1,0) Mid"],
        ["(0,1,0) Mid", "S2만", "→ (0,0,1) Done"],
        ["(0,0,1) Done", "없음(흡수)", "끝"],
    ]
    tbl(s, 7.9, 2.2, 4.95, rows, col_w=[1.7,1.4,1.8], size=12, row_h=0.52, bold_col0=True)
    tx(s, 7.9, 4.5, 4.95, 1.5,
       "Undo(Ctrl+Z)로 M0 복귀 후 반복해도\n순서는 항상 Down→Mid→Done.\n"
       "구조가 순서를 강제합니다 — 확률은\n'각 단계가 얼마나 걸리느냐'뿐입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "2회차(경쟁)·3회차(분기)와 달리 '선택지 없음' — 그래서 합의 분포(Erlang)가 성립한다는 구조적 이유.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "관찰 계획", "무엇을 어디서 볼지")
    rows = [
        ["#", "관찰", "근거", "확인 장"],
        ["1", "두 CDF의 4시점 값", "15장 검산표", "31·32"],
        ["2", "t=5·10h 지수 우세", "8장 최소 비용 논리", "36"],
        ["3", "t=20·40h Erlang 우세", "9장 꼬리 논리", "37"],
        ["4", "교차점 위치", "10장 t*≈12.5h", "33·34"],
        ["5", "차이의 소멸(t=40h)", "둘 다 1에 수렴", "38"],
    ]
    tbl(s, 0.55, 2.0, 8.15, rows, col_w=[0.4,3.1,2.6,1.6], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 9.0, 2.0, 3.8, 3.4, fill=ATINT, round_=0.05)
    tx(s, 9.25, 2.25, 3.3, 0.4, "예측 점검(17장)", size=13.5, bold=True, color=AMBER)
    tx(s, 9.25, 2.7, 3.35, 2.5,
       "Q1 — S=40h 우세와 차이 크기\nQ2 — S=12h 우세\n\n"
       "둘 다 '꼬리'와 '교차점'으로\n답할 수 있어야 합니다.\n실행 결과에서 회수합니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.4, 8.15, 0.8,
       "기준값은 이미 손으로 만들어 두었습니다(15장) — 실행은 확인 절차입니다.",
       size=13.5, bold=True, color=INK)
    note(s, "관찰 5개=오늘 결과 섹션의 목차. 예측 회수 지점을 미리 알려주는 것도 예측 문화의 하나.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "실행 전 점검", "동일 조건 최종 확인")
    rows = [
        ["항목", "① exp_repair", "② erlang2_repair", "일치?"],
        ["지표", "P{#Done=1}", "P{#Done=1}", "일치"],
        ["시점", "5·10·20·40h", "5·10·20·40h", "일치"],
        ["초기", "Down=1", "Down=1", "일치"],
        ["delay", "R=10", "S1=S2=5", "평균만 일치(10)"],
        ["구조", "2 place·1 전이", "3 place·2 전이", "다름(변인)"],
    ]
    tbl(s, 0.55, 2.0, 8.15, rows, col_w=[1.1,2.3,2.6,2.1], size=12.5, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.35, 8.15, 0.8,
       "변인은 구조 하나, 통제 항목은 셋 — 이 배치가 '분포 차이'를 깨끗하게 읽게 합니다.",
       size=13.5, bold=True, color=INK)
    stat(s, 9.2, 2.4, 3.6, "t* ≈ 12.5h", "예상 교차점 — 결과에서 확인", color=AMBER, size=26, lsize=12)
    note(s, "마지막 점검도 '통제된 비교' 문법. 교차점 예상값을 크게 걸어두면 33장 차트의 긴장감이 생김.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "전환 — 실행으로", "숫자가 말을 대신하게 합니다")
    rows = [
        ["구성", "설정", "비고"],
        ["모델 2개", "exp_repair / erlang2_repair", "diff 3줄(23장)"],
        ["지표", "P{#Done=1}", "완료 CDF"],
        ["시점", "5·10·20·40h", "짧은/넉넉한 기한 혼합"],
        ["기준", "15장 검산표", "6자리 일치 기대"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.4,3.4,3.1], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.0, 7.9, 0.8,
       "실행하고 나면 볼 것 — 우열의 '부호'가 시점에 따라 어떻게 바뀌는가.",
       size=14, bold=True, color=INK)
    stat(s, 8.8, 2.3, 4.0, "+0.129 → ?", "t=5h 격차 — 시점이 지나며 어떻게?", color=PRIMARY, size=26, lsize=13)
    note(s, "약 100분 경과. 결과·차트·SLA 해석 40분 + 비교·마무리.")

# ---------- F. 실행과 결과 ----------
def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "F", "실행 결과 — 나란히", "두 모델의 완료확률과 차이")
    chip(s, 0.55, 1.62, "실행값")
    e = dict((t, v) for t, v in _rows("exp_repair"))
    r = dict((t, v) for t, v in _rows("erlang2_repair"))
    rows = [["기한 S (h)", "① 지수 실측", "② Erlang 실측", "차이 ①−②", "우세"]]
    for t in (5.0, 10.0, 20.0, 40.0):
        d = e[t] - r[t]
        rows.append([f"{t:g}", f"{e[t]:.6f}", f"{r[t]:.6f}", f"{d:+.6f}", "지수" if d > 0 else "Erlang"])
    tbl(s, 0.55, 1.95, 8.6, rows, col_w=[1.3,2.0,2.2,1.7,1.3], size=13, row_h=0.52, bold_col0=True)
    rect(s, 9.5, 1.95, 3.3, 3.1, fill=ATINT, round_=0.05)
    tx(s, 9.75, 2.18, 2.85, 0.5, "핵심 관찰", size=13.5, bold=True, color=AMBER)
    tx(s, 9.75, 2.72, 2.85, 2.2,
       "차이의 부호가\n+0.129 → +0.038 →\n−0.044 → −0.015\n\nS=10h와 20h 사이에서\n우열이 뒤집혔습니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.85, 8.6, 1.6,
       "검산 관례 — '우세' 열과 '차이' 열은 stdout의 두 값을 계산해 만든 파생 열입니다.\n"
       "Mercury가 출력하는 것은 각 모델의 완료확률까지 — 파생 계산은 기록에 남기는 손 계산(2회차 관례).",
       size=13, color=MUTED, leading=1.35)
    footer(s, "원본: results/exp_repair·erlang2_repair_stdout.txt — 발췌는 다음 장")
    note(s, "'부호 반전'이 표에서 먼저 보이게 배치. 파생 열 관례 재확인은 11회차 36장과 동일.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "F", "stdout 원본 발췌", "RESULT 행 그대로")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.3, 3.2, [
        [("EIC", "7FD1A8")],
        [("# exp_repair_stdout.txt", "8FA8BC")],
        [("RESULT,expr,5,0.39346930700000005", "E8EDF2")],
        [("RESULT,expr,10,0.632120531", "E8EDF2")],
        [("RESULT,expr,20,0.864664732", "E8EDF2")],
        [("RESULT,expr,40,0.981684404", "E8EDF2")],
        [("", "E8EDF2")],
        [("# erlang2_repair_stdout.txt", "8FA8BC")],
        [("RESULT,erl2,5,0.264241094", "E8EDF2")],
        [("RESULT,erl2,10,0.593994153", "E8EDF2")],
        [("RESULT,erl2,20,0.9084218660000001", "E8EDF2")],
        [("RESULT,erl2,40,0.9969809150000001", "E8EDF2")],
    ], size=10.5, title="results/ 발췌 (자릿수 보존)")
    tx(s, 8.15, 2.2, 4.7, 3.4,
       "읽는 법 —\n\n"
       "•  태그 expr / erl2 로 모델 구분\n"
       "•  자릿수는 Mercury 출력 그대로\n"
       "•  표(30장)의 6자리는 여기서 반올림\n\n"
       "두 파일을 한 표로 모으는 작업이\n'비교'의 첫 단계입니다 —\n실행기가 이 병합까지 해 줍니다.",
       size=13, color=TEXT, leading=1.45)
    note(s, "1회차부터의 자릿수 보존 원칙 마지막 재확인. 태그 네이밍이 병합을 쉽게 한다는 실무 감각.")

def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "F", "검산 대조 — 손계산 vs 실측", "8개 값 전부 6자리 일치")
    chip(s, 0.55, 1.62, "기준값")
    e = dict((t, v) for t, v in _rows("exp_repair"))
    r = dict((t, v) for t, v in _rows("erlang2_repair"))
    rows = [["S (h)", "① 유도", "① 실측", "② 유도", "② 실측"]]
    for t in (5.0, 10.0, 20.0, 40.0):
        rows.append([f"{t:g}", f"{_cdf1(t):.6f}", f"{e[t]:.6f}", f"{_cdf2(t):.6f}", f"{r[t]:.6f}"])
    tbl(s, 0.55, 2.0, 8.6, rows, col_w=[0.9,1.9,1.9,2.0,1.9], size=12.5, row_h=0.5, bold_col0=True)
    rect(s, 9.5, 2.0, 3.3, 3.0, fill=GTINT, round_=0.05)
    tx(s, 9.75, 2.23, 2.85, 0.5, "무엇을 검증했나", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.75, 2.75, 2.85, 2.1,
       "•  Erlang-2 공식(14장) 적용 확인\n"
       "•  CTMC 수치해석(transient) 일치\n"
       "•  두 모델 구현 자체에 오류 없음\n\n"
       "→ 이제 차이를 '분포 탓'으로\n말해도 됩니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.7, 8.6, 1.7,
       "유도 열은 15장 검산표와 같은 값입니다 — 비교 실험 전에 두 모델 각각이 정확함을\n"
       "확인하는 이 관례가 '우열 해석'의 면책 조항입니다. 검증 없는 비교는 해석도 검증 없습니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "8값 6자리 일치 = exp·erl2 모두 이상 없음. 이제 33장 차트로 — 시각 하이라이트 구간.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "F", "두 CDF와 교차점 — 차트", "오늘의 하이라이트")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("지수(10h) — 유도 곡선")
    s2 = cd.add_series("Erlang-2(5+5) — 유도 곡선")
    tgrid = [i*0.5 for i in range(81)]
    for t in tgrid:
        s1.add_data_point(t, _cdf1(t)); s2.add_data_point(t, _cdf2(t))
    s3 = cd.add_series("지수 실측 4점")
    s4 = cd.add_series("Erlang 실측 4점")
    for t, v in _rows("exp_repair"): s3.add_data_point(t, v)
    for t, v in _rows("erlang2_repair"): s4.add_data_point(t, v)
    s5 = cd.add_series("교차점 t*≈12.5h")
    s5.add_data_point(12.56, 0); s5.add_data_point(12.56, 0.715)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES, Inches(0.55), Inches(1.95),
                            Inches(8.1), Inches(4.7), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(10.5)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2,0xE8,0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "완료확률 F(S)=P{#Done=1}"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "기한 S (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    def _style(ser, c, line=True, wd=2.5):
        if line:
            ser.format.line.color.rgb = c; ser.format.line.width = Pt(wd)
            ser.marker.style = XL_MARKER_STYLE.NONE
        else:
            ser.format.line.fill.background()
            ser.marker.style = XL_MARKER_STYLE.CIRCLE
            ser.marker.size = 7
            ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = c
            ser.marker.format.line.color.rgb = c
    _style(ch.plots[0].series[0], PRIMARY)
    _style(ch.plots[0].series[1], ACCENT)
    _style(ch.plots[0].series[2], PRIMARY, line=False)
    _style(ch.plots[0].series[3], ACCENT, line=False)
    _style(ch.plots[0].series[4], AMBER, line=True, wd=1.6)
    tx(s, 9.0, 2.15, 3.85, 3.2,
       "읽는 법\n\n"
       "•  파랑(지수)이 초반 리드\n"
       "•  초록(Erlang)이 12.5h 넘어 역전\n"
       "•  점 8개 = 실측(곡선 위에 얹힘)\n"
       "•  세로 주황선 = 교차점 t*\n\n"
       "곡선은 닫힌식(기준), 점은 실측 —\n서로 일치하는 것 자체가 검증(32장).",
       size=13, color=TEXT, leading=1.4)
    tx(s, 9.0, 5.6, 3.85, 0.9,
       "한 장 요약 — '어느 쪽이 빠른가'는\nS를 어디에 두느냐의 문제였습니다.",
       size=12.5, color=MUTED, leading=1.3)
    footer(s, "곡선: 13·14장 식(0.5h 간격), 점: results/ 실측 4점씩, 세로선: t*=12.56h 계산값")
    note(s, "이 덱의 시각적 하이라이트. 실측 점이 곡선 위에 정확히 얹히는 장면 — 기준·실측 일치의 그림 버전.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "F", "교차점 계산 — t*는 어디?", "12h와 13h 사이에서 뒤집힙니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["S (h)", "① 지수 1−e^(−S/10)", "② Erlang 1−e^(−S/5)(1+S/5)", "우세"],
        ["12", "0.698806", "0.691559", "지수 (+0.0072)"],
        ["12.5", "0.713495", "0.712703", "지수 (+0.0008)"],
        ["13", "0.727468", "0.732615", "Erlang (−0.0051)"],
        ["20", "0.864665", "0.908422", "Erlang (−0.0438)"],
    ]
    tbl(s, 0.55, 2.0, 8.6, rows, col_w=[1.0,2.4,3.0,2.2], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.75, 8.6, 0.5,
       "t* ≈ 12.56h — 평균(10h)의 약 1.25배 지점에서 교차합니다.",
       size=14.5, bold=True, color=INK)
    rect(s, 9.5, 2.0, 3.3, 3.2, fill=ATINT, round_=0.05)
    tx(s, 9.75, 2.23, 2.85, 0.5, "17장 Q2 회수", size=13.5, bold=True, color=AMBER)
    tx(s, 9.75, 2.75, 2.85, 2.3,
       "S=12h라면 아직 지수 우세\n(0.6988 > 0.6916).\n\n교차점 바로 아래는\n차이가 아주 작아\n'사실상 동급'입니다 —\n민감한 구간이라는 판독.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.4, 8.6, 0.8,
       "계산 근거 — 두 CDF가 같는 조건 1+2u=e^u (u=S/10)의 풀이 u≈1.256. 관찰용으로는 '12~13h 사이'면 충분합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "정밀한 t*는 강사용. 학생은 표의 부호 변화(12→13)로 위치를 잡게 하는 것이 교육상 효과적.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "F", "크기 역전 표", "부호가 한 번 바뀌고 차이는 소멸합니다")
    chip(s, 0.55, 1.62, "실행값")
    e = dict((t, v) for t, v in _rows("exp_repair"))
    r = dict((t, v) for t, v in _rows("erlang2_repair"))
    rows = [["S (h)", "① 지수", "② Erlang", "①−② (실측 차이)", "해석"]]
    labels = ["지수 크게 리드 — 최소 비용 효과", "지수 리드 축소 — 역전 접근",
              "Erlang 역전 — 꼬리 효과", "Erlang 우세 지속 — 차이는 축소"]
    for t, lab in zip((5.0, 10.0, 20.0, 40.0), labels):
        rows.append([f"{t:g}", f"{e[t]:.6f}", f"{r[t]:.6f}", f"{e[t]-r[t]:+.6f}", lab])
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[0.9,1.6,1.7,2.4,5.6], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.85, 12.2, 0.5,
       "부호 반전(S≈12.5h) 한 번 — 그 뒤로는 두 값 모두 1을 향해 가며 차이가 녹습니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.45, 12.2, 0.9,
       "왜 차이가 녹는가 — F(∞)=1이 양쪽 모두에게 같습니다. '언젠가는 끝난다'는 성질은 분포와 무관하므로,\n"
       "기한이 아주 넉넉하면 어느 분포든 같은 답(≈1)에 도달합니다(38장).",
       size=13, color=MUTED, leading=1.35)
    note(s, "'부호 반전 + 차이 소멸' 두 관찰이 이 표의 전부. 해석 열은 다음 두 장(36·37)의 요약이기도 함.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "F", "초반 해석 — 왜 지수가 이기나", "행운의 여지가 큰 쪽")
    bullets(s, 0.62, 2.0, 6.3, 3.3, [
        ("구조적 이유", "Erlang은 두 단계를 다 거쳐야 — 아주 빠른 완료가 원천적으로 어려움"),
        ("수학적 얼굴", "t→0에서 지수 CDF는 t에, Erlang은 t²에 비례 — 출발 속도가 다름"),
        ("실측", "S=5h: 0.393 vs 0.264 — 15%p 격차, 네 시점 중 최대"),
        ("SLA 뉘앙스", "기한이 빡빡한 정책(예: 30분 점검)에선 '아주 빨리 끝내는 능력'이 곧 점수"),
    ], size=13.5, gap=11)
    rect(s, 7.2, 2.0, 5.6, 2.6, fill=TINT, round_=0.06)
    tx(s, 7.5, 2.25, 5.1, 0.4, "행운의 가격", size=14.5, bold=True, color=PRIMARY)
    tx(s, 7.5, 2.7, 5.1, 1.7,
       "지수가 초반을 이기는 힘은 '무기억의 변덕'에서 나옵니다.\n"
       "그 변덕은 같은 이유로 꼬리에서 지게 됩니다(9장·37장) —\n"
       "초반 이득과 후반 손해가 같은 동전의 양면입니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.5, 12.2, 0.8,
       "한 문장 — 짧은 기한에서 유리한 것은 '평균이 빨라서'가 아니라 '최선의 경우가 빠라서'입니다.",
       size=14, bold=True, color=INK)
    note(s, "'최선의 경우(minimum work)' 언어가 8장 논리의 실측 회수. t² 출발은 33장 곡선의 초반 기울기 차이로.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "F", "후반 해석 — 왜 Erlang이 이기나", "꼬리가 가벼운 쪽")
    bullets(s, 0.62, 2.0, 6.3, 3.3, [
        ("구조적 이유", "변동이 작아 평균 근처에 몰림 — 20h(평균의 2배)면 90% 완료"),
        ("수학적 얼굴", "꼬리: 지수 e^(−t/10) vs Erlang e^(−t/5)(1+t/5) — 후자가 빨리 소멸"),
        ("실측", "S=20h: 0.908 vs 0.865, S=40h: 0.997 vs 0.982"),
        ("17장 Q1 회수", "S=40h 차이 0.015 < S=20h 차이 0.044 — 둘 다 1에 가까워 차이 소멸"),
    ], size=13.5, gap=11)
    rect(s, 7.2, 2.0, 5.6, 2.6, fill=GTINT, round_=0.06)
    tx(s, 7.5, 2.25, 5.1, 0.4, "신뢰의 언어", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.5, 2.7, 5.1, 1.7,
       "'평균의 두 배 안에 90%'와 '86%' — SLA 보증 설계에서는\n"
       "이 몇 %가 계약 위반율이 됩니다.\n"
       "넉넉한 기한에서는 집중된 분포(Erlang)가\n곧 신뢰성입니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.5, 12.2, 0.8,
       "한 문장 — 넉넉한 기한에서 유리한 것은 '평균이 빨라서'가 아니라 '나쁜 경우가 덜 나쁘서'입니다.",
       size=14, bold=True, color=INK)
    note(s, "36장과 대칭 구조의 한 문장. e^(-2)=0.135(11회차 등장) 대비 e^(-4)·5=0.0916 — 지수 꼬리의 무거움 수치화.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "F", "둘 다 1에 도달합니다", "최종 완료확률은 분포와 무관")
    rows = [
        ["질문", "답", "근거"],
        ["F(∞) 지수", "1", "흡수 Done — 언젠가 완료"],
        ["F(∞) Erlang", "1", "마찬가지"],
        ["그럼 차이는?", "중간 구간에서만 존재", "t*≈12.5h 전후로만 의미"],
        ["S=40h에서", "0.982 vs 0.997 — 모두 '거의 1'", "차이 0.015로 축소"],
    ]
    tbl(s, 0.55, 2.0, 7.9, rows, col_w=[1.7,3.0,3.2], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 8.7, 2.0, 4.1, 3.4, fill=ATINT, round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "교훈", size=13.5, bold=True, color=AMBER)
    tx(s, 8.95, 2.7, 3.65, 2.5,
       "분포의 차이는 '영원한 우열'이\n아니라 '어느 시점에서 얼마나'의\n질문입니다.\n\n"
       "그래서 비교는 항상 시점을\n동반합니다 — 오늘의\n표마다 S가 붙은 이유.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.15, 7.9, 0.8,
       "평균(둘 다 10h)과 극한(둘 다 1)이 같아도 그 사이의 모양이 다릅니다 —\n'요약 두 개가 같아도 시스템은 다를 수 있다'는 오늘의 종합 문장.",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "'같은 평균 + 같은 극한 + 다른 중간' — 요약 숫자의 한계를 삼중으로 보여주는 정리 장.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "F", "분포 모양 — 밀도로 보기", "감소하는 종봉 vs 봉우리 하나")
    chip(s, 0.55, 1.62, "모식도")
    x0, y0 = 0.9, 2.2
    # 개념 밀도 스케치 2개
    for k, (lab, kind) in enumerate([("지수(10h) — 시작이 최고점", "exp"), ("Erlang-2 — 봉우리가 평균 근처", "erl")]):
        bx, by = 0.9, 2.4 + k*1.9
        line(s, bx, by+1.2, bx+5.4, by+1.2, color=LINE, w=1.2)
        if kind == "exp":
            pts = [(0.0, 1.0), (0.1, 0.82), (0.25, 0.62), (0.45, 0.42), (0.7, 0.25), (1.0, 0.13)]
        else:
            pts = [(0.0, 0.02), (0.15, 0.35), (0.35, 0.95), (0.5, 1.0), (0.7, 0.6), (1.0, 0.2)]
        for (u1, v1), (u2, v2) in zip(pts, pts[1:]):
            line(s, bx+u1*5.4, by+1.2-v1*1.1, bx+u2*5.4, by+1.2-v2*1.1,
                 color=PRIMARY if kind == "exp" else ACCENT, w=2.4)
        tx(s, bx+5.55, by+0.35, 1.55, 0.6, lab, size=10.5, color=MUTED, leading=1.2)
    tx(s, 0.55, 6.15, 7.0, 0.4, "밀도 f(t) 개념 스케치(값 아님) — 33장 CDF의 기울기로도 같은 모양이 보입니다",
       size=10.5, color=MUTED)
    bullets(s, 8.0, 2.3, 4.8, 3.4, [
        ("지수", "f(0)가 최고 — '지금 막 끝날' 확률이 가장 크고 계속 감소"),
        ("Erlang-2", "봉우리가 중간(≈7h) — 앞 단계가 있어야 뒤가 끝나므로"),
        ("CV와 연결", "봉우리가 좁고 높을수록 CV 작음 — 7장 표의 그림 버전"),
        ("해석 주의", "빨리 끝남의 '확률 밀도'가 높은 것과 '누적'이 높은 것은 다름"),
    ], size=12.5, gap=10)
    note(s, "밀도 스케치는 개념 도형(실측 아님 명시). '밀도 vs 누적' 혼동이 36장(t=5h 지수 우세)의 숨은 원인이기도 함.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "F", "기준값 대조표 — 총정리", "오늘 결과 검증, 유도 vs 실행")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값(손계산)", "실제 실행값(Mercury)", "절대 오차"],
        ["지수 F(5h)", "1−e^(−0.5) = 0.393469", "0.393469", "< 1×10⁻⁹"],
        ["Erlang F(10h)", "1−3e^(−2) = 0.593994", "0.593994", "< 1×10⁻⁹"],
        ["지수 F(20h)", "1−e^(−2) = 0.864665", "0.864665", "< 1×10⁻⁹"],
        ["Erlang F(20h)", "1−5e^(−4) = 0.908422", "0.908422", "< 1×10⁻⁹"],
        ["교차점 t*", "u≈1.256 → t≈12.56h", "12h<지수·13h<Erlang 실측 사이", "일치(부호)"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.1,3.4,4.0,1.6], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.25, 12.2, 0.9,
       "8개 완료확률 전부가 손계산과 소수 6자리 일치 — Erlang-2 공식의 적용과 두 모델 구현이 함께 검증되었습니다.\n"
       "교차점은 부호 관찰(12h 지수 우세·13h Erlang 우세)으로 위치 확인 — 계산 근거는 34장.",
       size=13, color=MUTED, leading=1.35)
    note(s, "과제 보고서 양식. '부호 관찰'도 검증의 한 형태임을 명시 — 정밀 계산과 관찰의 역할 구분.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "F", "전환 — SLA 회의로", "기한을 정하는 사람이 답을 정합니다")
    tx(s, 0.55, 1.9, 12.2, 0.8,
       "여기까지가 모델의 이야기입니다. 이제 두 문장을 비교해 봅시다 —\n"
       "“SLA: 10시간 안에 수리 완료”와 “SLA: 20시간 안에 수리 완료”.",
       size=15.5, bold=True, color=INK, leading=1.35)
    stat(s, 1.0, 3.4, 5.2, "0.632 > 0.594", "S=10h — 지수 수리가 우세", color=PRIMARY, size=27, lsize=13)
    stat(s, 7.2, 3.4, 5.2, "0.908 > 0.865", "S=20h — Erlang 수리가 우세", color=ACCENT, size=27, lsize=13)
    tx(s, 0.55, 5.6, 12.2, 0.8,
       "같은 두 모델, 다른 결론 — 기준(S)을 쓰는 사람이 누구인지가 비교 실험의 다음 질문입니다.",
       size=13.5, color=MUTED)
    note(s, "F 섹션의 다리 장. 42장(비교)과 같은 숫자를 크게 미리 보여 긴장을 만드는 구성.")

# ---------- G. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "G", "SLA 관점 — 기한이 답을 정한다", "오늘 비교 실험의 결론")
    rows = [
        ["SLA 기한", "지수(10h)", "Erlang-2(5+5)", "선택", "근거"],
        ["S = 5h", "0.393469", "0.264241", "지수", "최소 비용 — 8장"],
        ["S = 10h", "0.632121", "0.593994", "지수(근소)", "아직 교차 전"],
        ["S = 20h", "0.864665", "0.908422", "Erlang", "꼬리 가벼움 — 9장"],
        ["S = 40h", "0.981684", "0.996981", "Erlang(차이 축소)", "둘 다 1 근처 — 38장"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.3,1.7,2.0,2.0,5.2], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.85, 12.2, 0.5,
       "기한 설계에 따라 답이 달라집니다 — '더 좋은 수리'라는 질문은 기한을 적는 순간 완성됩니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.45, 12.2, 0.9,
       "실무 문장 — “우리 SLA가 12h 근처라면 두 설계는 사실상 동급이고, 기한을 20h로 못박는다면 2단계 수리가\n"
       "계약 준수율을 몇 % 올립니다.” 모델 없이는 나올 수 없는 문장입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "F(S) 프레임의 완성 장. '12h 근처 동급'은 34장 판독의 실무 번역 — 민감 구간의 의사결정 뉘앙스.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "G", "무기억 가정 회수 — 2회차의 약속", "실제 수리데이터는 CV가 작습니다")
    rect(s, 0.55, 1.9, 6.0, 2.5, fill=TINT, round_=0.06)
    tx(s, 0.85, 2.12, 5.5, 0.4, "2회차의 약속", size=14.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.6, 5.5, 1.7,
       "“이 가정이 깨지는 경우(실제 수리시간 분포)는\n위상형 분포에서 다룹니다” — 2회차 8장.\n"
       "오늘이 그 약속의 이행입니다 —\n"
       "지수 무기억 가정 = CV=1 가정이었습니다.",
       size=13, color=TEXT, leading=1.4)
    rect(s, 6.85, 1.9, 5.95, 2.5, fill=GTINT, round_=0.06)
    tx(s, 7.15, 2.12, 5.4, 0.4, "연구 노트의 관찰 (RESULTS.md)", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.15, 2.6, 5.4, 1.7,
       "실측 복구시간 데이터(이 패키지 연구 사례)는\n평균 대비 std가 작습니다 — 예: 평균 0.295·std 0.050,\n"
       "평균 0.290·std 0.024 (CV≈0.08~0.17).\n"
       "실제 수리는 '지수'보다 'Erlang 쪽'에 가깝습니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.75, 12.2, 0.5,
       "모델링 교훈 — '지수가 디폴트'가 아니라 '데이터의 CV를 보고 고르는 것'이 정석입니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "점검 절차가 정해진 실제 수리(진단→교체→재기동 검사)는 단계적으로 진행되므로 변동이 작을 수밖에 없습니다 —\n"
       "오늘의 Mid 한 칸이 그런 실무 구조의 최소 모형입니다.",
       size=13, color=MUTED, leading=1.35)
    footer(s, "RESULTS.md(src/srn_model/mercury) — 실측 캠페인의 복구시간 평균·std 표에서 CV 계산")
    note(s, "연구 노트 값은 예시 두 셀만 인용(전체 표는 노트 참조 안내). '실측 CV<<1 → 지수 가정은 보수적'이라는 방향 감각.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "G", "Erlang-k 일반화", "단계를 늘릴수록 결정론에 가까워집니다")
    rows = [
        ["k (단계)", "단계 delay", "σ (h)", "CV = 1/√k", "느낌"],
        ["1 (지수)", "10 h", "10.00", "1.000", "매우 변덕"],
        ["2 (오늘)", "5 h", "7.07", "0.707", "덜 변덕"],
        ["4", "2.5 h", "5.00", "0.500", "제법 규칙적"],
        ["9", "1.11 h", "3.33", "0.333", "거의 규칙"],
        ["∞", "→0", "→0", "→0", "정확히 10h(상수)"],
    ]
    tbl(s, 0.55, 2.0, 7.9, rows, col_w=[1.4,1.5,1.2,1.6,2.2], size=12.5, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.2, 7.9, 0.9,
       "평균은 k에 무관하게 10h — 단계를 나누는 것은 '평균을 바꾸지 않고 변동만 줄이는' 다이얼입니다.\n"
       "k→∞의 극한은 '항상 정확히 10h 걸리는 수리' — 예정 작업에 가까운 이상화입니다.",
       size=13, color=MUTED, leading=1.35)
    rect(s, 8.7, 2.0, 4.1, 3.6, fill=ATINT, round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "과제 예고", size=13.5, bold=True, color=AMBER)
    tx(s, 8.95, 2.7, 3.65, 2.7,
       "k=4 모델(2.5h×4)을 만들어\nF(10h)·F(20h)를 예측·실행.\n\n"
       "힌트 — CV 0.5: 오늘 Erlang-2보다\n봉우리가 더 좁아집니다.\n교차점은 어디로 갈까요?",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "각 단계가 지수이므로 CTMC 상태만 k+1개로 늘어날 뿐 — 수치해석 그대로 가능(46장)")
    note(s, "k=4 예상 답(강사용): F(10h)=1−e^(−4)(1+4+8+10.667)=0.566530, F(20h)=1−e^(−8)(1+8+32+85.33)=0.957617. 교차점은 지수·erl2보다... k가 크면 초반 더 불리·후반 더 유리 → 교차점이 오늘보다 살짝 뒤로.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "G", "모델링 선택 — 실무", "데이터가 분포를 정합니다")
    rows = [
        ["질문", "답하는 도구"],
        ["평균은?", "표본 평균 — 오늘 두 모델 모두 10h"],
        ["변동은?", "std·CV 계산 — 지수(CV≈1)인가 아닌가"],
        ["모양은?", "히스토그램 — 봉우리·꼬리·최소시간 관찰"],
        ["모델은?", "CV≈1 → 지수 1단계 / CV<1 → Erlang-k (k≈1/CV²)"],
    ]
    tbl(s, 0.55, 2.0, 7.9, rows, col_w=[1.5,6.4], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.85, 7.9, 0.5, "k≈1/CV² — CV 0.5 데이터면 k≈4단계에서 시작해 보는 규칙.",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 5.45, 7.9, 0.9,
       "주의 — 실측 분포가 다봉(사람·절차 차이)이면 단순 Erlang보다 혼합·Coxian이 맞습니다.\n"
       "모델은 데이터를 요약하되 데이터를 대체하지 않습니다 — 43장 실측 관점과 같은 결론.",
       size=13, color=MUTED, leading=1.35)
    rect(s, 8.7, 2.0, 4.1, 3.6, fill=TINT, round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "Mercury 입력", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.95, 2.7, 3.65, 2.7,
       "위상형도 결국 '지수 timed 전이의\n조합' — 입력 창은 오늘과\n동일합니다(Timed Transition\nProperties의 delay).\n"
       "새 분포 타입을 배우는 것이\n아니라 구조로 만드는 것.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "k≈1/CV²은 실무 휴리스틱(모멘트 매칭의 근사)임을 밝히기. '입력 창은 그대로'가 Mercury 관점의 핵심 위로.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "12·13회차와의 연결", "오늘은 왜 수치해석으로 끝났나")
    rows = [
        ["항목", "12회차", "13회차", "14회차(오늘)"],
        ["주제", "과도 MC + CI", "정상상태 sim + 워밍업", "분포 형상 비교"],
        ["계산", "Python MC", "stationarySimulation", "transientAnalysis(수치해석)"],
        ["불확실성", "CI·√N", "종료조건·재실행", "없음 — 결정론"],
        ["새 재료", "지수 표본", "시간 비율", "Mid(위상형 구조)"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.3,3.2,3.4,4.3], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.9, 12.2, 0.5,
       "Erlang도 지수 단계의 조합이라 CTMC를 벗어나지 않습니다 — 그래서 수치해석으로 정확히 풀립니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.5, 12.2, 0.9,
       "시뮬레이션이 필요해지는 순간 — 상태가 폭발하거나(13회차 44장), 단계가 비지수이거나, 정책이\n"
       "기록 의존적일 때입니다. '위상형=CTMC 안'과 '시뮬레이션=CTMC 밖'의 경계를 오늘 처음 그렸습니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "시뮬레이션 2부작(12·13) 후 수치해석 회귀 — '도구 선택'이 회차 설계에도 적용됨을 보여주는 메타 정리.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "정리 — 오늘의 골격", "같은 평균 → 다른 분포 → 기한별 우열")
    steps = [("설계", "평균 10h 유지\n1단계 vs 2단계"),
             ("검산", "CDF 두 식\n8값 6자리 일치"),
             ("관찰", "부호 반전\nt*≈12.5h"),
             ("번역", "F(S)로 질문\nSLA 기한이 답 결정")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.75, 12.2, 0.5, "한 줄 — 평균이 같아도 분포가 다르면, 기한에 따라 우열이 바뀝니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "보고서 관례 — 두 분포 비교에는 ①평균 ②CV ③교차점 ④기한별 우열 표 넷을 남깁니다.\n"
       "이 넷이 '평균만으로 요약할 수 없다'는 주장의 증거 목록입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "골격 카드=48장 요약표와 대응. 증거 목록 4개는 과제 채점 기준과도 직결.")

# ---------- H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "H", "완성 모델·기록 요약", "다음 회차에 이어질 개념들")
    rows = [
        ["구성", "이름", "설정", "비고"],
        ["모델", "exp_repair.mry", "Down→R(10h)→Done", "지수 1단계"],
        ["모델", "erlang2_repair.mry", "Down→S1(5)→Mid→S2(5)→Done", "Erlang-2"],
        ["지표", "cdf", "P{#Done=1}", "완료 CDF, 시점 5·10·20·40h"],
        ["핵심 결과", "0.632/0.594, 0.865/0.908", "S=10h 지수·S=20h Erlang", "교차 t*≈12.5h"],
        ["검산", "8값 6자리 일치", "CDF 두 식(13·14장)", "40장 대조표"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.3,2.6,3.2,2.1], size=11.5, row_h=0.56, bold_col0=True)
    pn_model(s, 8.95, 2.0, 3.9, 2.4,
             places=[("Down", 0.05, 0.5, 1), ("Mid", 0.5, 0.5, 0), ("Done", 0.95, 0.5, 0)],
             transitions=[("S1", 0.27, 0.5, "timed", None), ("S2", 0.73, 0.5, "timed", None)],
             arcs=[("Down", "S1", "io", None), ("S1", "Mid", "io", None),
                   ("Mid", "S2", "io", None), ("S2", "Done", "io", None)],
             place_d=0.42, size=9)
    rect(s, 8.9, 4.6, 3.95, 1.9, fill=TINT, round_=0.05)
    tx(s, 9.15, 4.8, 3.5, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.15, 5.22, 3.5, 1.2,
       "models/ exp_repair·erlang2_repair.mry\nresults/ *_stdout.txt · execution.json",
       size=10.5, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 5.85, 8.15, 0.8,
       "다음 15회차 예고 — 유한 용량 대기열(M/M/1/1→M/M/1/2). 도착·서비스·손실을 만들고,\n"
       "오늘 배운 '기한'이 아니라 '용량'을 정하는 설계 질문이 등장합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표=과제 '실행 기록' 양식. 15회차는 inhibitor·guard가 돌아오는 조작 회차 — 미리 예고.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "14회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "S=5h에서 지수가 이기는\n이유를 한 문장으로?",
         "Erlang은 두 단계를 다 거쳐야 해서 아주 빠른\n완료가 어렵다 — 최소 비용이 두 배 (8·36장)."),
        ("Q2", "CV가 0.5인 수리시간을\nErlang-k로 나타내면 k는?",
         "CV=1/√k → k=4. 단계 delay는 10/4=2.5h,\n평균은 그대로 10h (44장)."),
        ("Q3", "SLA 기한을 S=15h로 정하면\n어느 수리를 택할까?",
         "Erlang — 0.800852 vs 0.776870(손계산).\n교차점(12.5h)보다 길므로 (34·42장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "과제 — ① k=4(2.5h×4) 모델을 만들어 F(10h)·F(20h) 예측·실행  ② 교차점이 오늘보다 어디로 가는지 관찰  ③ 보고서에 평균·CV·교차점·기한별 우열 넷 기록",
       size=11.5, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q3 손계산: 지수 1−e^(−1.5)=0.776870, Erlang 1−4e^(−3)=0.800852. 과제 ① 예상값은 44장 note 참조(0.566530/0.957617).")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 15회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 11.4, 1.0, "다음 주제 — 유한 용량 대기열",
       size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.8, 0.9,
       "M/M/1/1을 손으로 풀고 M/M/1/2를 만듭니다. 도착·서비스 전이, 만원일 때의 손실, 용량 설계 —\n"
       "3회차의 inhibitor·4회차의 자원 개념이 돌아와 만나는 회차입니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "준비물: 오늘 erlang2_repair.mry 열어보기 + 3회차 inhibitor 복습. 15회차 모델 mm11·mm12가 패키지에 이미 있음을 언급.")
