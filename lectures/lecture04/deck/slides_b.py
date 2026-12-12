# -*- coding: utf-8 -*-
"""4회차 슬라이드 27–52번."""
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

def _shared_net(s, x, y, w, h, up=2, down=0, rm=1, labels=True, place_d=0.6, size=11,
                c_txt=None, c_place=None, c_tok=None):
    """장비 2대·수리 인력 1명 net 표준 배치 — Repairman ry 0.80(라벨이 원 아래)."""
    return pn_model(s, x, y, w, h,
        places=[("Up", 0.15, 0.38, up), ("Down", 0.85, 0.38, down), ("Repairman", 0.50, 0.80, rm)],
        transitions=[("Fail", 0.35, 0.08, "timed", "Fail" if labels else None),
                     ("Repair", 0.65, 0.70, "timed", "Repair" if labels else None)],
        arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
              ("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
              ("Repairman", "Repair", "io", None), ("Repair", "Repairman", "io", None)],
        place_d=place_d, size=size, c_txt=c_txt, c_place=c_place, c_tok=c_tok)

def _rows(name, path=None):
    p = path or os.path.join(RUN, "results", name + "_stdout.txt")
    out = []
    for ln in open(p):
        if ln.startswith("RESULT,"):
            parts = ln.strip().split(",")
            out.append(tuple(float(x) for x in parts[2:]))
    return out

def _raw(name):
    return [ln.rstrip("\n") for ln in open(os.path.join(RUN, "results", name + "_stdout.txt"))
            if ln.startswith("RESULT,")]

