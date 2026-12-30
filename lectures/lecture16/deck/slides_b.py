# -*- coding: utf-8 -*-
"""16회차 슬라이드 26–50번 — 민감도와 오류 진단."""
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
MM11, MM12, MM13, S05, BROKEN = SA.MM11, SA.MM12, SA.MM13, SA.S05, SA.BROKEN
GREEN_D = RGBColor(0x14, 0x6A, 0x3A)
RED = RGBColor(0xA6, 0x33, 0x2B)

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "Experiment — 파라미터 스윕", "GUI에서 K를 1→3으로 한 번에 돌립니다 (강사 시연)")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig91_stationary_experiment.png", 0.7, 2.0, 4.4, 3.2)
    tx(s, 0.7, 5.3, 4.4, 0.3, "SPN Experiment 대화상자 (매뉴얼 Figure 91)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드 (Figure 91)", "시연 값", "뜻"],
        ["Parameter", "K (definition)", "값을 바꿀 변수 — 용량"],
        ["Minimum / Maximum", "1 / 3", "K=1, 2, 3 차례로"],
        ["Type / Interval", "Linear / 1", "등간격, 스텝 1"],
        ["Metric", "full (P{#buffer=K})", "평가할 지표 — 만원"],
    ]
    tbl(s, 5.55, 2.05, 7.3, rows, col_w=[2.3,2.3,3.1], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 5.55, 5.25, 7.25, 1.1,
       "실행 — Stationary Analysis 창(7회차)에서 Experiment 체크 → Run. 결과 표와 그래프가 함께 나옵니다.\n"
       "우리의 CLI 세 파일(mm11·mm12·mm13)은 이 스윕의 K=1, 2, 3에 1:1 대응 — 기록은 CLI로 남깁니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "시연 안내 — 화면은 매뉴얼 예시. 9회차 38장과 같은 창, 오늘은 파라미터가 K")
    note(s, "Experiment는 GUI 전용 — '실험값 재현 기록'은 여전히 .mry+stdout 다섯 쌍. 이 분업을 계속 유지.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "감도를 숫자로 — 미리 계산", "Δ지표/Δ파라미터를 손으로 잡아 둡니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["구간", "Δ만원", "Δ파라미터", "감도(Δ만원/단위)"],
        ["k 1→2", "−0.182149", "+1 자리", "−0.182 /자리"],
        ["k 2→3", "−0.088853", "+1 자리", "−0.089 /자리"],
        ["μ 1→2 (k=2)", "−0.159731", "+1 h⁻¹ (×2)", "−0.160 /h⁻¹"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.6,1.9,2.6,3.0], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.55, 12.0, 1.7, [
        ("k의 감쇠", "첫 자리 −0.182, 둘째 자리 −0.089 — 자리 하나의 효과는 대략 절반씩 줄어듭니다"),
        ("μ의 효과", "×2에 −0.160 — '자리 둘'보다 큽니다. 하지만 μ×2는 점원·장비 증설, k+1은 좌석 하나"),
        ("감도≠결론", "감도는 '어디가 크게 움직이나'의 답 — '무엇을 할까'는 비용과 함께 37장에서"),
    ], size=13, gap=8)
    footer(s, "감도 값은 12·13장 기준값의 차 — 실측 확정은 33·36장 이후")
    note(s, "등비 감쇠(≈ρ배)를 k열에서 구두로 — 정확히는 ρ²배. μ 감도의 '단위'가 애매하면 ×2 기준으로 말하기.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "Token Game — 진단의 눈", "활성이 '안 보이는' 전이를 찾습니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig98_token_game_on.png", 0.6, 2.05, 7.2, 4.1)
    tx(s, 0.6, 6.25, 7.2, 0.3, "Token Game On (매뉴얼 Figure 98) — 활성 전이만 초록",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["확인 대상", "정상 mm12", "broken(free=0)"],
        ["generate 발화 후", "enter 초록", "loss만 초록"],
        ["enter", "초록 (free≥1)", "회색 — 영구 비활성"],
        ["buffer로 가는 길", "열려 있음", "막힘 — 토큰이 못 감"],
    ]
    tbl(s, 8.1, 2.15, 4.75, rows, col_w=[1.7,1.5,1.55], size=11, row_h=0.62, bold_col0=True)
    tx(s, 8.1, 5.0, 4.75, 1.3,
       "Token Game의 진단 용법 — '발화가 안 되는 전이를\n눈으로 찾는' 것입니다(1회차 43장 원칙의\n역방향 사용). 그림은 매뉴얼 예시 net,\n판정 표는 우리 모델 기준입니다.",
       size=11.5, color=MUTED, leading=1.35)
    note(s, "'초록이어야 할 것이 회색' = 활성 조건 깨짐. 입력 place를 따라가면 free=0에 도달 — 42장 실연의 뼈대.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "속성 확인 — free의 marking", "원인은 가장 평범한 입력 칸에")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig49_place_props.png", 0.7, 2.05, 5.4, 3.7)
    tx(s, 0.7, 5.9, 5.4, 0.3, "Place Properties (매뉴얼 Figure 49) — Marking 칸이 진단 대상",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["확인 순서", "보는 곳", "broken에서의 값"],
        ["① buffer", "Marking", "0 (정상)"],
        ["② free", "Marking", "0 — 여기가 범인"],
        ["③ generated", "Marking", "0 (정상)"],
        ["④ arc", "입력·억제 방향", "정상 (15회차와 동일)"],
    ]
    tbl(s, 6.6, 2.15, 6.25, rows, col_w=[1.5,2.2,2.55], size=12, row_h=0.56, bold_col0=True)
    tx(s, 6.6, 5.15, 6.25, 1.2,
       "초기 marking 점검은 모델 만들기 직후의 습관 — 실행 결과가 이상할 때만\n"
       "돌아오는 사람은 2시간을 잃습니다. 저장 전 10초 짜리 체크리스트입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "진단 4단계(18장)의 '확인' 단계 도구. 모델 트리에서 free 더블클릭 → Marking=0 확인 → 2로 고침 → 재실행.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "run_sample.py — 자동 대조", "다섯 모델, 기준값 다섯 개")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.3, 2.15, [
        [("$ cd lectures/lecture16", "8FA8BC")],
        [("$ python3 run_sample.py", "8FA8BC")],
        [("", "E8EDF2")],
        [("MODELS = [mm11, mm12, mm13, mm12_s05, mm12_broken]", "8FA8BC")],
        [("CHECKS:", "8FA8BC")],
        [(" mm12  만원 0.262295064 / mm13 만원 0.173441697", "E8EDF2")],
        [(" mm12s05 만원 0.102564094 / broken 처리율 0.0", "E8EDF2")],
    ], size=10.5, title="실행기 개요 (run_sample.py 발췌 요약)")
    rows = [
        ["검증 항목", "기준값", "의미"],
        ["mm12 만원", "0.262295064", "기준점 재확인"],
        ["mm13 만원", "0.173441697", "실험 A — 개선"],
        ["mm12s05 만원", "0.102564094", "실험 B — 개선"],
        ["broken busy", "0.0", "오류 — 전부 차단"],
    ]
    tbl(s, 8.1, 2.15, 4.75, rows, col_w=[1.7,1.6,1.6], size=11, row_h=0.52, bold_col0=True)
    rect(s, 0.55, 4.95, 12.25, 1.35, fill=GTINT, round_=0.05)
    tx(s, 0.85, 5.15, 11.7, 1.0,
       "'broken busy = 0.0'도 검증 항목입니다 — 오류 모델까지 기준값으로 못박아 두면, 나중에 우연히 비슷한 결과를 만났을 때\n"
       "실행기가 즉시 알려줍니다. 기대값이 0이라도 대조 대상이 된다는 것이 오늘의 교훈입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "CHECKS의 tol=5e-8 — 16회차 수치들은 direct 오차 1e-8 이내. broken은 tol 없이 정확히 0.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "조작 정리와 전환", "실행 앞 상태 점검")
    rows = [
        ["준비물", "상태", "비고"],
        ["mm13.mry", "완성", "k=3 — 예약 0.173442"],
        ["mm12_s05.mry", "완성", "μ'=2 — 예약 0.102564"],
        ["mm12_broken.mry", "완성", "free=0 — 예약 0,0,0"],
        ["Experiment 시연", "준비", "K 1→3, metric full"],
        ["진단 대본", "18장 표", "증상→가설→확인→교정"],
    ]
    tbl(s, 0.55, 1.95, 8.15, rows, col_w=[2.4,1.5,3.6], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.15, 8.15, 0.8,
       "예측 없이 실행하지 않기 — 세 변형 모두 예약값이 적혀 있습니다.\n이제 숫자로 확인합니다.",
       size=14, bold=True, color=INK, leading=1.3)
    rect(s, 8.95, 2.0, 3.9, 3.5, fill=ATINT, round_=0.05)
    tx(s, 9.2, 2.22, 3.4, 0.4, "읽을 결과 3묶음", size=13.5, bold=True, color=AMBER)
    tx(s, 9.2, 2.68, 3.45, 2.6,
       "① k 스윕 표+차트\n   (mm11·12·13)\n\n"
       "② s05 비교 — 감도 대결\n   (용량 vs 속도)\n\n"
       "③ broken 0,0,0 —\n   증상에서 진단 보고서까지",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "약 100분 경과. 결과 3묶음 구조를 예고하면 E·F섹션이 표 읽기 중심으로 빨라짐.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 결과 — 원본 출력", "다섯 줄, 전부 stdout 그대로")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.0, 7.9, 4.35, [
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
        "RESULT,mm12s05,0,0.10256409378603597,",
        "  0.46153844649034736,0.35897435270431144",
        "EIC",
        "RESULT,mm0,0,0,0,0",
    ], size=10.5, title="results/*_stdout.txt 다섯 파일의 RESULT 행")
    tx(s, 8.75, 2.15, 4.05, 4.2,
       "읽는 순서 —\n\n"
       "•  mm11·mm12 — 15회차 재인용\n"
       "•  mm13 — 실험 A 실측\n"
       "•  mm12s05 — 실험 B 실측\n"
       "•  mm0 — broken, 세 칸 0\n\n"
       "태그가 파일 안 println과\n일치함을 확인하세요.\n"
       "형식은 RESULT,태그,0,full,nq,busy.",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "mm0 줄의 '0,0,0'이 눈에 띄도록 강조 — 다음 세 장은 정상, 그다음 장에서 이 줄을 해부.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "결과 ① — k 스윕", "15회차 예측 0.173442를 실행으로 잠급니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["k", "만원확률(실행값)", "평균 고객(명)", "가동률", "처리율(명/h)"],
        ["1", "0.444444", "0.444444", "0.444444", "0.444444"],
        ["2", "0.262295", "0.852459", "0.590164", "0.590164"],
        ["3", "0.173442", "1.224932", "0.661247", "0.661247"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[0.6,2.4,2.2,1.9,2.2], size=13, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.55, 12.2, 0.5,
       "15회차 18·42장 예측 회수 — k=3 만원 0.173441697, 예약값 0.173442(식의 값 0.173441734)와 소수 6자리까지 일치.",
       size=14.5, bold=True, color=GREEN_D)
    bullets(s, 0.62, 5.25, 12.0, 1.4, [
        ("감쇠 확인", "Δ만원 −0.182 → −0.089 : 자리 하나의 값은 절반 가까이 줄어듭니다"),
        ("처리율 상승", "0.4444 → 0.5902 → 0.6612 : k가 무한히 커도 λ=0.8이 상한(15회차 44장)"),
        ("평균 고객 증가", "0.444 → 0.852 → 1.225 : 편안해질수록 사람이 쌓입니다 — 트레이드오프"),
    ], size=13, gap=8)
    note(s, "처리율 열은 busy×μ 파생 계산(μ=1이라 값이 같음) — 파생 관례 각주. 평균·처리율의 반대 방향이 18회차 선택 문제의 재료.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "k 스윕 — 차트", "만원은 내려가고 처리율은 올라갑니다")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("만원확률 π_k")
    s2 = cd.add_series("처리율 X (명/h)")
    for k, (f, n, b) in ((1, MM11), (2, MM12), (3, MM13)):
        s1.add_data_point(k, f); s2.add_data_point(k, b)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES, Inches(0.55), Inches(1.95),
                            Inches(7.9), Inches(4.55), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 0.7
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2,0xE8,0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "확률 · 처리율"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "용량 k"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series, [PRIMARY, ACCENT], [2.5, 2.5]):
        ser.format.line.color.rgb = c; ser.format.line.width = Pt(wd)
    tx(s, 8.85, 2.2, 3.95, 3.2,
       "읽는 법\n\n"
       "•  파랑 만원 — 가파르게 하락\n"
       "•  초록 처리율 — 완만한 상승,\n    상한 λ=0.8에 접근\n"
       "•  두 곡선의 간격이 좁혀지는\n    속도 = 한계 효과 감쇠\n\n"
       "k를 더 늘려도 초록은 λ에,\n파랑은 0에 붙을 뿐입니다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "데이터 — results/mm11·mm12·mm13_stdout.txt 실측 (처리율 = busy×μ 파생)")
    note(s, "XY_SCATTER_LINES(마커 포함) — k가 범주가 아니라 양이라는 점. 18회차 차트(목표선 추가)의 기본형.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "k 스윕 대조표", "손계산 vs 실행 — 아홉 개 전부 일치")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["k", "만원(기준/실행)", "평균(기준/실행)", "가동(기준/실행)"],
        ["1", "0.444444 / 0.444444", "0.444444 / 0.444444", "0.444444 / 0.444444"],
        ["2", "0.262295 / 0.262295", "0.852459 / 0.852459", "0.590164 / 0.590164"],
        ["3", "0.173442 / 0.173442", "1.224932 / 1.224932", "0.661247 / 0.661247"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[0.6,3.8,3.9,3.9], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.55, 12.2, 0.5,
       "절대 오차 — 전부 3×10⁻⁸ 이내(direct 수치해석 오차). π 공식 하나가 스윕 전체를 검증합니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.2, 12.2, 1.0,
       "이 대조표가 민감도 분석의 신뢰 근거입니다 — 감도(Δ)를 계산하는 두 값이 모두 검증된 값일 때만\n"
       "Δ 이야기(−0.182, −0.089)도 검증된 셈이 됩니다. '결과 하나'가 아니라 '쌍(pair)'을 기록하는 이유입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "k=3의 기준값 1.224932·0.661247는 14장에서 계산해 둔 값 — 예측-실행-대조 사이클이 스윕에서도 완전히 닫힘.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "결과 ② — mm12s05 (μ'=2)", "속도 실험의 실측")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "mm12 (μ=1)", "mm12s05 (μ'=2)", "기준값(13장)"],
        ["만원확률", "0.262295", "0.102564", "0.102564"],
        ["평균 고객(명)", "0.852459", "0.461538", "0.461538"],
        ["가동률", "0.590164", "0.358974", "0.358974"],
        ["처리율(명/h)", "0.590164", "0.717949*", "0.717949"],
    ]
    tbl(s, 0.55, 2.0, 7.9, rows, col_w=[1.9,2.0,2.2,1.8], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.75, 7.9, 0.4, "* 처리율 = μ'×busy = 2×0.35897435270431144 — 파생 계산(stdout에는 busy까지)",
       size=11.5, color=MUTED)
    rect(s, 8.7, 2.0, 4.1, 3.2, fill=GTINT, round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "직관 반전의 확인", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.95, 2.7, 3.65, 2.3,
       "서버가 빨라지자 —\n\n"
       "•  가동률은 오히려 하락\n    (0.590 → 0.359)\n"
       "•  평균 고객도 하락\n    (0.852 → 0.462)\n"
       "•  처리율은 상승\n    (0.590 → 0.718)\n\n"
       "빨리 끝내니 쌓이지 않고,\n쉬는 시간이 늘어도 흐름은 커집니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.35, 12.25, 0.9,
       "ρ'=0.4 검산 — 비율 (1 : 0.4 : 0.16)/1.56의 세 값이 실행값과 6자리 일치. μ 실험도 결국 ρ 실험입니다.",
       size=13.5, bold=True, color=INK)
    note(s, "'busy 하락=나쁜 것?' 오독 방지 — 처리율이 진짜 성과 지표. 15회차 40장 운영 문장 변환을 다시 적용하게 하기.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "감도 대결 — 용량 vs 속도", "같은 출발점에서, 결과는 다릅니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "mm12 (출발)", "A: k=3", "B: μ'=2", "승자"],
        ["만원확률", "0.262295", "0.173442", "0.102564", "B"],
        ["Δ만원", "—", "−0.088853", "−0.159731", "B (≈1.8배)"],
        ["처리율(명/h)", "0.590164", "0.661247", "0.717949", "B"],
        ["평균 고객(명)", "0.852459", "1.224932", "0.461538", "B (쌓이지 않음)"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.0,2.2,2.2,2.2,1.6], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.75, 12.2, 0.5,
       "숫자만 보면 B(서비스 2배)의 완승 — 그러나 비용의 종류가 다릅니다.",
       size=15, bold=True, color=INK)
    bullets(s, 0.62, 5.35, 12.0, 1.4, [
        ("A의 비용", "공간·좌석 — 구조 투자, 한 번 지으면 유지비가 적습니다"),
        ("B의 비용", "인력·장비 — 운영 투자, 매달 나갑니다. μ×2가 항상 가능한 것도 아닙니다"),
        ("정답 없음", "감도는 우선순위의 재료 — 판단은 비용 모델과 함께 17·18회차 과제입니다"),
    ], size=13, gap=8)
    note(s, "'승자' 칸이 유혹적이지만 바로 다음 불릿으로 무너뜨리는 구조. 설계 판단의 정직함을 연습시키는 장.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "민감도 요약 — 한 장 정리", "어떤 손잡이가 얼마나 큰가")
    rows = [
        ["실험", "파라미터 경로", "만원 변화", "감도", "비용 성격"],
        ["A — 용량 k", "분모 항 + ρᵏ (ρ 고정)", "0.2623 → 0.1734", "−0.089/자리 (감쇠)", "공간·구조"],
        ["B — 속도 μ", "ρ = λ/μ 자체 (0.8→0.4)", "0.2623 → 0.1026", "−0.160/h⁻¹ (×2 기준)", "인력·운영"],
        ["λ — 도착", "ρ 증가 방향 (역행)", "(예측 — 18회차)", "만원을 키우는 방향", "수요 관리"],
    ]
    tbl(s, 0.55, 2.05, 12.2, rows, col_w=[1.9,3.1,2.6,2.7,1.9], size=11.5, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 4.85, 12.2, 0.5, "k는 '감쇠하는 손잡이', μ는 '비싼 손잡이', λ는 '못 부리는 손잡이'.",
       size=15, bold=True, color=INK)
    tx(s, 0.55, 5.45, 12.2, 0.9,
       "민감도 분석의 보고 형식 — 어떤 파라미터를 어느 범위에서 어떤 방향으로 움직였는지, 지표가 얼마나\n"
       "반응했는지, 오차는 어느 수준인지(35장 대조)를 한 장에 정리합니다. 과제 보고서의 '민감도' 절이 이 양식입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "λ 행은 계산 없이 방향만 — ρ=1.6 재해석은 18회차 예측 문제로 이관. 감쇠·비용·방향의 3색 요약.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "결과 ③ — broken (mm0)", "조용한 출력, 큰 사망")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.0, 7.9, 1.35, [
        "EIC",
        [("RESULT,mm0,0,0,0,0", "F2A69B")],
    ], size=12, title="results/mm12_broken_stdout.txt — 전체가 두 줄")
    rows = [
        ["지표", "실행값", "정상이었다면(mm12)"],
        ["만원확률", "0", "0.262295"],
        ["평균 고객", "0", "0.852459"],
        ["가동률", "0", "0.590164"],
        ["처리율(파생)", "0", "0.590164"],
    ]
    tbl(s, 0.55, 3.75, 7.9, rows, col_w=[1.9,1.8,3.0], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 6.5, 7.9, 0.45, "경고 없음 — 문법적으로 완벽한 모델이 죽어 있었습니다.",
       size=13.5, bold=True, color=RED)
    rect(s, 8.7, 2.0, 4.1, 4.0, fill=RGBColor(0xF9,0xE9,0xE7), round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "증상 읽기", size=13.5, bold=True, color=RED)
    tx(s, 8.95, 2.7, 3.65, 3.1,
       "•  세 지표 동시 0 — 지표\n    '하나' 틀림이 아님\n"
       "•  만원 0을 '목표 달성'으로\n    오독하면 안 됨\n"
       "•  처리율 0 — 아무도 서비스를\n    받지 못함(사망 판정)\n"
       "•  stderr도 비어 있음\n\n"
       "다음 섹션에서 이 증상을\n해부합니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "run_sample의 'broken busy 0.0' 검증이 통과 = 예상된 오류임이 자동 확인. F섹션(진단 실연)으로 넘기는 다리.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "오류 진단 보고서", "4단계를 표로 채우면 보고서가 됩니다")
    rows = [
        ["단계", "내용(broken 사례)", "근거"],
        ["1. 증상", "세 지표 전부 0, 경고 없음", "stdout(39장)"],
        ["2. 가설", "①식 오류? ②구조? ③초기값? — buffer가 못 쌓이는 경로 추정", "17장 표"],
        ["3. 확인", "Token Game: enter 영구 비활성 → Place 속성: free Marking=0 발견", "28·29장"],
        ["4. 교정", "free=2 복구 → 재실행 → mm12 값(0.262295…) 회복 확인", "mm12.mry"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.3,6.7,4.2], size=12, row_h=0.66, bold_col0=True)
    rect(s, 0.55, 5.55, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.75, 11.7, 0.95,
       "보고서 문장 예 — “가용률 0은 서버 정지가 아니라 입장 경로(enter) 비활성 때문이었다. 원인은 free의 초기 marking\n"
       "누락(0). 2로 복구한 뒤 만원 0.262295로 회복, 원본 mm12와 동일함을 확인했다.” — 증상·원인·근거·재현이 한 문단에 담깁니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "과제 '오류 원인 2개 서술'의 양식 — 오류 하나를 이 표로 쓰면 자격 충분")
    note(s, "4단계 표가 곧 진단 보고서 — 18장 리허설의 실연 완료. 실제 확인 장면은 다음 두 장에서 단계별 재생.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "결과 요약", "오늘 실행으로 확보한 사실")
    rows = [
        ["사실", "근거"],
        ["k 스윕 예측의 실측 확정 — 만원 0.4444/0.2623/0.1734", "33장 (15회차 42장 회수)"],
        ["μ×2의 감도가 k+1보다 크다 — Δ만원 −0.160 vs −0.089", "36·37장"],
        ["속도 개선은 평균 고객도 줄인다 — 0.852→0.462", "36장"],
        ["broken은 0,0,0 — 진단 4단계로 원인 특정(초기값)", "39·40장"],
        ["π 공식이 스윕 전체를 검증 — 오차 <3×10⁻⁸", "35장"],
    ]
    tbl(s, 0.55, 1.95, 8.0, rows, col_w=[5.0,3.0], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.85, 1.95, 3.95, 3.4, fill=TINT, round_=0.05)
    tx(s, 9.1, 2.18, 3.45, 0.4, "다음 질문(17회차)", size=13.5, bold=True, color=PRIMARY)
    tx(s, 9.1, 2.65, 3.5, 2.5,
       "감도·비용 논의를 '설계 질문'으로\n승격시킵니다.\n\n"
       "“수리 인력을 한 명 더 쓰면\n가용도가 얼마나 오르는가?”\n\n"
       "2–9회차 도구 총동원의\n종합 예제 ①이 시작됩니다.",
       size=12.5, color=TEXT, leading=1.45)
    tx(s, 0.55, 5.4, 8.0, 0.8,
       "민감도(감도)와 오류 진단은 모든 설계 보고서의 두 축 — 다음 두 회차는 이 재료로\n설계 질문에 답하는 관점을 연습합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "F섹션(진단 실연 상세)이 아직 남음 — 요약은 결과값 기준, F는 과정 기준으로 역할 분담.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "진단 실연 ① — Token Game 추적", "세 컷으로 보는 사망 경로")
    chip(s, 0.55, 1.62, "모식도")
    states = [("(0,0,0) 초기", 0, 0, 0, "generate 활성 — 도착만 가능"),
              ("(0,0,1) 도착", 0, 0, 1, "loss만 활성 — enter는 free 부족"),
              ("(0,0,0) 되돌림", 0, 0, 0, "도착 소멸 — 무한 반복")]
    for i, (cap, buf, free, gen, desc) in enumerate(states):
        x = 0.55 + i*4.2
        _qnet(s, x+0.25, 2.5, w=3.7, h=1.9, k=free, buf=buf, gen=gen, size=9, place_d=0.5, tok=11)
        tx(s, x+0.25, 4.75, 3.7, 0.3, cap, size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
        tx(s, x+0.25, 5.08, 3.7, 0.55, desc, size=11, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
        if i < 2:
            arrow(s, x+4.0, 3.4, x+4.35, 3.4, color=PRIMARY, w=2.0)
    tx(s, 0.55, 5.75, 12.2, 0.5,
       "buffer로 들어가는 길(enter)이 한 번도 열리지 않습니다 — service도 평생 비활성.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 6.3, 12.2, 0.5,
       "Token Game에서 이 순서를 직접 재현 — '발화 가능한 전이 목록'에 enter가 없는 것을 눈으로 확인합니다(28장).",
       size=12.5, color=MUTED)
    note(s, "3컷 만화가 진단의 핵심 — '왜 buffer가 0인가'에 대한 인과 사슬. Undo 반복으로 몇 번을 돌려도 같음.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "진단 실연 ② — 보존 검사의 한계", "불변량은 이 오류를 못 잡습니다")
    rows = [
        ["검사", "broken에서의 결과", "판정"],
        ["buffer+free = k (=0)", "0+0 = 0 — 성립", "통과(무효)"],
        ["π 합 = 1", "{(0,0,0),(0,0,1)} 확률 합 1", "통과"],
        ["기준값 대조", "만원 0 ≠ 0.262295", "실패 — 유일한 붉은 깃발"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[2.5,3.0,1.8], size=12, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.4, 7.3, 1.5,
       "왜 못 잡나 — 5회차 불변량은 구조(arc 연결)의 법칙입니다. broken은 구조가 정상이고\n"
       "초기값(토큰 수)이 틀렸습니다. k=0인 시스템에서 법칙 'buffer+free=0'은 성립합니다.\n"
       "구조 검사와 초기값 검사는 별개의 체크리스트 항목입니다.",
       size=13, color=TEXT, leading=1.4)
    rect(s, 8.15, 2.0, 4.65, 3.6, fill=TINT, round_=0.05)
    tx(s, 8.4, 2.25, 4.15, 0.4, "검증의 3층 (5회차 회수)", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.4, 2.7, 4.2, 2.7,
       "① 구조 — 불변량·Invariant Analysis\n    (arc가 틀리면 잡힘)\n"
       "② 초기값 — Place 속성 대조\n    (오늘의 broken은 여기)\n"
       "③ 수치 — 기준값 대조·보존 확률 합\n    (값이 틀리면 잡힘)\n\n"
       "오류마다 잡는 층이 다르다 —\n진단은 층을 고르는 일부터.",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "5회차 '불변량만 믿었다가'의 함정 — 오늘 9장 3분류와 합쳐 검증 3층 지도로 정리. 18회차 보고서 체크리스트의 뼈대.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "흔한 실수 카탈로그", "이 수업에서 실제로 만났던 오류들")
    rows = [
        ["실수", "최초 등장", "증상", "잡는 도구"],
        ["delay↔rate 혼동", "2회차 6장", "값이 크게 틀림(100배)", "환산표·기준값"],
        ["단위 혼동(h/초)", "1회차", "시간 척도 전체 어긋남", "단위 명기 규칙"],
        ["자원 반환 arc 누락", "4회차 47장", "특정 marking에서 정지", "Token Game·불변량"],
        ["초기 marking 누락", "오늘 broken", "지표 전부 0", "속성 확인·대조"],
        ["식·토큰 불일치(k)", "15회차 27장", "만원이 아닌 상태를 측정", "metric 식 리뷰"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.5,1.9,3.4,3.0], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.75, 12.2, 0.9,
       "카탈로그의 쓰임 — 내 결과가 이상할 때 이 표의 '증상' 열에서 가장 비슷 것을 찾고, 같은 행의 도구로 확인합니다.\n"
       "본인이 저지른 오류를 이 표에 한 줄 추가하는 것이 과제 ③의 부속 활동입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "4회차 47장(자원 반환) 회수 완료. 학생별 오류 노트를 만들게 하면 복습 효과가 큼 — 18회차 재현 패키지의 예고.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "정리 — 오늘의 두 골격", "스윕과 진단, 두 절차를 손에 넣었습니다")
    rect(s, 0.55, 2.0, 5.95, 3.0, fill=TINT, round_=0.06)
    tx(s, 0.85, 2.22, 5.4, 0.4, "민감도 스윕", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.7, 5.45, 2.1,
       "① 질문을 지표로 번역(k? μ?)\n"
       "② 한 번에 하나만 변경, 나머지 고정\n"
       "③ π 공식으로 예측 먼저\n"
       "④ 실행 — 기록은 .mry+stdout\n"
       "⑤ 감도(Δ지표/Δ파라미터)와 비용으로 읽기",
       size=13, color=TEXT, leading=1.5)
    rect(s, 6.8, 2.0, 5.95, 3.0, fill=RGBColor(0xF9,0xE9,0xE7), round_=0.06)
    tx(s, 7.1, 2.22, 5.4, 0.4, "오류 진단", size=15, bold=True, color=RED)
    tx(s, 7.1, 2.7, 5.45, 2.1,
       "① 증상 — stdout에서 특이점 찾기\n"
       "② 가설 — 오류 3분류에서 후보 고르기\n"
       "③ 확인 — Token Game·속성·불변량\n"
       "④ 교정 — 고치고 재실행해 회복 증명\n"
       "⑤ 기록 — 4단계 표로 보고서화",
       size=13, color=TEXT, leading=1.5)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "두 골격은 표를 채우는 순서까지 정해 줍니다 — 무엇을 적을지 고민할 시간에 실험을 한 번 더 돌리십시오.\n"
       "다음 회차는 이 두 골격을 '설계 질문 하나'에 결합해 사용합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "스윕 5단계·진단 5단계 — 40장 보고서 양식과 대응. 칠판에 두 골격을 나란히 남겨두기.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "확인 문제", "덱 안에 해설이 있습니다")
    qs = [
        ("Q1", "k=4의 만원확률은? (ρ=0.8)",
         "0.4096/3.3616 = 0.121847.\n(1+0.8+0.64+0.512+0.4096=3.3616)\n18회차 mm14 실측 예정."),
        ("Q2", "broken에서 만원확률이 0이었다.\n이것이 '좋은 결과'가 아닌 이유는?",
         "처리율도 0 — 도착 100%가 차단.\n'버릴 일이 없다'가 아니라\n'전부 버렸다' (39장·17장)."),
        ("Q3", "μ를 2배로 한 결과 감소량(−0.160)이\nk+1(−0.089)보다 컸다. 그럼 무조건 μ?",
         "아니다 — 비용의 종류가 다르다\n(운영 vs 구조). 감도는 우선순위의\n재료이지 판결이 아니다(37장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.55 + (i % 3)*4.15
        rect(s, x, 2.0, 3.9, 3.7, fill=TINT if i % 2 == 0 else GTINT, round_=0.06)
        tx(s, x+0.25, 2.25, 1.0, 0.4, no, size=18, bold=True, color=PRIMARY)
        tx(s, x+0.25, 2.75, 3.4, 1.1, q, size=13.5, bold=True, color=INK, leading=1.3)
        tx(s, x+0.25, 4.0, 3.45, 1.55, "해설 — " + a, size=11.5, color=MUTED, leading=1.35)
    tx(s, 0.55, 6.1, 12.2, 0.6,
       "해설 근거 — Q1은 12장 계산법, Q2는 17·39장, Q3은 37장 비용 논의에 있습니다.",
       size=12.5, color=MUTED)
    note(s, "Q1 0.121847이 18회차 표의 네 번째 행 — 시리즈로 이어지는 예측. Q3은 가치 판단 문제라 토론형.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "다음 회차 예고", "종합 예제 ① 공유 수리 — 17회차")
    pn_model(s, 0.7, 2.15, 5.6, 3.2,
             places=[("Up", 0.15, 0.38, 2), ("Down", 0.85, 0.38, 0), ("Repairman", 0.50, 0.90, 1)],
             transitions=[("Fail", 0.35, 0.08, "timed", "Fail"),
                          ("Repair", 0.65, 0.70, "timed", "Repair")],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
                   ("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
                   ("Repairman", "Repair", "io", None), ("Repair", "Repairman", "io", None)],
             place_d=0.6, size=11)
    tx(s, 0.7, 5.7, 5.6, 0.35, "4회차 모델 — 9회차가 비교했고, 오늘은 설계로 완성합니다",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 6.8, 2.2, 6.0, 3.6, [
        ("설계 질문", "“수리 인력을 한 명 더 쓰면 가용도는 얼마나 오르는가?”"),
        ("종합 뼈대", "설계 질문 → 모델·보상 → 독립 검산 → 해석 → 한계의 5단"),
        ("총동원", "marking(4)·불변량(5)·CTMC(6)·π(7)·보상(8)·비교(9) 회차 도구 전부"),
        ("오늘의 연결", "감도(16)와 비용 관점이 판단의 재료가 됩니다"),
    ], size=13.5, gap=11)
    note(s, "17회차부터는 '완성 모델 다루기'가 아니라 '질문에서 보고서까지' — 오늘의 스윕·진단 골격이 곧장 쓰임.")

# ---------- H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "16회차 마무리 — 오늘의 한 줄", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "48 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.4, 11.6, 1.3,
       "“한 번에 하나만 바꾸고 π로 먼저 예측하라 —\n그리고 0이 나오면 기뻐하기 전에 진단하라.”",
       size=24, bold=True, color=WHITE, leading=1.35)
    items = [
        ("k 스윕", "만원 0.4444 / 0.2623 / 0.1734 — 실측 확정"),
        ("μ×2", "만원 0.1026 · 평균 0.4615 — 감도 승자"),
        ("감도 비교", "−0.160/h⁻¹ vs −0.089/자리 — 비용은 다름"),
        ("broken", "0,0,0 → 원인 free=0 → 4단계 보고서"),
        ("도구", "Experiment 스윕 · Token Game 진단 · 자동 대조"),
    ]
    for i, (t, d) in enumerate(items):
        x = 0.9 + (i % 3)*3.95; y = 3.3 + (i//3)*1.6
        rect(s, x, y, 3.65, 1.3, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.22, y+0.18, 3.2, 0.35, t, size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.22, y+0.56, 3.25, 0.65, d, size=10.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.25)
    note(s, "'기뻐하기 전에 진단' — broken의 만원 0 오독 사건이 오늘의 교훈 문장. 17회차 시작 시 다시 읽기.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "16회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "service delay를 0.25로 더 줄이면(μ'=4)\nk=2 만원확률은?",
         "ρ''=0.2, 비율 (1:0.2:0.04)/1.24\n→ 0.04/1.24 = 0.032258.\n13장 관계식의 반복 적용."),
        ("Q2", "불변량 검사가 broken을 못 잡은 이유는?",
         "불변량은 구조(arc)의 법칙 —\nbroken은 구조가 정상이고 초기\nmarking이 틀림(43장, 검증 3층)."),
        ("Q3", "k 스윕에서 평균 고객은 계속 늘고\n만원은 계속 줄었다. 이 관계는?",
         "트레이드오프 — 편안함(재고)과\n차단(손실)의 교환. 이 축을 같이\n보는 것이 18회차 선택의 기초."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.15, q, size=13, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "Q1은 과제 ①과 같은 계산 — delay 0.25 모델을 만들어 실측까지 확인해 보세요.",
       size=12, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q1 정답 0.032258(=1/31). 과제로 실측 대조 가능 — π 공식 신뢰도가 학생 손에서 한 번 더 확인됨.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 17회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 11.0, 1.0, "다음 주제 — 종합 예제 ① 공유 수리",
       size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.5, 0.9,
       "설계 질문 하나를 골라 모델·보상·독립 검산·해석·한계까지 혼자 완주합니다.\n"
       "오늘의 감도와 진단 골격이 그 여정의 지도입니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "다음 회차 준비물: 4회차 shared2 모델 기억 복습 + 9회차 결과(0.9836/0.9917) 다시 보기. 17회차는 질문으로 시작.")
