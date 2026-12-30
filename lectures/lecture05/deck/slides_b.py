# -*- coding: utf-8 -*-
"""5회차 슬라이드 26–50번."""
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

def _shared_net(s, x, y, w, h, up=2, down=0, rm=1, broken=False, labels=True,
                place_d=0.6, size=11):
    arcs = [("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
            ("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
            ("Repairman", "Repair", "io", None)]
    if not broken:
        arcs.append(("Repair", "Repairman", "io", None))
    return pn_model(s, x, y, w, h,
        places=[("Up", 0.15, 0.38, up), ("Down", 0.85, 0.38, down), ("Repairman", 0.50, 0.90, rm)],
        transitions=[("Fail", 0.35, 0.08, "timed", "Fail" if labels else None),
                     ("Repair", 0.65, 0.70, "timed", "Repair" if labels else None)],
        arcs=arcs, place_d=place_d, size=size)

def _res(name):
    out = []
    for ln in open(os.path.join(RUN, "results", name + "_stdout.txt")):
        if ln.startswith("RESULT,"):
            parts = ln.strip().split(",")
            out.append(tuple(float(x) for x in parts[2:]))
    return out

def _raw(name):
    return [ln.rstrip("\n") for ln in open(os.path.join(RUN, "results", name + "_stdout.txt"))
            if ln.startswith("RESULT,")]

def _wrap_res(lines, width=44):
    """stdout RESULT 행을 쉼표 뒤에서 폭 width 이하로 수동 줄바꿈(카드 밖 오버플로 방지)."""
    out = []
    for ln in lines:
        while len(ln) > width:
            cut = ln.rfind(",", 0, width)
            cut = cut + 1 if cut > 0 else width
            out.append(ln[:cut]); ln = ln[cut:]
        out.append(ln)
    return out

# ---------- D. 모델 만들기(계속) ----------
def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "Token Game ① — 오류 재현", "세 번의 발화로 문제의 상태에 도달합니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["순서", "발화", "발화 후 marking", "비고"],
        ["시작", "—", "(2, 0, 1)", "정상과 같은 시작"],
        ["1", "Fail", "(1, 1, 1)", "첫 고장 — 여전히 정상"],
        ["2", "Fail", "(0, 2, 1)", "둘째 고장 — 아직 정상과 같음"],
        ["3", "Repair", "(1, 1, 0)", "인력이 돌아오지 않았다!"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[0.9,1.2,1.9,2.9], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.7, 7.3, 1.2,
       "관찰 포인트 — 3번째 발화에서 Up은 1로 늘었지만 Repairman은 0입니다.\n"
       "정상 모델이었다면 (1,1,1)로 돌아왔을 자리 — 이 한 발화가 두 모델을 갈라놓습니다.",
       size=13, color=TEXT, leading=1.35)
    _shared_net(s, 8.15, 2.05, 4.7, 3.5, up=1, down=1, rm=0, broken=True,
                place_d=0.56, size=10)
    tx(s, 8.15, 5.65, 4.7, 0.4, "(1,1,0) — 장비는 살았는데 수리 인력이 없습니다",
       size=12, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    note(s, "17장 열거 표의 경로를 손으로 밟는 장. '겉보기 정상' 구간(1·2번)이 사고를 숨기는 이유를 체감.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "Token Game ② — 흡수 확인", "(0,2,0)에서는 초록조차 없습니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig98_token_game_on.png", 0.6, 2.05, 7.4, 4.2)
    tx(s, 0.6, 6.32, 7.4, 0.3, "Token Game On (공식 매뉴얼 Figure 98) — 활성 전이가 초록",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["전이", "활성 조건", "(0,2,0)에서", "판정"],
        ["Fail", "#Up ≥ 1", "#Up = 0", "비활성"],
        ["Repair", "#Down≥1 且 #R≥1", "#R = 0", "비활성"],
    ]
    rows[2][2] = "#Down=2, #R=0"
    tbl(s, 8.35, 2.15, 4.5, rows, col_w=[0.9,1.6,1.1,0.9], size=11, row_h=0.6, bold_col0=True)
    tx(s, 8.35, 4.2, 4.5, 2.2,
       "4번째 발화(Fail)로 (0,2,0)에 도달하면\n\n•  캔버스에 초록 전이가 하나도 없음\n•  더블클릭할 것도 없음 — 모델 종료\n\n1회차 28장 예측 문제(빈 marking)의\n실제 사고 버전입니다. Token Game이\n'진짜 검증 도구'였던 순간입니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "'초록 없음' 목격이 오늘의 클라이맥스. 26장 표의 3번 뒤 Fail 한 번 — 네 발화 만에 사망.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "CLI 모델 대조 — 차이는 한 줄", "shared2.mry vs shared2_broken.mry")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 6.15, 2.5, [
        [("# shared2.mry (정상)", "8FA8BC")],
        [(" timedTransition Repair(inputs=[Down,Repairman],", "E8EDF2")],
        [("    outputs=[Up,Repairman], delay=10,", "7FD1A8")],
        [("    serverType=\"InfiniteServer\");", "E8EDF2")],
    ], size=10, title="정상 — 인력을 돌려줌")
    code_block(s, 6.95, 1.95, 5.85, 2.5, [
        [("# shared2_broken.mry (오류)", "8FA8BC")],
        [(" timedTransition Repair(inputs=[Down,Repairman],", "E8EDF2")],
        [("    outputs=[Up], delay=10,", "F2B0A0")],
        [("    serverType=\"InfiniteServer\");", "E8EDF2")],
    ], size=10, title="broken — outputs=[Up] 뿐")
    rows = [
        ["모델", "차이", "지표"],
        ["shared2", "—", "stationary: P{#Up>0}, E{#Up} 외 3개"],
        ["shared2_broken", "outputs=[Up]", "stationary: P{#Up>0}, E{#Up}"],
        ["broken_curve", "outputs=[Up]", "transient: P{#Up>0}, t=50..2000"],
    ]
    tbl(s, 0.55, 4.7, 8.6, rows, col_w=[1.9,1.6,4.4], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 9.35, 4.75, 3.45, 1.6,
       "색으로 표시한 곳이 유일한 차이 —\n쉼표 하나와 이름 하나.\n\n나머지 전 줄이 동일하므로\n비교 실험으로서 공정합니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "GUI에서는 arc 하나, CLI에서는 outputs 목록 한 항목 — 같은 오류의 두 표기. broken_curve는 감쇠 관찰용(33장).")

# ---------- E. 실행과 결과 ----------
def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "E", "CLI 실행 — 세 파일의 대조", "같은 관찰, 다른 모델")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.4, 2.15, [
        [("$ java -jar Mercury6.2.jar -cli shared2.mry", "8FA8BC")],
        [("$ java -jar Mercury6.2.jar -cli shared2_broken.mry", "8FA8BC")],
        [("$ java -jar Mercury6.2.jar -cli broken_curve.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("# 1·2번은 stationary, 3번은 transient 루프(t=50..2000)", "8FA8BC")],
    ], size=10.5, title="실행 명령 3종")
    rows = [
        ["모델", "해석", "지표", "답하는 질문"],
        ["shared2", "stationary", "P{#Up>0}, E{#Up}", "장기 가용도·평균 대수"],
        ["shared2_broken", "stationary", "P{#Up>0}, E{#Up}", "오류 모델의 장기값"],
        ["broken_curve", "transient", "P{#Up>0}", "0으로 가는 과정"],
    ]
    tbl(s, 0.55, 4.35, 7.4, rows, col_w=[1.9,1.4,2.0,2.7], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 8.15, 1.95, 4.65, 4.3,
       "왜 세 파일인가\n\n① 정상 모델의 장기값 — 4회차\n    손계산(π)과 재대조\n② 오류 모델의 장기값 — 19장\n    예측(장기 가용도)의 회수\n③ 오류 모델의 과도 곡선 — '얼마나\n    빨리' 죽는지의 관찰\n\n정상 모델의 과도 곡선은 4회차\n35장에서 이미 봤습니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "E섹션 구조 안내 장. ①·②가 한 표(32장), ③이 곡선(33–35장).")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "E", "실행 결과 ① — 정상 모델", "shared2 stationary · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    r = _res("shared2")[0]
    rows = [
        ["지표", "실측(Mercury 원본)", "6자리", "4회차 기준값"],
        ["P{#Up>0} 가용도", f"{r[1]}", "0.983607", "0.983607 (일치)"],
        ["E{#Up} 평균 작동", f"{r[2]}", "1.803279", "1.803279 (일치)"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[2.0,2.9,1.2,1.9], size=12, row_h=0.56, bold_col0=True)
    code_block(s, 8.7, 1.95, 4.1, 1.7, ["EIC"] + _wrap_res(_raw("shared2"), width=40),
               size=8.5, title="stdout 원본 (실제 출력)")
    tx(s, 8.7, 3.8, 4.1, 0.5, "뒤의 π 3값(p2,p1,p0)도 같은 행에 출력됩니다",
       size=11, color=MUTED)
    tx(s, 0.55, 4.2, 7.9, 1.6,
       "확인 — 4회차 34장 대조표와 동일한 값이 재출력되었습니다. 오늘의 기준선(baseline)입니다.\n"
       "같은 파일, 같은 명령 → 같은 결과. 재현성이 검증 기록의 첫 조건이라는 것을 이 실행이 보여줍니다.\n"
       "(4회차 손계산 π=(0.819672, 0.163934, 0.016393)과 여전히 오차 10⁻⁷ 이하)",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "이 장의 역할 = 비교 기준선 확보. '오늘 처음 보는 값이 아니다'라는 안정감이 다음 장의 충격을 돋보이게 함.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "E", "실행 결과 ② — 오류 모델", "shared2_broken stationary · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "정상 shared2", "오류 broken"],
        ["P{#Up>0} 가용도", "0.9836065496881906", "0"],
        ["E{#Up} 평균 작동", "1.8032786744283493", "0"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[2.0,2.9,1.6], size=12.5, row_h=0.6, bold_col0=True)
    code_block(s, 8.7, 1.95, 4.1, 1.5, ["EIC"] + _raw("shared2_broken"),
               size=9.5, title="stdout 원본 (실제 출력)")
    stat(s, 8.7, 3.7, 4.1, "0 · 0", "장기 가용도·평균 작동 모두 0 — 19장 예측 ②의 답",
         color=AMBER, size=34, lsize=12.5)
    tx(s, 0.55, 4.15, 7.9, 1.9,
       "해석 — broken 모델의 모든 장기 확률이 '한 대 이상 작동' 쪽으로 0입니다. 18장 그래프에서 (0,2,0)이\n"
       "유일한 흡수라면, 아주 오랜 시간 뒤에는 어느 경로로든 결국 거기 도달하기 때문입니다.\n"
       "주의 — 실행 오류 메시지도, 경고도 없었다는 점을 다시 강조합니다. '0'은 정상 출력입니다.\n"
       "19장 예측 ②(0으로 수렴)가 옳았습니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "stationaryAnalysis가 흡수 CTMC에서 흡수 상태의 π=1을 주고, 그 상태의 보상이 0이므로 지표가 0 — 해석 논리는 7회차에 정식화.")

def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "대조 — 같은 질문, 다른 결론", "모델 검증이 없었다면 어땠을까")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["항목", "shared2 (정상)", "shared2_broken", "판정"],
        ["도달 marking", "3종", "6종", "열거(12·17장)"],
        ["흡수 상태", "없음", "(0,2,0)", "열거로 발견"],
        ["P-불변량", "2개", "1개 (#R 소실)", "Structural Analysis(23장)"],
        ["장기 가용도", "0.9836065496881906", "0", "실행(30·31장)"],
        ["평균 작동 대수", "1.8032786744283493", "0", "실행(30·31장)"],
    ]
    tbl(s, 0.55, 2.0, 8.9, rows, col_w=[1.9,2.4,2.1,2.2], size=12, row_h=0.52, bold_col0=True)
    rect(s, 9.65, 2.0, 3.15, 4.2, fill=ATINT, round_=0.05)
    tx(s, 9.9, 2.22, 2.65, 0.4, "발견 순서", size=13, bold=True, color=AMBER)
    tx(s, 9.9, 2.66, 2.7, 3.4,
       "① 불변량 검사에서 #R\n    소실 발견 (구조)\n\n② 열거에서 흡수 발견\n    (연필)\n\n③ 실행에서 0 확인 (해석)\n\n→ 오류는 '실행 전'에\n    잡을 수 있었다!\n\n이 순서가 검증의\n    표준 동선입니다.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.15, 8.9, 1.1,
       "만약 실행 결과만 봤다면 — '가용도 0'이라는 숫자가 나오면 보통 파라미터를 의심합니다(delay 오타?).\n"
       "구조 검증이 있어야 '파라미터가 아니라 구조'라는 진단이 가능합니다. 16회차 오류 진단의 원형입니다.",
       size=12.5, color=MUTED, leading=1.4)
    note(s, "오늘의 종합 대조표. '발견 순서' 박스가 38장 관행의 요약이기도 함 — 중복은 의도된 강조.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "실행 결과 ③ — 감쇠의 과정", "broken_curve · t=50..2000 실측")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["시점 t (h)", "P{#Up>0} 실측(6자리)", "읽는 법"]]
    comments = {50: "초반엔 멀쩡해 보임", 100: "0.81 — 줄기 시작", 200: "절반 아래로", 400: "7%대",
                1000: "0.02%대", 2000: "0 — 사실상 흡수"}
    for t, v in _res("broken_curve"):
        tt = int(t)
        rows.append([f"{tt}", f"{v:.6f}", comments.get(tt, "")])
    tbl(s, 0.55, 1.95, 6.5, rows, col_w=[1.2,2.2,3.1], size=11.5, row_h=0.44, bold_col0=True)
    tx(s, 0.55, 6.45, 6.5, 0.5,
       "t=1000·1500의 원본 표기는 1.9058600000000002E-4, 8.29E-7 — 지수형 그대로입니다.",
       size=11, color=MUTED)
    code_block(s, 7.4, 1.95, 5.4, 3.2,
               [["EIC"] + _raw("broken_curve")][0][:10],
               size=9.5, title="stdout 원본 발췌 (실제 출력)")
    tx(s, 7.4, 5.35, 5.4, 1.0,
       "관찰 시점을 50h 간격이 아니라 50→100→200→400→…처럼\n두 배씩 늘린 이유 — 감쇠가 지수적이라\n선형 간격으로는 끝을 관찰할 수 없기 때문입니다.",
       size=12, color=TEXT, leading=1.35)
    note(s, "곡선은 다음 장. 원본 발췌는 앞 10행(전체 9개 시점 + EIC). 2000h에서 문자 그대로 0이 출력됨을 보여주기.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "감쇠 곡선 — 정상 모델과 나란히", "0.983607의 세계가 0으로 가라앉습니다")
    chip(s, 0.55, 1.62, "실행값")
    chart_data = XyChartData()
    s1 = chart_data.add_series("broken P{#Up>0} (실측)")
    for t, v in _res("broken_curve"):
        s1.add_data_point(t, v)
    s2 = chart_data.add_series("정상 모델의 수렴값 0.983607")
    s2.add_data_point(0, 0.9836065496881906); s2.add_data_point(2000, 0.9836065496881906)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), chart_data)
    ch = gf.chart
    ch.has_title = False
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM
    ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11.5)
    va = ch.value_axis
    va.minimum_scale = 0.0; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2, 0xE8, 0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#Up>0} (가용도)"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h) — 선형축"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series, [AMBER, PRIMARY], [2.5, 1.5]):
        ser.format.line.color.rgb = c
        ser.format.line.width = Pt(wd)
    tx(s, 9.0, 2.2, 3.9, 0.8, "t=100h\n0.812275583", size=22, bold=True, color=AMBER,
       leading=1.05)
    tx(s, 9.0, 3.0, 3.9, 0.55, "아직 81% — 초반엔 정상 모델처럼 보입니다",
       size=12.5, color=MUTED, leading=1.05)
    tx(s, 9.0, 3.9, 3.9, 2.6,
       "읽는 법\n\n•  t=50: 0.956272 — '잘 돌아가네?'\n•  t=200: 0.430430 — 이상함\n•  t=1000: 0.000191 — 소멸 직전\n•  t=2000: 0\n\n짧은 관찰로는 오류를 못 봅니다.\n감쇠 시정수가 길어 '눈속임'이\n오래 지속됩니다.",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "데이터: lectures/lecture05/results/broken_curve_stdout.txt — 9개 시점 Mercury CLI 실측, 축은 log 아닌 선형")
    note(s, "'짧은 시뮬레이션으로는 발견 불가'가 실무 교훈 — 12회차 시뮬레이션 길이 논의와 연결.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "곡선 해석 — 왜 0으로 가는가", "흡수 도달은 '언제'의 문제일 뿐")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("유일한 종착지", "18장 그래프에서 나가는\n화살표 없는 상태는 (0,2,0) 하나"),
        ("도달 확률", "어디서 출발하든 결국 도달\n(유한 상태 + 흡수 도달 가능)"),
        ("그래서 장기값은", "lim P{#Up>0} = 0\n— (0,2,0)에서 #Up = 0"),
        ("곡선의 모양", "1 − (흡수 도달 확률)(t)\n지수적으로 가라앉음"),
    ], gap=1.05)
    rows = [
        ["시점", "실측", "남은 확률의 뜻"],
        ["100 h", "0.812275583", "아직 흡수 전"],
        ["1000 h", "0.000190586", "거의 다 도달"],
        ["2000 h", "0", "출력 정밀도 한계 밖"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[1.2,2.0,2.7], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 6.9, 4.5, 5.95, 1.5, fill=ATINT, round_=0.05)
    tx(s, 7.2, 4.7, 5.4, 0.4, "2회차와 똑같은 원리", size=13.5, bold=True, color=AMBER)
    tx(s, 7.2, 5.12, 5.45, 0.8,
       "2회차 흡수 모델의 P(Down1,t)=(1/3)(1−e^(−0.03t))도 같은 구조 —\n탈출(=흡수 도달) 확률이 시간에 따라 1로 가는 것. 오늘은 그 종착지가 '사고'였을 뿐.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "t=2000에서의 0은 이론적 0이 아니라 '10⁻⁷ 정밀도로 구별 불가' — 3회차 33장과 같은 읽기")
    note(s, "'언제'는 rate가 결정, '결국 0'은 구조가 결정 — rate와 구조의 역할 분리가 이 장의 한 문장.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "검산 — 오늘 실측 전체 대조", "기준값 대조표 (과제 양식)")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["모델", "지표", "기준값", "실측(Mercury)", "판정"],
        ["shared2", "P{#Up>0}", "0.983607 (4회차 π)", "0.9836065496881906", "일치"],
        ["shared2", "E{#Up}", "1.803279 (2π₂+π₁)", "1.8032786744283493", "일치"],
        ["shared2_broken", "P{#Up>0}", "0 (흡수 도달 확률 1)", "0", "일치"],
        ["shared2_broken", "E{#Up}", "0", "0", "일치"],
        ["broken_curve", "t=100 P{#Up>0}", "(곡선)", "0.812275583", "—"],
        ["broken_curve", "t=2000 P{#Up>0}", "→ 0", "0", "일치(한계)"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[2.1,2.0,2.7,3.2,1.3], size=11.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.8, 12.2, 1.1,
       "판정 — 정상 모델은 손계산 π와 오차 10⁻⁷ 이하로 일치, 오류 모델은 열거(17장)가 예측한 대로 0.\n"
       "기준값이 손계산·열거·구조 검사에서 나오고 실행은 그 확인이라는 관계 — 검증의 정상적인 방향입니다.",
       size=12.5, color=MUTED, leading=1.4)
    note(s, "오류 모델의 '기준값 0'은 손계산이 아니라 구조적 논거(흡수)에서 나온 값임을 표가 보여줌.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "교훈 — 돌아가지만 옳하지 않다", "오늘 회차의 한 문장")
    rect(s, 0.55, 1.8, 12.25, 1.9, fill=INK, round_=0.06)
    tx(s, 0.95, 2.15, 11.5, 1.2,
       "“모델은 오류 없이 돌아갑니다. 실행도 성공합니다. 그러나 결론은 완전히 다릅니다 —\n구조를 검증하지 않은 실행은, 아주 그럴듯한 잘못된 숫자를 줍니다.”",
       size=19, bold=True, color=WHITE, leading=1.35)
    cards = [
        ("무엇이 문제였나", "인력 반환 arc 1개 — 코드 한 항목, 마우스 클릭 한 번", TINT, PRIMARY),
        ("왜 발견이 늦나", "오류 메시지가 없음 + 초반 성능이 정상과 같음(34장)", ATINT, AMBER),
        ("어떻게 잉나", "불변량·열거·Token Game — 실행 전 검증 3종", GTINT, GREEN_D),
    ]
    for i, (t, d, tint, c) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 4.05, 3.8, 2.15, fill=tint, round_=0.06)
        tx(s, x+0.25, 4.3, 3.4, 0.4, t, size=15, bold=True, color=c)
        tx(s, x+0.25, 4.8, 3.45, 1.25, d, size=12.5, color=TEXT, leading=1.35)
    note(s, "회차의 핵심 메시지 장. 16회차(오류 진단)와 17회차(종합 설계)가 이 문장을 실무로 반복.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "구조 검증 3단 관행", "앞으로 모든 모델에 적용하는 순서")
    steps = [
        ("① 불변량", "Structural Analysis 실행 전", "자원·장치 수 보존 확인 — 23장", TINT, PRIMARY),
        ("② 열거", "도달 marking 손으로 작성", "예상 밖 상태·흡수 찾기 — 12·17장", GTINT, GREEN_D),
        ("③ Token Game", "위험한 발화 순서 재현", "활성·비활성을 눈으로 — 26·27장", ATINT, AMBER),
    ]
    for i, (t, d, ex, tint, c) in enumerate(steps):
        x = 0.55 + i*4.2
        rect(s, x, 1.95, 3.8, 2.7, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.18, 3.4, 0.45, t, size=16, bold=True, color=c)
        tx(s, x+0.25, 2.75, 3.4, 0.5, d, size=12.5, color=TEXT, leading=1.15)
        tx(s, x+0.25, 3.55, 3.45, 0.9, ex, size=12, color=MUTED, leading=1.3)
        if i < 2:
            arrow(s, x+3.83, 3.3, x+4.18, 3.3, color=MUTED, w=2.2)
    rect(s, 0.55, 4.95, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.15, 11.7, 0.95,
       "순서가 왜 중요한가 — ①은 10초, ②는 종이와 연필, ③은 2분. 반면 오류를 놓쳐 실행·해석을 다시 하면 수십 분이 사라집니다.\n"
       "좋은 검증은 '싸고 빠른 것'부터 — 이 원칙은 16회차 오류 진단과 17회차 종합 설계의 첫 단계로 고정됩니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "32장 '발견 순서'의 절차판. 과제 ①이 이 3단을 오늘 모델에 적용해 보는 것.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "확장 — 열거의 결과가 다음 주 재료가 됩니다", "도달 그래프 = CTMC의 상태공간")
    ctmc_chain(s, 0.7, 2.3, 6.3, 3.0,
               states=[("(2,0,1)", 0.08, 0.5, False, True),
                       ("(1,1,1)", 0.5, 0.5, False, False),
                       ("(0,2,1)", 0.92, 0.5, False, False)],
               arcs=[("(2,0,1)", "(1,1,1)", "0.02", 0.3), ("(1,1,1)", "(2,0,1)", "0.1", -0.3),
                     ("(1,1,1)", "(0,2,1)", "0.01", 0.3), ("(0,2,1)", "(1,1,1)", "0.1", -0.3)],
               d=0.8, size=12)
    tx(s, 0.7, 5.3, 6.3, 0.35, "오늘 열거한 세 상태 + 전이율 = 6회차 CTMC의 전부",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.35, 2.15, 5.45, 3.6, [
        ("6회차 예고", "이 그래프의 화살표 값을 행렬 Q로 옮겨 πQ=0을 풉니다"),
        ("vanishing은 없다", "지금 net에 immediate가 없어 상태 전부가 tangible — 3회차 지식과 연결"),
        ("상태폭발", "장비·자원이 늘면 도달 marking 수는 조합적으로 폭증 — 자동 생성이 필요해짐"),
        ("그래서 오늘", "작은 net에서 손 열거의 감각을 미리 기르는 것"),
    ], size=13, gap=11)
    note(s, "열거의 '다음 용도' 제시 — 회차 연결. 상태폭발 수치 예: 같은 장비 5대는 대수만 세므로 6개지만, 장비를 각각 구별하면 2⁵=32개, 20대면 약 100만 개.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "실행 정리 — 오늘의 실측값 목록", "과제 '실행 기록'의 기준 양식")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["#", "파일", "해석", "출력 요약"],
        ["1", "shared2.mry", "stationary", "0.9836065496881906 · 1.8032786744283493 (π 3값 포함)"],
        ["2", "shared2_broken.mry", "stationary", "0 · 0"],
        ["3", "broken_curve.mry", "transient", "9시점 — 0.956271671 … 1.9058600000000002E-4 … 0"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[0.5,2.6,1.5,7.5], size=11.5, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 4.75, 12.2, 1.2,
       "기록 요령 — 파일명·해석 종류·출력(원본 자릿수)을 한 표로. 여기에 기준값·판정 열을 더하면 36장 대조표가 됩니다.\n"
       "세 실행 모두 lectures/lecture05/results/에 stdout 원본으로 보존되어 있어 언제든 재현할 수 있습니다.",
       size=12.5, color=MUTED, leading=1.4)
    note(s, "실행 기록의 최소 양식 제시 — 재현 가능성(파일·명령·원본)이 검증 기록의 3요소.")

# ---------- F. 비교·확장 ----------
def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "F", "비교 — 정상 vs 오류, 전 지표", "한 줄 요약: 3종 순환 vs 6종 배수구")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["구분", "정상 shared2", "오류 broken"],
        ["구조 차이", "Repair outputs=[Up,Repairman]", "Repair outputs=[Up]"],
        ["도달 marking", "3종 — (2,0,1)(1,1,1)(0,2,1)", "6종 — 여기에 (2,0,0)(1,1,0)(0,2,0)"],
        ["불변량", "#Up+#Down=2, #R=1", "#Up+#Down=2만 (#R 소실)"],
        ["흡수", "없음 — 영구 순환", "(0,2,0) — 장기 가용도 0"],
        ["장기값", "0.983607 · 1.803279", "0 · 0"],
        ["발견 수단", "—", "불변량 → 열거 → Token Game → 실행"],
    ]
    tbl(s, 0.55, 2.0, 8.9, rows, col_w=[1.6,3.4,3.9], size=11.5, row_h=0.54, bold_col0=True)
    rect(s, 9.65, 2.0, 3.15, 4.2, fill=GTINT, round_=0.05)
    tx(s, 9.9, 2.22, 2.65, 0.4, "한 문장 비교", size=13, bold=True, color=GREEN_D)
    tx(s, 9.9, 2.7, 2.7, 3.3,
       "'장비 불변량은\n살아 있지만\n인력 불변량이\n죽었다.'\n\n→ 상태가 늘고\n→ 흡수가 생기고\n→ 가용도 0.\n\n불변량 하나의\n생사가 결론 전체를\n결정했습니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "F섹션 첫 장 — 32장 대조표의 구조 중심 재해석. '불변량의 생사' 프레임이 오늘의 분석 도구.")

def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "무엇이 오류였나 — arc 1개의 무게", "두 그림을 겹쳐 보면")
    chip(s, 0.55, 1.62, "모식도")
    _shared_net(s, 0.6, 2.15, 5.9, 3.7, broken=False, labels=False, place_d=0.6, size=10)
    tx(s, 0.6, 5.85, 5.9, 0.35, "정상 — Repair→Repairman 반환 arc 있음",
       size=12, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    _shared_net(s, 6.9, 2.15, 5.9, 3.7, broken=True, labels=False, place_d=0.6, size=10)
    tx(s, 6.9, 5.85, 5.9, 0.35, "오류 — 반환 arc 없음 (Repairman→Repair만 남음)",
       size=12, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 6.3, 12.2, 0.5,
       "GUI로는 클릭 한 번, .mry로는 outputs=[Up,Repairman]에서 ,Repairman 한 단어 — 이 차이가 0.983607과 0을 가릅니다.",
       size=13.5, bold=True, color=INK)
    note(s, "양쪽 그림 배치는 계획서 화면 규칙(같은 비율·같은 표시) — 시각 diff. 28장 코드 diff와 한 쌍.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "예측 문제 — 수리가 빨라지면?", "오류 모델을 '고친 척' 개선해 봅시다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. broken 모델에서 Repair delay를 10h → 1h로 10배 빠르게 하면(인력은 여전히 반환 없음)\n장기 가용도는? ① 여전히 0  ② 0 근처지만 0은 아님  ③ 상당히 회복",
       size=19, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.85, 12.2, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.07, 11.6, 0.95,
       "힌트 — 인력이 사라지는 '사건' 자체가 사라졌나요, 아니면 늦어졌나요?\n35장의 논리(흡수 도달은 시간 문제일 뿐)를 그대로 적용해 보세요.",
       size=14, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.6, 12.2, 0.8,
       "정답은 다음 장 — '빠른 수리'와 '올바른 구조'가 다르다는 것이 오늘의 마지막 교훈입니다.",
       size=13.5, color=MUTED)
    note(s, "정답 ① 여전히 0 — Repair마다 인력 소진은 그대로, 흡수 도달 확률은 1. 감쇠 시정수만 짧아짐.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "예측 회수 — 여전히 0", "rate는 '언제'를 바꾸고 구조는 '어디로'를 바꿉니다")
    chip(s, 0.55, 1.7, "예측")
    rows = [
        ["처방", "바뀌는 것", "장기 가용도"],
        ["Repair delay 10→1", "수리 10배 빠름 — 감쇠만 빨라짐", "여전히 0"],
        ["(참고) 인력 2명", "tokens=1→2 — 소진 시점 이연", "여전히 0 (늦어질 뿐)"],
        ["Repair 출력에 R 추가", "구조 복구 — 불변량 회복", "0.983607로 회복"],
    ]
    tbl(s, 0.55, 2.2, 7.6, rows, col_w=[2.2,3.0,2.0], size=12.5, row_h=0.62, bold_col0=True)
    rect(s, 8.45, 2.2, 4.35, 2.5, fill=GTINT, round_=0.05)
    tx(s, 8.7, 2.42, 3.85, 0.4, "오류 수정의 유일한 길", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.7, 2.88, 3.9, 1.7,
       "파라미터(delay·tokens)는 시간표만\n바꿉니다. 결론을 바꾸는 것은 구조 —\n빠뜨린 arc를 되돌려 넣는 것뿐입니다.\n(4회차 48장 3단계의 ③)",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 4.95, 7.6, 1.4,
       "일반화 — 유한 상태 모델에서 도달 가능한 모든 상태에 흡수 상태로 가는 길이 있으면, 언젠가 흡수될 확률은 1입니다.\n"
       "발화율(λ·μ)은 도달 '시간'의 분포만 바꿉니다. 그래서 16회차 오류 진단은 항상 구조(불변량·열거)부터 봅니다.",
       size=12.5, color=MUTED, leading=1.4)
    note(s, "35장 논리의 예측 적용 — '파라미터 vs 구조' 구분이 이 회차가 주는 가장 실무적인 판별법.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "확장 — 열거가 어려워지는 때", "상태폭발과 검증 관행의 자리")
    rows = [
        ["모델 규모", "도달 marking 수(대략)", "검증 수단"],
        ["오늘 shared2 (2대·1인력)", "3", "손 열거 충분"],
        ["broken", "6", "손 열거 충분"],
        ["같은 장비 5대·인력 2명", "6 (작동 대수 0–5)", "손 열거 충분"],
        ["장비 5대를 각각 구별", "32 (= 2⁵)", "GUI 자동 생성 필요"],
        ["대기열·용량 모델 (15회차)", "수십~수백", "구조 검사(불변량) 중심"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[3.0,2.0,2.6], size=12, row_h=0.48, bold_col0=True)
    tx(s, 0.55, 5.2, 7.6, 1.4,
       "그래도 순서는 같습니다 — ①불변량(자동) ②열거(도구) ③Token Game(표본).\n"
       "손으로 하는 부분만 도구로 대체할 뿐, '실행 전에 구조를 본다'는 관행은 규모와 무관하게 유효합니다.",
       size=12.5, color=MUTED, leading=1.4)
    rect(s, 8.45, 2.0, 4.35, 4.2, fill=TINT, round_=0.05)
    tx(s, 8.7, 2.22, 3.85, 0.4, "Mercury가 주는 자동화", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.7, 2.66, 3.9, 3.3,
       "•  Structural Analysis — 행렬·\n    불변량·siphon/trap 자동 계산\n    (21–23장)\n\n•  해석 실행 시 도달 그래프 자동\n    생성 — CTMC 상태가 됨(6회차)\n\n•  Save to file — 검증 결과의\n    기록·보관",
       size=12, color=TEXT, leading=1.4)
    note(s, "상태폭발 수치는 감잡기용 추정임을 구두로 못 박기. 15회차(대기열)·16회차(진단) 연결.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "F", "정리 — 오늘의 도구와 다음 회차", "열거·불변량이 가는 곳")
    cards = [
        ("오늘", "구조 검증 3종", "불변량·열거·Token Game\n실행 전에 오류를 잡았다", TINT, PRIMARY),
        ("6회차", "SPN → CTMC", "오늘 열거한 상태와\n전이율이 생성행렬 Q가 됩니다", GTINT, GREEN_D),
        ("16회차", "오류 진단", "오늘 관행이 '가드·marking·\narc 오류 추적'의 절차로 완성", ATINT, AMBER),
    ]
    for i, (tag, t, d, tint, c) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 1.9, 3.8, 2.6, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.1, 1.6, 0.35, tag, size=12.5, bold=True, color=c)
        tx(s, x+0.25, 2.5, 3.4, 0.45, t, size=16, bold=True, color=INK)
        tx(s, x+0.25, 3.05, 3.45, 1.3, d, size=12.5, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.8, 12.25, 1.35, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.0, 11.7, 0.95,
       "6회차 미리보기 — 오늘 3개 상태에 전이율(0.02·0.01·0.1)을 얹은 표가 곧 생성행렬 Q입니다.\n"
       "πQ=0을 풀면 4회차의 π=(0.819672, 0.163934, 0.016393)가 손으로 나옵니다 — '정상상태 해석'의 전부입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "다음 회차 예고 — 지금까지 손계산(비율)·실행(값)으로 따로 보던 π가 하나의 선형대수로 합쳐지는 순간.")

# ---------- G. 정리 ----------
def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "완성 산출물·입력값 요약", "오늘의 전부는 표 두 장과 실행 세 건")
    rows = [
        ["산출물", "내용", "위치"],
        ["열거 표 ①", "정상 net 도달 marking 3종 (불변량 2개 만족)", "12–13장"],
        ["열거 표 ②", "broken 도달 marking 6종 + 흡수 (0,2,0)", "17장"],
        ["구조 검증", "Structural Analysis — C 행렬·Invariant 탭", "21–24장"],
        ["발화 재현", "Token Game으로 (1,1,0)·(0,2,0) 도달", "26–27장"],
        ["실행 대조", "0.983607·1.803279 vs 0·0, 감쇠 곡선", "30–36장"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.5,4.6,1.6], size=11.5, row_h=0.56, bold_col0=True)
    ctmc_chain(s, 9.1, 1.95, 3.7, 2.3,
               states=[("(2,0,1)", 0.15, 0.5, False, True), ("(1,1,1)", 0.5, 0.5, False, False),
                       ("(0,2,1)", 0.85, 0.5, False, False)],
               arcs=[("(2,0,1)", "(1,1,1)", "", 0.2), ("(1,1,1)", "(2,0,1)", "", -0.2),
                     ("(1,1,1)", "(0,2,1)", "", 0.2), ("(0,2,1)", "(1,1,1)", "", -0.2)],
               d=0.44, size=9.5)
    rect(s, 9.05, 4.5, 3.8, 2.0, fill=TINT, round_=0.05)
    tx(s, 9.3, 4.7, 3.3, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.3, 5.12, 3.35, 1.3,
       "GUI: shared2.xml (4회차 파일 재사용)\nCLI: lectures/lecture05/\n  models/shared2·shared2_broken·\n  broken_curve.mry\n  results/*_stdout.txt (원본)",
       size=10.5, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 6.15, 8.15, 0.75,
       "다음 6회차 예고 — 열거한 상태에 전이율을 얹어 CTMC를 만들고, πQ=0으로 정상상태를 직접 유도합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "요약의 요약 — '표 두 장(열거)·창 하나(구조 검증)·실행 세 건'. 파일은 4회차와 공유.")

def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "G", "구조 검증 체크리스트", "과제와 이후 회차에서 그대로 씁니다")
    rect(s, 0.55, 1.95, 7.5, 4.4, fill=GTINT, round_=0.05)
    tx(s, 0.85, 2.2, 7.0, 0.4, "실행 전 3단 (38장 관행)", size=14.5, bold=True, color=GREEN_D)
    tx(s, 0.85, 2.7, 7.05, 3.5,
       "[v] ① 불변량 — Structural Analysis의 Invariant 탭에서\n       자원·장치 수 보존 확인 (오늘: 2개)\n\n[v] ② 열거 — 도달 marking을 손으로 작성, 예상 밖의\n       상태·흡수 없는지 확인 (오늘: 3종/6종)\n\n[v] ③ Token Game — 가장 '위험한' 발화 순서를 골라\n       재현 (오늘: Fail·Fail·Repair·Fail)\n\n실행 후 — 기준값 대조(36장)와 원본 기록(40장)으로 마감.",
       size=12.5, color=TEXT, leading=1.5)
    rect(s, 8.35, 1.95, 4.45, 4.4, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 8.6, 2.2, 3.95, 0.4, "오늘 배운 판별법", size=14, bold=True, color=PRIMARY)
    tx(s, 8.6, 2.7, 4.0, 3.5,
       "•  결과가 이상하면 먼저 구조\n    (파라미터가 아니라)\n\n•  불변량이 깨졌다면 arc 누락·\n    방향 오류를 의심\n\n•  흡수가 생겼다면 '설계된 끝'인지\n    '사고'인지 구분 — 열거 표로\n\n•  짧은 실행이 정상처럼 보여도\n    안심 금지 (34장)",
       size=12, color=TEXT, leading=1.5)
    note(s, "과제 ②의 채점 기준이 되는 체크리스트. 16회차에서 같은 표가 재등장함을 예고.")

# ---------- H. 마무리 ----------
def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 49, "H", "확인 문제", "세 개 모두 오늘 덱 안에서 답을 찾을 수 있습니다")
    qs = [
        ("Q1", "정상 shared2에서 marking (1,0,1)에\n도달할 수 있는가?",
         "없다 — #Up+#Down=1로 불변량 위반이며, 열거\n(12장)에도 나오지 않습니다. 장비는 사라지지 않습니다."),
        ("Q2", "broken에서 (2,0,0)에 도달한 뒤,\n가용도가 다시 1이 될 수 있는가?",
         "없다 — (2,0,0)에서 Repair는 비활성(#R=0). 갈 수 있는\n곳은 Fail 방향뿐이고 최종적으로 (0,2,0) 흡수입니다."),
        ("Q3", "Structural Analysis의 결과만으로\n'장기 가용도 0'을 확신할 수 있는가?",
         "거의 — 흡수 존재(열거)와 도달 가능성이면 0이 확실.\n단 '얼마나 빨리'는 rate가 필요하므로 실행(33–35장)으로\n보와합니다."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.55 + i*4.2
        rect(s, x, 1.9, 3.8, 4.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, x+0.25, 2.15, no, fill=PRIMARY, size=14, d=0.5)
        tx(s, x+0.25, 2.85, 3.3, 1.2, q, size=14.5, bold=True, color=INK, leading=1.3)
        line(s, x+0.25, 4.15, x+3.55, 4.15, color=LINE, w=1.2)
        tx(s, x+0.25, 4.35, 3.35, 1.7, "해설 — " + a, size=12, color=MUTED, leading=1.35)
    footer(s, "해설은 덱 안에 포함(계획서 원칙) — Q1 7·12장 · Q2 17·18장 · Q3 35장 참조")
    note(s, "Q3의 '거의'가 포인트 — 구조 검증과 실행 해석이 답하는 질문이 다름(과정 학습목표 4번 회수).")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "5회차 마무리 — 과제와 다음 회차", size=15, bold=True,
       color=RGBColor(0x7F, 0xD1, 0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F, 0xB4, 0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.35, 11.5, 0.9,
       "“모델은 돌아가지만 결론이 완전히 다를 수 있습니다 — 그래서 실행 전에 구조를 검증합니다.”",
       size=19, bold=True, color=WHITE, leading=1.3)
    boxes = [
        ("과제 ①", "3단 검증 적용", "임의 모델(과제용 소net)에 불변량·열거·\nToken Game 3단을 수행한 기록 제출", "38·48장 양식"),
        ("과제 ②", "broken 완전 해부", "17장 열거 표를 스스로 채우고\ndelay 1h 버전(43장)의 예측 근거 제출", "35·44장 논리"),
        ("다음 6회차", "SPN에서 CTMC로", "오늘 열거한 3상태에 전이율을 얹어\n생성행렬 Q를 만들고 πQ=0을 풉니다", "46장 미리보기"),
    ]
    for i, (tag, t, d, ref) in enumerate(boxes):
        x = 0.9 + i*4.05
        rect(s, x, 2.65, 3.7, 3.0, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, 2.9, 2.0, 0.35, tag, size=13, bold=True, color=RGBColor(0x7F, 0xD1, 0xA8))
        tx(s, x+0.25, 3.3, 3.25, 0.7, t, size=15, bold=True, color=WHITE, leading=1.2)
        tx(s, x+0.25, 4.1, 3.3, 1.0, d, size=12, color=RGBColor(0xC7, 0xD3, 0xDE), leading=1.3)
        tx(s, x+0.25, 5.25, 3.3, 0.3, ref, size=10.5, color=RGBColor(0x9F, 0xB4, 0xC6), font=FM)
    tx(s, 0.9, 6.1, 11.6, 0.8,
       "오늘의 파일 — lectures/lecture05/models/ shared2·shared2_broken·broken_curve.mry 와 results/*_stdout.txt (원본 보존)\n6회차는 shared2.mry의 상태 표에서 시작합니다.",
       size=12, color=RGBColor(0x9F, 0xB4, 0xC6), leading=1.4)
    note(s, "마지막 INK 장. 과제 2개 + 6회차 예고. 'Q(생성행렬)와 π'가 다음 회차 주인공.")