# ---------- D. 모델 만들기(계속) ----------
def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "완성 모델 점검", "저장하고 체크리스트로 마무리합니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["체크", "항목", "값", "상태"],
        ["[v]", "place Up / Down / Repairman", "marking (2, 0, 1)", "완료"],
        ["[v]", "Fail / Repair", "Exponential 100 / 10", "완료"],
        ["[v]", "Fail / Repair Server Type", "InfiniteServer", "완료"],
        ["[v]", "arc 6개 (인력 io 2개 포함)", "multiplicity 모두 1", "완료"],
        ["[ ]", "저장", "Ctrl+S → shared2.xml", "이름 확정"],
    ]
    tbl(s, 0.55, 2.0, 6.6, rows, col_w=[0.7,2.9,2.1,2.2], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.05, 6.6, 1.2,
       "시각 확인 — Up 원 안에 점 2개, Repairman 원 안에 점 1개가 보이면 marking 입력 성공입니다.\n"
       "이 모델(shared2)은 5–9회차의 기준 모델입니다 — 파일 이름과 위치를 지금 정리해 둡니다.",
       size=12.5, color=MUTED, leading=1.3)
    _shared_net(s, 7.45, 2.1, 5.35, 4.05, place_d=0.66, size=12)
    tx(s, 7.45, 6.05, 5.35, 0.4, "완성 — 개념 슬라이드(5장)와 동일", size=12.5,
       color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "여기서 조작 실습 1차 종료(약 100분 경과). Token Game 확인 후 실행 섹션으로.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "Token Game ① — 첫 고장", "(2,0,1) → (1,1,1): 인력이 수리를 가져갑니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig98_token_game_on.png", 0.6, 2.05, 7.4, 4.2)
    tx(s, 0.6, 6.32, 7.4, 0.3, "Token Game On (공식 매뉴얼 Figure 98) — 활성 전이가 초록",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["단계", "marking", "활성(초록)", "관찰"],
        ["시작", "(2,0,1)", "Fail", "Fail은 하나지만 활성도 2"],
        ["Fail 발화", "(1,1,1)", "Fail, Repair", "인력 토큰이 여전히 R에"],
        ("…", "", "", ""),
    ]
    rows[3] = ["다음", "(1,1,1)에서 선택", "Fail 또는 Repair", "둘 다 초록 — 29장"]
    tbl(s, 8.35, 2.15, 4.5, rows, col_w=[0.9,1.3,1.2,1.1], size=10.5, row_h=0.62, bold_col0=True)
    tx(s, 8.35, 5.05, 4.5, 1.2,
       "핵심 관찰 — Fail을 발화해도\nRepairman의 토큰은 움직이지\n않습니다. 인력은 Repair가\n'발화를 마칠 때' 소비되고\n즉시 반환됩니다.",
       size=12, color=TEXT, leading=1.35)
    note(s, "미묘한 점: 인력 토큰이 발화 순간에만 스쳐 사라지는 구조 — marking 관점 체류는 5회차 14장에서 정리.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "Token Game ② — 두 번째 고장", "(0,2,1): 인력 반납을 기다리는 두 번째 장비")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig99_token_game_example.png", 0.6, 2.05, 4.4, 3.4)
    tx(s, 0.6, 5.5, 4.4, 0.5, "발화 뒤에는 다음 활성 전이만 초록으로 남습니다\n(매뉴얼 Figure 99)",
       size=10, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    rows = [
        ["단계", "조작", "발화 후 marking", "뜻"],
        ["1", "Fail 발화", "(1, 1, 1)", "첫 고장 — 수리 시작"],
        ["2", "Fail 발화", "(0, 2, 1)", "둘째 고장 — 한 대는 대기"],
        ["3", "Repair 발화", "(1, 1, 1)", "수리 1건 완료·인력 반환"],
    ]
    tbl(s, 5.35, 2.15, 7.5, rows, col_w=[0.8,1.6,2.0,3.0], size=12, row_h=0.56, bold_col0=True)
    tx(s, 5.35, 4.6, 7.5, 0.9,
       "(0,2,1)에서 활성인 전이는 Repair 하나뿐입니다 — Up이 비었으므로 Fail은 비활성.\n"
       "Down의 두 토큰 중 하나만 수리에 들어가고, 나머지 하나는 '인력 반납 대기'입니다.",
       size=13, color=TEXT, leading=1.35)
    rect(s, 5.35, 5.55, 7.5, 0.95, fill=GTINT, round_=0.05)
    tx(s, 5.6, 5.72, 7.0, 0.65,
       "계획서 확인 사항 완료 — 장비 수(2)·인력 수(1)는 모든 발화에서 보존되고,\n수리는 항상 한 번에 한 건만 진행됩니다.",
       size=12.5, bold=True, color=GREEN_D, leading=1.25)
    note(s, "'두 번째 고장이 인력 반납을 기다리는 상태' — 계획서 4회차 Token Game 확인 항목의 정확한 재현.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "별도 예제 — inhibitor arc 만들기", "3회차 분기 net에 조건 하나를 붙입니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig41_spn_toolbar.png", 0.6, 2.05, 12.2, 1.1)
    tx(s, 0.6, 3.2, 12.2, 0.3, "SPN Toolbar (공식 매뉴얼 Figure 41) — 14번 버튼으로 inhibitor 모드 전환",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    pn_model(s, 0.7, 3.75, 6.0, 2.9,
             places=[("Ready", 0.04, 0.5, 1), ("Choice", 0.34, 0.5, 0), ("Block", 0.20, 0.06, 1),
                     ("A", 0.95, 0.12, 0), ("B", 0.95, 0.88, 0)],
             transitions=[("Arm", 0.19, 0.5, "timed", None),
                          ("GoA", 0.66, 0.12, "imm", "GoA"), ("GoB", 0.66, 0.88, "imm", "GoB")],
             arcs=[("Ready", "Arm", "io", None), ("Arm", "Choice", "io", None),
                   ("Choice", "GoA", "io", None), ("GoA", "A", "io", None),
                   ("Choice", "GoB", "io", None), ("GoB", "B", "io", None),
                   ("Block", "GoA", "inh", None)],
             place_d=0.54, size=10)
    tx(s, 0.7, 6.65, 6.0, 0.3, "Block→GoA 억제 arc: Block에 토큰이 있으면 GoA 발화 금지",
       size=11, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.1, 3.7, 5.7, 2.9, [
        ("만드는 법", "14번 버튼 클릭 → place(Block) 중심에서 transition(GoA)으로 드래그"),
        ("되돌리기", "같은 버튼 다시 클릭 → 표준 arc 모드 복귀"),
        ("방향 주의", "place → transition 만 가능 (반대는 그려지지 않음)"),
        ("실행은", "37–38장 — Block tokens 0/1 두 버전 비교"),
    ], size=12.5, gap=10)
    note(s, "3회차 net 재활용이라 만들기 5분. 토큰 없는 arc 끝 작은 원이 inhibitor 표시 — 모델 그림에서 확인시킬 것.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "CLI 모델 — shared2.mry 전문", "실제 파일 그대로")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.6, 4.5, [
        [("SPN Shared2 {", "E8EDF2")],
        [(" place Up(tokens=2);", "7FD1A8")],
        [(" place Down(tokens=0);", "E8EDF2")],
        [(" place Repairman(tokens=1);", "7FD1A8")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down],", "E8EDF2")],
        [("    delay=100, serverType=\"InfiniteServer\");", "7FD1A8")],
        [(" timedTransition Repair(inputs=[Down,Repairman],", "E8EDF2")],
        [("    outputs=[Up,Repairman], delay=10,", "7FD1A8")],
        [("    serverType=\"InfiniteServer\");", "7FD1A8")],
        [(" metric up1 = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("    expression=\"P{#Up>0}\");", "E8EDF2")],
        [(" metric eup = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("    expression=\"E{#Up}\");", "E8EDF2")],
        [(" metric p2/p1/p0 = ... P{#Up=2/1/0} (같은 형식 3줄)", "8FA8BC")],
        [("}", "E8EDF2")],
        [("main {", "E8EDF2")],
        [(" up1 = solve(Shared2,up1);  eup = solve(Shared2,eup);", "E8EDF2")],
        [(" p2 = solve(Shared2,p2);  p1 = solve(Shared2,p1);", "E8EDF2")],
        [(" p0 = solve(Shared2,p0);", "E8EDF2")],
        [(" println(\"RESULT,shared2,0,\"..up1..\",\"..eup..\",\"..p2", "E8EDF2")],
        [("    ..\",\"..p1..\",\"..p0);", "E8EDF2")],
        [("}", "E8EDF2")],
    ], size=10, title="shared2.mry (실제 파일, 일부 줄 묶음 표시)")
    tx(s, 8.45, 1.95, 4.35, 2.1,
       "오늘의 문법 포인트 3개\n\n•  tokens=2, tokens=1 — 초기 marking\n•  inputs=[Down,Repairman] — 입력 둘\n•  serverType=\"InfiniteServer\"\n\nGUI에서 만든 것과 하나씩 대응됩니다.",
       size=12.5, color=TEXT, leading=1.4)
    code_block(s, 8.45, 4.2, 4.35, 2.25, [
        [("$ java -jar Mercury6.2.jar \\", "8FA8BC")],
        [("    -cli shared2.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,shared2,0,0.9836065...", "E8EDF2")],
    ], size=10, title="실행 명령과 출력 첫 줄")
    note(s, "stationaryAnalysis는 이 모델(immediate 없음)에서 정상 사용 — 3회차 버그는 즉시 전이 분기에만 국지됨을 구분.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 — 정상상태 지표 5개", "stationaryAnalysis로 장기값을 읽습니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "지표식", "질문", "회차"],
        ["up1 (가용도)", "P{#Up>0}", "한 대 이상 작동 확률", "오늘"],
        ["eup", "E{#Up}", "평균 작동 대수", "오늘"],
        ["p2", "P{#Up=2}", "둘 다 작동 확률", "오늘"],
        ["p1", "P{#Up=1}", "한 대만 작동 확률", "오늘"],
        ["p0", "P{#Up=0}", "서비스 정지 확률", "오늘"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[1.7,1.7,2.7,1.0], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 8.15, 2.0, 4.65, 2.6, fill=TINT, round_=0.05)
    tx(s, 8.4, 2.22, 4.15, 0.4, "stationary(정상상태)란", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.4, 2.66, 4.2, 1.8,
       "초기 효과가 사라진 t→∞의 장기 분포입니다.\n\n이 모델은 흡수 상태가 없으므로\n(16장) 장기값이 존재합니다.\n\n창 실행 절차는 7회차에 정식으로\n배우고, 오늘은 CLI 결과를 읽습니다.",
       size=12, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.0, 7.3, 1.3,
       "왜 5개인가 — p2+p1+p0는 확률의 분해이고, up1 = p2+p1 = 1−p0, eup = 2·p2+1·p1.\n"
       "서로 다른 지표가 같은 π에서 나온다는 것을 실행으로 확인하는 것이 다음 장입니다.",
       size=12.5, color=MUTED, leading=1.35)
    footer(s, "지표식 문법(P{...}, E{...})은 1회차 실행에서 처음 본 것과 동일 — 8회차에 정식 취급")
    note(s, "8회차 보상 회차와의 연결 고리. '같은 π, 다른 지표'가 오늘 반복 메시지.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "실행 결과 — 정상상태 실측", "shared2 · stationary · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    r = _rows("shared2")[0]   # (0, up1, eup, p2, p1, p0)
    rows = [
        ["지표", "실측(Mercury)", "6자리", "읽는 법"],
        ["P{#Up>0} 가용도", f"{r[1]}", "0.983607", "98.4% — 서비스 살아 있음"],
        ["E{#Up}", f"{r[2]}", "1.803279", "평균 1.80대 작동"],
        ["P{#Up=2}", f"{r[3]}", "0.819672", "둘 다 작동 82%"],
        ["P{#Up=1}", f"{r[4]}", "0.163934", "한 대 정지 16%"],
        ["P{#Up=0}", f"{r[5]}", "0.016393", "정지 1.6%"],
    ]
    tbl(s, 0.55, 1.95, 8.9, rows, col_w=[2.1,2.9,1.3,2.9], size=11.5, row_h=0.5, bold_col0=True)
    code_block(s, 9.65, 1.95, 3.15, 2.3, [
        "EIC",
        "RESULT,shared2,0,",
        "  0.9836065496881906,",
        "  1.8032786744283493,",
        "  0.8196721247401588,",
        "  0.16393442494803176,",
        "  0.016393450311809436",
    ], size=8.5, title="stdout 원본 (실제 출력)")
    tx(s, 9.65, 4.4, 3.15, 0.5, "한 줄에 5개 지표 — 원본 그대로", size=11, color=MUTED)
    tx(s, 0.55, 4.9, 8.9, 1.5,
       "첫 눈에 확인 — 0.819672·0.163934·0.016393. 18장 손계산 π와 소수 6자리가 정확히 같습니다.\n"
       "가용도 0.983607, 평균 1.803279대 — 계획서 검산 기준(0.983607·1.803279)과 일치합니다.\n"
       "20장 예측의 첫 번째 답도 나왔습니다: 0.909091보다 높다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "실측 열은 원본 전체 자릿수. 9.65인치 코드블록의 긴 원본 행은 8.5pt로 축소 표기 — 발표 시 6자리 표 기준으로 읽음.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "검산 — 기준값과 실행값 대조", "손계산 π vs Mercury + 예측 회수")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "기준값(손계산)", "실측(Mercury)", "|오차|"],
        ["π(2,0,1) = P{#Up=2}", "0.819672", "0.8196721247401588", "2.4×10⁻⁸"],
        ["π(1,1,1) = P{#Up=1}", "0.163934", "0.16393442494803176", "2.4×10⁻⁸"],
        ["π(0,2,1) = P{#Up=0}", "0.016393", "0.016393450311809436", "5.0×10⁻⁸"],
        ["가용도 1−π0", "0.983607", "0.9836065496881906", "5.0×10⁻⁸"],
        ["E{#Up} = 2π₂+π₁", "1.803279", "1.8032786744283493", "3.3×10⁻⁷"],
    ]
    tbl(s, 0.55, 2.0, 9.4, rows, col_w=[2.4,1.9,2.9,1.4], size=12, row_h=0.5, bold_col0=True)
    rect(s, 10.15, 2.0, 2.65, 3.5, fill=ATINT, round_=0.05)
    tx(s, 10.4, 2.25, 2.2, 0.4, "20장 예측 회수", size=13, bold=True, color=AMBER)
    tx(s, 10.4, 2.7, 2.25, 2.6,
       "가용도?  높다\n0.983607 >\n  0.909091 ✓\n\nE{#Up}?  낮다\n1.803279 <\n  1.818182 ✓\n\n공유 비용 =\n0.014903대",
       size=12, color=TEXT, font=F, leading=1.25)
    tx(s, 0.55, 5.15, 9.4, 1.1,
       "판정 — 세 π와 두 지표 모두 오차 10⁻⁷ 이하로 손계산과 일치합니다(정밀도 내 일치).\n"
       "예측 2번이 '낮다'였던 이유: 두 번째 고장은 인력이 돌아올 때까지 기다려야 하므로 독립일 때보다 복구가 느립니다.",
       size=12.5, color=MUTED, leading=1.4)
    note(s, "0.014903 = 1.818182−1.803279. '이중화는 가용도를 올리고 평균 대수는 독립기준에 못 미치게' — 두 지표의 긴장 관계.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "실행 결과 — 과도 곡선", "시작 60시간의 가용도 (shared2_curve 실측)")
    chip(s, 0.55, 1.62, "실행값")
    chart_data = XyChartData()
    s1 = chart_data.add_series("P{#Up>0} (실측)")
    for t, v in _rows("shared2_curve"):
        s1.add_data_point(t, v)
    s2 = chart_data.add_series("기준선 0.983607 (정상상태)")
    s2.add_data_point(0, 0.9836065496881906); s2.add_data_point(200, 0.9836065496881906)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), chart_data)
    ch = gf.chart
    ch.has_title = False
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM
    ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11.5)
    va = ch.value_axis
    va.minimum_scale = 0.97; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2, 0xE8, 0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#Up>0} (가용도)"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series, [PRIMARY, AMBER], [2.5, 1.5]):
        ser.format.line.color.rgb = c
        ser.format.line.width = Pt(wd)
    stat(s, 9.0, 2.2, 3.9, "0.983862457", "t=60h 실측 — 아직 기준선 위",
         color=ACCENT, size=22, lsize=13)
    tx(s, 9.0, 3.6, 3.9, 2.8,
       "읽는 법\n\n•  t=0에서 1.0 — 시작은 둘 다 작동\n•  고장이 쌓이며 내려옴\n•  t≈60에 0.983862 (기준선과\n    차이 2.6×10⁻⁴)\n•  t=200 실측 0.983607 — 수렴\n\n왜 위에서 시작하나: t=0 근처엔\n고장 경험 자체가 드물기 때문.",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "데이터: lectures/lecture04/results/shared2_curve_stdout.txt — t=1..200h 14개 시점 Mercury CLI 실측")
    note(s, "1회차(위→아래 수렴)와 같은 방향. y축 0.97–1.00 줌 — 학생에게 '축 범위를 읽는 습관'도 함께.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "과도 vs 정상상태", "같은 모델의 두 질문")
    rect(s, 0.55, 1.75, 6.0, 2.3, fill=TINT, round_=0.05)
    tx(s, 0.8, 1.95, 5.5, 0.4, "transient (과도) — 곡선", size=14.5, bold=True, color=PRIMARY)
    tx(s, 0.8, 2.45, 5.55, 1.5,
       "질문: “지금 시작하고 t시간 뒤 가용도는?”\n•  초기 marking (2,0,1)이 결과에 남음\n•  t=60: 0.983862 — 위에서 접근 중\n•  쓰임: 보증 기간·워밍업·SLA 기한",
       size=12.5, color=TEXT, leading=1.4)
    rect(s, 6.8, 1.75, 6.0, 2.3, fill=GTINT, round_=0.05)
    tx(s, 7.05, 1.95, 5.5, 0.4, "stationary (정상상태) — 한 값", size=14.5, bold=True, color=GREEN_D)
    tx(s, 7.05, 2.45, 5.55, 1.5,
       "질문: “오래 쓰면 평균적으로 어떤가?”\n•  초기 효과 소거, 장기 분포 π\n•  0.983607 — 곡선의 도착점\n•  쓰임: 설계 비교·용량 계획",
       size=12.5, color=TEXT, leading=1.4)
    rows = [
        ["시점", "실측 P{#Up>0}", "기준(정상상태)과의 차"],
        ["t=10", "0.995138", "+0.011531"],
        ["t=60", "0.983862", "+0.000256"],
        ["t=200", "0.983607", "≈ 0 (수렴)"],
    ]
    tbl(s, 0.55, 4.35, 7.0, rows, col_w=[1.4,2.4,3.2], size=12.5, row_h=0.5, bold_col0=True)
    tx(s, 7.8, 4.5, 5.0, 1.6,
       "판정 — t=200 실측 0.9836067은 정상상태 실측\n0.9836065와 소수 7자리에서 일치합니다.\n곡선이 한 값에 안착했음을 숫자로 확인했습니다.\n\n(정밀한 수렴 논의·워밍업은 13회차)",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "과도/정상의 구분은 과정 학습목표 4번의 첫 실행. t=10·60·200 값은 shared2_curve stdout 원본의 6자리.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "inhibitor 실행 ① — Block 비어 있음", "inhibit_ok · 실제 파일과 실측")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.4, 3.4, [
        [("SPN InhOk {", "E8EDF2")],
        [(" place Ready(tokens=1);", "E8EDF2")],
        [(" place Choice(tokens=0);  place A(tokens=0);  place B(tokens=0);", "E8EDF2")],
        [(" place Block(tokens=0);", "7FD1A8")],
        [(" timedTransition Arm(inputs=[Ready], outputs=[Choice], delay=1);", "E8EDF2")],
        [(" immediateTransition GoA(inputs=[Choice], outputs=[A],", "E8EDF2")],
        [("    inhibitors=[Block]);", "7FD1A8")],
        [(" immediateTransition GoB(inputs=[Choice], outputs=[B]);", "E8EDF2")],
        [(" metric pa/pb = transientAnalysis(... \"P{#A=1}\" / \"P{#B=1}\");", "8FA8BC")],
        [("}", "E8EDF2")],
        [("main { for evalTime in [1.0,5.0] { ...", "8FA8BC")],
        [("  println(\"RESULT,inhok,\"..evalTime..\",\"..pa..\",\"..pb); } }", "E8EDF2")],
    ], size=10, title="inhibit_ok.mry (핵심 부분 — 전문은 results 참조)")
    rows = [
        ["시점 t (h)", "P{#A=1}", "P{#B=1}"],
        ["1", "0.316030", "0.316030"],
        ["5", "0.496631", "0.496631"],
    ]
    tbl(s, 8.2, 1.95, 4.6, rows, col_w=[1.4,1.6,1.6], size=12.5, row_h=0.5, bold_col0=True)
    code_block(s, 8.2, 3.6, 4.6, 1.5, ["EIC"] + _raw("inhibit_ok"), size=10, title="stdout 원본")
    tx(s, 8.2, 5.25, 4.6, 1.2,
       "Block(tokens=0) — GoA 억제 없음.\n가중치 없는 두 immediate는\n균등 분기: 50 대 50.\n3회차 branch_equal 실측과\n값이 정확히 같습니다.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.55, 7.4, 0.9,
       "문법 포인트 — inhibitors=[Block]: 억제 대상 place를 전이 파라미터로 적습니다.\nGUI에서 14번 버튼으로 그린 arc가 이 한 단어가 됩니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "t=5 값 0.496631 — 3회차 35장 표의 0.496631과 동일 원본값(0.49663102900000006). '조건이 꺼진 inhibitor=투명' 확인.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "inhibitor 실행 ② — Block 점유", "inhibit_blocked · GoA가 사라집니다")
    chip(s, 0.55, 1.62, "실행값")
    pn_model(s, 0.7, 2.15, 5.6, 3.4,
             places=[("Choice", 0.05, 0.5, 1), ("Block", 0.28, 0.10, 1),
                     ("A", 0.95, 0.15, 0), ("B", 0.95, 0.85, 0)],
             transitions=[("GoA", 0.64, 0.15, "imm", "GoA (금지)"), ("GoB", 0.64, 0.85, "imm", "GoB")],
             arcs=[("Choice", "GoA", "io", None), ("GoA", "A", "io", None),
                   ("Choice", "GoB", "io", None), ("GoB", "B", "io", None),
                   ("Block", "GoA", "inh", None)],
             place_d=0.56, size=10.5)
    tx(s, 0.7, 5.4, 5.6, 0.4, "Block 토큰 1개 → GoA는 활성 후보에서 탈락",
       size=12.5, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    rows = [
        ["시점 t (h)", "P{#A=1}", "P{#B=1}"],
        ["1", "0", "0.632121"],
        ["5", "0", "0.993262"],
    ]
    tbl(s, 6.7, 2.15, 3.4, rows, col_w=[1.2,1.0,1.2], size=12.5, row_h=0.5, bold_col0=True)
    code_block(s, 6.7, 3.8, 3.4, 1.4, ["EIC"] + _raw("inhibit_blocked"), size=9.5, title="stdout 원본")
    bullets(s, 10.35, 2.2, 2.45, 3.6, [
        ("모델 차이", "Block tokens=1 한 곳뿐"),
        ("결과", "GoB만 — 50:50이 0:1로"),
        ("3회차와 비교", "priority 독식과 같은 결과, 원리는 조건"),
    ], size=11.5, gap=9)
    tx(s, 6.7, 5.4, 6.1, 1.0,
       "해석 — 억제는 '활성 목록에서 지우기'입니다. GoA가 사라지면 GoB만 남아 균등 분기가 성립할 대상 자체가 없어집니다.\n"
       "시스템 상태(Block 점유)가 정책을 바꾸는 첫 예입니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "0.632121/0.993262는 3회차 branch_priority 실측과 동일 값 — 결과만 보면 구별 안 되니 모델 diff가 중요하다는 포인트.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "inhibitor 비교·해석", "분기 제어 도구 3종의 정리")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["도구", "설정", "작동 조건", "실측 결과 (t=5)", "성질"],
        ["weight (3회차)", "w 1:1", "우선순위 같을 때", "0.496631 · 0.496631", "확률적 비율"],
        ["priority (3회차)", "GoB p=2", "항상", "0 · 0.993262", "결정적 서열"],
        ["inhibitor (오늘)", "Block=0 → 1", "place 점유 시", "0.496631·0.496631 → 0 · 0.993262", "상태 조건부"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[2.0,1.7,2.1,4.2,2.0], size=11.5, row_h=0.62, bold_col0=True)
    tx(s, 0.55, 4.4, 12.2, 0.5,
       "같은 net에서 세 도구가 만든 결과 — inhibitor는 '정책이 시스템 상태를 따라 바뀌는' weight·priority 하이브리드입니다.",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 4.95, 12.2, 1.3,
       "선택 가이드 — ① 비율이 정책이라면 weight ② 경로 서열이 있다면 priority ③ 상태에 따라 금지할 조건이 있다면 inhibitor\n"
       "(조건이 복잡하면 11장의 guard로 확장 — 15회차 실습). 세 도구 모두 '활성 목록을 가공하는' 방식으로 작동한다는 공통점도 함께.",
       size=12.5, color=MUTED, leading=1.4)
    footer(s, "실측 출처 — lectures/lecture04/results/inhibit_{ok,blocked}_stdout.txt, 3회차 results/branch_{equal,priority}_stdout.txt")
    note(s, "3회차 43장 스펙트럼의 실행 완결판. t=5 값으로 통일해 세 도구를 같은 축에서 비교.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "검산 종합 — 오늘의 실측 전체", "기준값 대조표 (과제 양식)")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["모델", "지표", "기준값(손계산)", "실측(Mercury, 6자리)", "판정"],
        ["shared2", "P{#Up>0}", "0.983607", "0.983607", "일치"],
        ["shared2", "E{#Up}", "1.803279", "1.803279", "일치"],
        ["shared2", "π(2,1,0)", "0.819672·0.163934·0.016393", "0.819672·0.163934·0.016393", "일치"],
        ["shared2_curve", "t=60 P{#Up>0}", "(곡선)", "0.983862", "—"],
        ["inhibit_ok", "P{#A=1}=P{#B=1} (t=5)", "0.496631", "0.496631", "일치"],
        ["inhibit_blocked", "P{#B=1} (t=5)", "1−e⁻⁵ = 0.993262", "0.993262", "일치"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[2.0,2.2,3.3,3.4,1.0], size=11.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.7, 12.2, 1.0,
       "판정 기준 — 절대 오차가 출력 정밀도(≈10⁻⁷) 안이면 '일치'. 곡선 행은 시점 값이므로 기준값 대신 정상상태와의 차로 해석합니다(36장).\n"
       "이 표 형식(모델·지표·기준값·실측·판정)이 과제 '실행 기록'의 제출 양식입니다.",
       size=12.5, color=MUTED, leading=1.4)
    note(s, "전 원본 자릿수는 33·34장 및 results/ 원본 참조 안내. inhibit 두 값의 기준값은 3회차 유도 (1/2)(1−e^(−t)), 1−e^(−t).")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "해석 정리", "인력 토큰 하나가 만든 두 효과")
    cards = [
        ("효과 ① 이중화", "가용도 0.909091 → 0.983607",
         "정지 확률 0.090909 → 0.016393\n약 5.5배 감소 — 두 대가 동시에\n죽어야 정지이기 때문", TINT, PRIMARY),
        ("효과 ② 병목", "E{#Up} 1.818182 → 1.803279",
         "인력 1명 = 동시 수리 1건.\n둘째 고장은 첫 수리 완료까지\n대기 — 공유의 비용 0.014903대", ATINT, AMBER),
    ]
    for i, (t, mid, d, tint, c) in enumerate(cards):
        x = 0.55 + i*6.3
        rect(s, x, 1.9, 5.95, 2.9, fill=tint, round_=0.06)
        tx(s, x+0.28, 2.12, 5.4, 0.4, t, size=17, bold=True, color=c)
        tx(s, x+0.28, 2.62, 5.45, 0.4, mid, size=14.5, bold=True, color=INK, font=FM)
        tx(s, x+0.28, 3.2, 5.45, 1.4, d, size=12.5, color=TEXT, leading=1.35)
    rect(s, 0.55, 5.1, 12.25, 1.15, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.3, 11.7, 0.75,
       "한 문장 — '자원을 토큰으로 넣는 순간, 모델이 자원 경합을 스스로 계산합니다.'\n"
       "구조(place 3·전이 2·arc 6)는 단순하지만 결과는 이중화 효과와 병목 비용을 함께 담습니다.",
       size=13.5, bold=True, color=INK, leading=1.35)
    note(s, "두 효과의 긴장이 9회차(인력 2명)의 동기. 0.014903 = 1.818182−1.803279.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "비교 — 장비 1대(1회차) vs 2대·1인력(오늘)", "기존 결과와 나란히 놓기")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["항목", "1회차 단일 장비", "오늘 shared2", "변화"],
        ["모델", "Up·Down, 토큰 1", "Up·Down·R, 토큰 (2,0,1)", "+인력 place"],
        ["고장률", "0.01 h⁻¹ (고정)", "#Up·0.01 (0.02까지)", "ISS"],
        ["가용도", "0.909091", "0.983607", "+0.074516"],
        ["평균 작동", "0.909091대", "1.803279대", "≈ 2배−0.014903"],
        ["정지 확률", "0.090909", "0.016393", "약 1/5.5"],
    ]
    tbl(s, 0.55, 2.0, 8.7, rows, col_w=[1.6,2.3,2.7,1.7], size=12, row_h=0.56, bold_col0=True)
    rect(s, 9.5, 2.0, 3.3, 3.4, fill=GTINT, round_=0.05)
    tx(s, 9.75, 2.25, 2.8, 0.4, "읽는 포인트", size=13.5, bold=True, color=GREEN_D)
    tx(s, 9.75, 2.7, 2.85, 2.5,
       "가용도 상승은\n'이중화'의 이득.\n\n평균 대수가 정확히\n2배가 아닌 것은\n'공유'의 비용.\n\n하나의 모델이 두\n효과를 함께 계산.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.45, 8.7, 1.1,
       "1회차 값 0.909091 = 10/11은 그 회차 실측(두 초기 marking 모두 수렴) — 오늘 모델과 같은 delay 100/10을 써서\n비교가 공정합니다. 같은 파라미터, 다른 구조 → 결과의 차이가 곧 구조의 효과입니다.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "'고정할 것은 고정하고 바꿀 것만 바꾼다' — 비교 실험 원칙. 1회차 실측 재인용은 results/lecture01 원본 기반.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "곡선 비교 — 가용도의 시간 축", "1회차 실측 곡선과 오늘 곡선을 겹칩니다")
    chip(s, 0.55, 1.62, "실행값")
    up01 = os.path.join(RUN, "..", "lecture01", "results", "curve_up_stdout.txt")
    chart_data = XyChartData()
    s1 = chart_data.add_series("장비 1대 P{#Up=1} (1회차 실측)")
    for t, v in _rows(None, up01):
        s1.add_data_point(t, v)
    s2 = chart_data.add_series("장비 2대 P{#Up>0} (오늘 실측)")
    for t, v in _rows("shared2_curve"):
        s2.add_data_point(t, v)
    s3 = chart_data.add_series("기준선 0.983607")
    s3.add_data_point(0, 0.9836065496881906); s3.add_data_point(200, 0.9836065496881906)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), chart_data)
    ch = gf.chart
    ch.has_title = False
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM
    ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis
    va.minimum_scale = 0.6; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2, 0xE8, 0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "가용도"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series, [PRIMARY, ACCENT, AMBER], [2.5, 2.5, 1.5]):
        ser.format.line.color.rgb = c
        ser.format.line.width = Pt(wd)
    tx(s, 9.0, 2.15, 3.9, 4.3,
       "읽는 법\n\n•  파랑(1대): 1.0에서 출발해\n    0.909091로 하강 — 고장 한 번이면\n    서비스 정지\n•  초록(2대): 1.0에서 출발해\n    0.983607로 하강 — 한 대 죽어도\n    서비스 유지\n•  주황: 오늘 모델의 도착점\n\n시작이 둘 다 1.0이라는 점 주목 —\n새 시스템은 출발이 언제나 완전합니다.\n격차가 벌어지는 것은 시간이 지나며.",
       size=12, color=TEXT, leading=1.4)
    footer(s, "데이터: lectures/lecture01/results/curve_up_stdout.txt (0–60h) · lecture04/results/shared2_curve_stdout.txt (1–200h)")
    note(s, "지표식이 다름(P{#Up=1} vs P{#Up>0})을 반드시 언급 — '서비스 살아 있음'으로 정의를 맞춘 비교.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "예고 — 인력을 2명으로 늘리면", "9회차가 실행하는 실험")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.7, 2.2, 5.8, 3.6,
             places=[("Up", 0.15, 0.38, 2), ("Down", 0.85, 0.38, 0), ("Repairman", 0.50, 0.80, 2)],
             transitions=[("Fail", 0.35, 0.08, "timed", "Fail"),
                          ("Repair", 0.65, 0.70, "timed", "Repair")],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
                   ("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
                   ("Repairman", "Repair", "io", None), ("Repair", "Repairman", "io", None)],
             place_d=0.62, size=11)
    tx(s, 0.7, 5.85, 5.8, 0.4, "바꾸는 곳 딱 한 곳: Repairman tokens 1 → 2",
       size=13, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    bullets(s, 6.9, 2.15, 5.95, 3.5, [
        ("무엇이 바뀌나", "활성도 min(#Down, #R)이 2가 됨 — 두 건 동시 수리, (0,2,1)에서 수리율 2μ"),
        ("무엇이 안 바뀌나", "구조(그림)·delay·지표식 전부 동일 — Place Properties 한 필드"),
        ("예상 방향", "정지 상태 (0,2,·)의 체류가 짧아져 가용도·평균 대수 모두 상승"),
        ("언제 확인", "9회차 — 같은 표·같은 축으로 실행 비교합니다"),
    ], size=13.5, gap=11)
    footer(s, "오늘은 방향 예측만 — 9회차에 실측값과 함께 회수됩니다")
    note(s, "'9회차 예고만' 원칙 — 수치 제시 없이 방향. 20장 예측 회수 구조와 동일한 위임.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "예측 문제 — 고장이 잦아지면", "같은 손계산으로 답할 수 있습니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. 장비 노후로 Fail delay가 100h → 50h가 되면(λ가 두 배, 인력은 여전히 1명)\n정상상태에서 π(0,2,1) = P{#Up=0}은 얼마가 될까요? 가용도는?",
       size=19, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.85, 12.2, 1.4, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.07, 11.6, 1.0,
       "힌트 — 17장과 정확히 같은 절차입니다. λ=0.02, μ=0.1이므로 λ/μ = 0.2.\n비율 ( 1 : 2λ/μ : 2(λ/μ)² )을 다시 계산해 정규화해 보세요.",
       size=14, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.7, 12.2, 0.8,
       "정답은 다음 장 — 오늘 손계산 도구만으로 충분합니다. 실행 대조는 7회차(정상상태 회차) 과제로 돌아옵니다.",
       size=13.5, color=MUTED)
    note(s, "정답: 비율 (1:0.4:0.08), 합 1.48 → π0=0.054054, 가용도 0.945946, E{#Up}=2.4/1.48=1.621622. 방향 감각(정지 커진다) + 계산 둘 다 채점.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "F", "예측 회수 — π0 = 0.054054", "비율 ( 1 : 0.4 : 0.08 ), 합 1.48")
    chip(s, 0.55, 1.7, "예측")
    steps_calc(s, 0.55, 2.2, 5.9, [
        ("환산", "λ = 1/50 = 0.02 h⁻¹\nλ/μ = 0.2"),
        ("비율", "( 1 : 2·0.2 : 2·0.2² )\n= ( 1 : 0.4 : 0.08 )"),
        ("정규화", "합 = 1.48\nπ = ( 0.675676, 0.270270,\n0.054054 )"),
        ("결과", "P{#Up=0} = 0.054054\n가용도 = 0.945946"),
    ], gap=1.02)
    rows = [
        ["항목", "λ=0.01 (오늘)", "λ=0.02 (예측)"],
        ["P{#Up=0}", "0.016393", "0.054054"],
        ["가용도", "0.983607", "0.945946"],
        ["E{#Up}", "1.803279", "1.621622"],
    ]
    tbl(s, 6.9, 2.2, 5.95, rows, col_w=[1.5,2.2,2.2], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 6.9, 4.5, 5.95, 1.6, fill=GTINT, round_=0.05)
    tx(s, 7.2, 4.7, 5.4, 0.4, "읽는 법", size=13.5, bold=True, color=GREEN_D)
    tx(s, 7.2, 5.12, 5.45, 0.9,
       "고장이 2배 잦아지자 정지 확률은 3.3배(0.016→0.054) 늘었습니다.\n비선형 증가 — 이중화의 이득이 고장률에 따라 빨리 좁아집니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "실행 대조는 7회차 — 이 표 자체가 그 회차 과제의 예상표가 됩니다")
    note(s, "3.3배 = 0.054054/0.016393. '가용도 하락 폭 < 정지확률 증가 배수' 관계 짚기. 예측값 표기임을 명시(실측 아님).")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "F", "발화 순서 디버깅 — 자원 반환 실수", "겉보기엔 정상인 모델이 조용히 죽습니다")
    chip(s, 0.55, 1.62, "모식도")
    pn_model(s, 0.7, 2.2, 5.8, 3.5,
             places=[("Up", 0.15, 0.38, 1), ("Down", 0.85, 0.38, 2), ("Repairman", 0.50, 0.80, 0)],
             transitions=[("Fail", 0.35, 0.08, "timed", "Fail"),
                          ("Repair", 0.65, 0.70, "timed", "Repair")],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
                   ("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
                   ("Repairman", "Repair", "io", None)],
             place_d=0.6, size=11)
    tx(s, 0.7, 5.7, 5.8, 0.55, "Repair→Repairman arc가 빠진 모델 —\n이 marking에선 모든 전이가 비활성",
       size=12, bold=True, color=AMBER, align=PP_ALIGN.CENTER, leading=1.25)
    bullets(s, 6.9, 2.15, 5.95, 3.6, [
        ("실수 내용", "수리는 하되 인력 토큰을 반환하지 않는 모델 (출력 arc 누락)"),
        ("증상 ①", "Token Game — Repair 발화 후 Repairman이 0인 채, 다음 수리 불가"),
        ("증상 ②", "이윽고 (0,2,0)에 도달 — 활성 전이 없음, 모델 정지(흡수)"),
        ("왜 위험한가", "문법 오류도 warning도 없음 — '돌아가지만 결론이 틀린' 모델"),
    ], size=13, gap=11)
    rect(s, 6.9, 5.85, 5.95, 0.8, fill=ATINT, round_=0.05)
    tx(s, 7.15, 6.0, 5.5, 0.6, "이 오류를 5회차에서 정면으로 해부합니다 — 열거·불변량·실행 대조로.",
       size=12.5, bold=True, color=AMBER, leading=1.25)
    note(s, "5회차 예고의 핵심 티저: (0,2,0) 흡수 → 장기 가용도 0. 오늘은 그림만, 실행은 5회차.")

def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "F", "정리 — 자원 모델링 3단계", "앞으로 모든 자원 모델의 뼈대")
    steps = [
        ("① 토큰으로 자원", "한정 자원을 place에 넣는다", "Repairman tokens=1 (6장)", TINT, PRIMARY),
        ("② 입력 arc로 예약", "전이가 자원을 가져가게 한다", "Repairman → Repair (9장)", GTINT, GREEN_D),
        ("③ 출력 arc로 반환", "끝나면 반드시 돌려준다", "Repair → Repairman (25장)", ATINT, AMBER),
    ]
    for i, (t, d, ex, tint, c) in enumerate(steps):
        x = 0.55 + i*4.2
        rect(s, x, 1.95, 3.8, 2.7, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.18, 3.4, 0.45, t, size=15.5, bold=True, color=c)
        tx(s, x+0.25, 2.72, 3.4, 0.5, d, size=12.5, color=TEXT)
        tx(s, x+0.25, 3.5, 3.45, 0.9, ex, size=12, color=MUTED, font=FM, leading=1.3)
        if i < 2:
            arrow(s, x+3.83, 3.3, x+4.18, 3.3, color=MUTED, w=2.2)
    rect(s, 0.55, 4.95, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.15, 11.7, 0.95,
       "이 3단계만 지키면 대기열(15회차)·다중 자원(17회차)도 같은 방식으로 만듭니다.\n"
       "③을 잊으면 47장의 사고가 납니다 — 다음 5회차는 그 오류를 도구로 잡는 법(불변량)입니다.",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "마지막 F장 — 5회차 연결로 마감. 47장 티저와 48장 3단계가 세트.")

# ---------- G. 정리 ----------
def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 49, "G", "완성 모델·입력값 요약", "다음 회차가 이 모델로 시작합니다")
    rows = [
        ["구성", "이름", "설정", "비고"],
        ["place", "Up / Down / Repairman", "marking (2, 0, 1)", "자원 토큰"],
        ["timed transition", "Fail / Repair", "Exponential 100 / 10, ISS", "활성도 비례"],
        ["arc", "6개 (인력 io 2개)", "multiplicity 1", "예약·반환"],
        ["지표", "up1·eup·p2·p1·p0", "P{#Up>0}, E{#Up} 등", "stationary"],
        ["결과", "0.983607 · 1.803279", "π 손계산과 일치(오차<10⁻⁷)", "34장 대조"],
        ["곁들이", "inhibit_ok / blocked", "50:50 → 0:1 (t=5 실측)", "inhibitor 입문"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.7,2.3,3.0,2.1], size=11.5, row_h=0.56, bold_col0=True)
    _shared_net(s, 9.0, 1.95, 3.9, 2.7, labels=True, place_d=0.5, size=9.5)
    rect(s, 8.95, 4.85, 3.9, 1.65, fill=TINT, round_=0.05)
    tx(s, 9.2, 5.05, 3.4, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.2, 5.48, 3.45, 0.95,
       "GUI: shared2.xml (직접 작성)\nCLI: lectures/lecture04/\n  models/shared2·shared2_curve·\n  inhibit_ok·inhibit_blocked.mry\n  results/*_stdout.txt (원본)",
       size=10.5, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 6.15, 8.15, 0.75,
       "다음 5회차 예고 — 오늘 모델의 도달 가능 marking을 전부 열거하고, 47장의 '인력 미반환' 변형이\n어디까지 갈 수 있는지 불변량으로 확인합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표가 과제 양식 기초. 5회차는 새 모델 없이 오늘 net 재사용 — 복습 부담 최소화.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 50, "G", "오늘의 Mercury 기능 정리", "처음 쓴 기능과 검증 체크리스트")
    rows = [
        ["기능", "위치", "오늘 쓴 곳"],
        ["Marking = 2", "Place Properties", "22장 — Up 토큰 2개"],
        ["Server Type = ISS", "Timed Transition Properties", "24장 — 활성도 비례"],
        ["입력 arc 2개", "캔버스 드래그", "25장 — [Down, Repairman]"],
        ["Inhibitor arc", "툴바 14번", "30장 — Block→GoA"],
        ["Guard (개념)", "속성 창 Guard Expression", "11장 — 15회차 실습"],
    ]
    tbl(s, 0.55, 1.95, 7.3, rows, col_w=[2.2,2.7,2.6], size=12, row_h=0.56, bold_col0=True)
    rect(s, 8.15, 1.95, 4.65, 4.0, fill=GTINT, round_=0.05)
    tx(s, 8.4, 2.18, 4.15, 0.4, "마감 체크리스트", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.4, 2.62, 4.2, 3.2,
       "[v] Up 원에 점 2개·Repairman에 1개\n[v] Fail·Repair 모두 InfiniteServer\n[v] 인력 arc io 2개 모두 연결됨\n[v] Token Game: (0,2,1)에서 Repair만\n    활성 — 한 대 대기 확인\n[v] π 실측 = 손계산 (오차<10⁻⁷)\n[v] inhibitor: Block 0/1 결과 반전 확인",
       size=12, color=TEXT, font=F, leading=1.5)
    tx(s, 0.55, 5.55, 7.3, 0.9,
       "1회차(기본 조작) → 3회차(immediate) → 4회차(자원·ISS·inhibitor) —\nSPN의 재료는 이로써 거의 다 소개되었습니다. 남은 큰 축은 해석(6–14회차)입니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "기능 정리 + 체크리스트로 조작 파트 완결. '재료는 다 나옴'이 학생 동기에 유효.")

# ---------- H. 마무리 ----------
def s51(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 51, "H", "확인 문제", "세 개 모두 오늘 덱 안에서 답을 찾을 수 있습니다")
    qs = [
        ("Q1", "Repairman tokens를 2로 늘리면\n(0,2,·) 상태의 총 수리율은?",
         "2μ = 0.2 h⁻¹ — 활성도 min(2,2)=2가 되어\n두 건이 동시에 수리됩니다(8·44장)."),
        ("Q2", "Fail을 SSS로 두면 장비 2대가\n작동 중일 때 총 고장률은?",
         "0.01 h⁻¹ 그대로 — 활성도와 무관하게 한 번씩만\n진행되므로 '대수에 비례'가 사라집니다(24장)."),
        ("Q3", "P{#Up>0}=0.983607일 때,\nE{#Up}=2×0.983607=1.967214인가?",
         "아니다 — E{#Up}=1.803279. E는 상태별 보상(#Up)의\n가중합이지 가용도에 대수를 곱한 것이 아닙니다(19장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.55 + i*4.2
        rect(s, x, 1.9, 3.8, 4.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, x+0.25, 2.15, no, fill=PRIMARY, size=14, d=0.5)
        tx(s, x+0.25, 2.85, 3.3, 1.2, q, size=14.5, bold=True, color=INK, leading=1.3)
        line(s, x+0.25, 4.15, x+3.55, 4.15, color=LINE, w=1.2)
        tx(s, x+0.25, 4.35, 3.35, 1.7, "해설 — " + a, size=12, color=MUTED, leading=1.35)
    footer(s, "해설은 덱 안에 포함(계획서 원칙) — Q1 8·44장 · Q2 24장 · Q3 19장 참조")
    note(s, "Q1은 9회차 예고와 직결, Q3는 가용도·평균 대수 혼동(빈번한 오개념)을 정확히 짚는 문제.")

def s52(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "4회차 마무리 — 과제와 다음 회차", size=15, bold=True,
       color=RGBColor(0x7F, 0xD1, 0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "52 / 52", size=11, bold=True, color=RGBColor(0x9F, 0xB4, 0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.3, 11.5, 0.9,
       "“자원을 토큰으로 넣는 순간, 모델이 경합을 스스로 계산합니다.”",
       size=20, bold=True, color=WHITE, leading=1.3)
    boxes = [
        ("과제 ①", "π 손계산 반복", "λ 2배(45장) 비율 계산을 검산하고\n예상표(모델·기준값·예측) 제출", "17–18·46장"),
        ("과제 ②", "인력 2명 실험 설계", "Repairman tokens=2 모델을 만들고\n어떤 값이 오를지 예상 정리(실행은 9회차)", "44장"),
        ("다음 5회차", "도달 marking·불변량", "오늘 net의 marking 열거와\n'인력 미반환' 오류 해부 — 47장의 수수께끜", "47장 예고"),
    ]
    for i, (tag, t, d, ref) in enumerate(boxes):
        x = 0.9 + i*4.05
        rect(s, x, 2.6, 3.7, 3.05, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, 2.85, 2.0, 0.35, tag, size=13, bold=True, color=RGBColor(0x7F, 0xD1, 0xA8))
        tx(s, x+0.25, 3.25, 3.25, 0.7, t, size=15, bold=True, color=WHITE, leading=1.2)
        tx(s, x+0.25, 4.05, 3.3, 1.05, d, size=12, color=RGBColor(0xC7, 0xD3, 0xDE), leading=1.3)
        tx(s, x+0.25, 5.25, 3.3, 0.3, ref, size=10.5, color=RGBColor(0x9F, 0xB4, 0xC6), font=FM)
    tx(s, 0.9, 6.05, 11.6, 0.9,
       "오늘의 파일 — lectures/lecture04/models/ shared2·shared2_curve·inhibit_ok·inhibit_blocked.mry 와 results/*_stdout.txt\n5회차는 이 중 shared2.mry를 그대로 다시 엽니다 — 파일을 잘 보관해 두세요.",
       size=12, color=RGBColor(0x9F, 0xB4, 0xC6), leading=1.4)
    note(s, "마지막 INK 장. 과제 2개 + 5회차 예고. '47장의 수수께끜' 훅이 다음 회차 출결을 당기는 장치.")
