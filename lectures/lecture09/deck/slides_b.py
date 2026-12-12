# -*- coding: utf-8 -*-
"""9회차 슬라이드 25–48번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # lecture09 루트


def _read_result(model):
    """results/<model>_stdout.txt 의 RESULT 행 → dict 5값."""
    for ln in open(f"{RUN}/results/{model}_stdout.txt"):
        if ln.startswith("RESULT,"):
            f = ln.strip().split(",")
            return dict(tag=f[1], up1=float(f[3]), eup=float(f[4]),
                        p2=float(f[5]), p1=float(f[6]), p0=float(f[7]))
    raise RuntimeError("no RESULT row in " + model)


def _shared_net(s, x, y, sc=1.0, up=2, repairmen=1, size=None):
    """요약 장용 축소판 (slides_a 와 동일 좌표계)."""
    size = size or max(9, 12 * sc)
    pd = 0.92 * sc
    upC = (x + 0.85 * sc, y + 1.15 * sc)
    dnC = (x + 4.95 * sc, y + 1.15 * sc)
    failC = (x + 2.90 * sc, y + 0.42 * sc)
    repC = (x + 2.90 * sc, y + 2.42 * sc)
    rmC = (x + 2.90 * sc, y + 3.62 * sc)
    bw, bh = 0.26 * sc, 0.82 * sc

    def _tok(cx, cy, k):
        if k == 1:
            circle(s, cx, cy, 0.17 * sc, fill=INK, line=None)
        elif k == 2:
            circle(s, cx - 0.12 * sc, cy, 0.15 * sc, fill=INK, line=None)
            circle(s, cx + 0.12 * sc, cy, 0.15 * sc, fill=INK, line=None)
        elif k >= 3:
            tx(s, cx - 0.35 * sc, cy - 0.17 * sc, 0.7 * sc, 0.34 * sc, str(k),
               size=11 * sc + 2, bold=True, color=INK, align=PP_ALIGN.CENTER)

    for (x1, y1, x2, y2) in [
        (x + 1.26 * sc, y + 0.84 * sc, x + 2.76 * sc, y + 0.62 * sc),
        (x + 3.04 * sc, y + 0.62 * sc, x + 4.54 * sc, y + 0.84 * sc),
        (x + 4.54 * sc, y + 1.46 * sc, x + 3.04 * sc, y + 2.22 * sc),
        (x + 2.76 * sc, y + 2.22 * sc, x + 1.26 * sc, y + 1.46 * sc),
        (x + 2.62 * sc, y + 3.20 * sc, x + 2.76 * sc, y + 2.86 * sc),
        (x + 3.04 * sc, y + 2.86 * sc, x + 3.18 * sc, y + 3.20 * sc),
    ]:
        arrow(s, x1, y1, x2, y2, color=PRIMARY, w=max(1.4, 1.7 * sc))
    for (cx, cy, nm) in [(failC[0], failC[1], "Fail"), (repC[0], repC[1], "Repair")]:
        rect(s, cx - bw / 2, cy - bh / 2, bw, bh, fill=WHITE, line=PRIM_D, lw=1.6)
        tx(s, cx + bw / 2 + 0.06 * sc, cy - 0.16 * sc, 1.3 * sc, 0.32 * sc, nm,
           size=size, bold=True, color=INK)
    for (c, nm, k, d) in [(upC, "Up", up, pd), (dnC, "Down", 0, pd),
                          (rmC, "Repairman", repairmen, 0.80 * sc)]:
        circle(s, c[0], c[1], d, fill=WHITE, line=PRIMARY, lw=max(1.6, 1.9 * sc))
        _tok(c[0], c[1], k)
        tx(s, c[0] - 0.85 * sc, c[1] + d / 2 + 0.05 * sc, 1.7 * sc, 0.3 * sc, nm,
           size=size, bold=True, color=INK, align=PP_ALIGN.CENTER)


def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "파라미터 확정", "이 표 하나가 두 모델의 입력값 전부입니다")
    rows = [
        ["항목", "r1 (기준)", "r2 (비교)", "Mercury 입력 위치"],
        ["Up / Down 초기 marking", "2 / 0", "2 / 0  (고정)", "Place Properties → Marking"],
        ["Repairman 초기 marking", "1", "2  ← 유일한 변경", "Place Properties → Marking"],
        ["Fail delay", "100 h", "100 h  (고정)", "Timed Transition Properties"],
        ["Repair delay", "10 h", "10 h  (고정)", "Timed Transition Properties"],
        ["Server Type (양쪽)", "InfiniteServer", "InfiniteServer (고정)", "Timed Transition Properties"],
        ["지표 5종", "up1·eup·p2·p1·p0", "동일 (고정)", "Metric Properties"],
    ]
    tbl(s, 0.55, 1.95, 12.25, rows, col_w=[3.0,2.4,2.6,4.0], size=12, row_h=0.5, bold_col0=True)
    rect(s, 0.55, 5.55, 7.6, 1.15, fill=ATINT, round_=0.05)
    tx(s, 0.8, 5.75, 7.1, 0.8,
       "비교의 규칙 — '기준(r1) / 비교(r2) / 고정' 세 열을 항상 함께 적습니다.\n"
       "이 표 자체가 과제 보고서의 비교 설계 섹션 양식입니다.",
       size=12.5, color=TEXT, leading=1.3)
    rect(s, 8.35, 5.55, 4.45, 1.15, fill=TINT, round_=0.05)
    tx(s, 8.6, 5.75, 3.95, 0.8,
       "관찰 계획 — stationary(direct)로\n5개 지표를 한 번에. 기준값은 15·16장.",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "'← 유일한 변경' 표시가 이 회차의 핵심 문법. 파일 두 벌의 차이도 이 한 칸(27장).")

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", ".mry 전문 — shared2_r2.mry", "CLI용 모델 파일의 전부입니다")
    chip(s, 0.55, 1.62, "모식도")
    code_block(s, 0.55, 1.95, 7.6, 4.6, [
        [("SPN Shared2R2 {", "E8EDF2")],
        [(" place Up(tokens=2);", "E8EDF2")],
        [(" place Down(tokens=0);", "E8EDF2")],
        [(" place Repairman(tokens=2);", "7FD1A8")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down],", "E8EDF2")],
        [("   delay=100, serverType=\"InfiniteServer\");", "E8EDF2")],
        [(" timedTransition Repair(inputs=[Down,Repairman],", "E8EDF2")],
        [("   outputs=[Up,Repairman], delay=10,", "E8EDF2")],
        [("   serverType=\"InfiniteServer\");", "E8EDF2")],
        [(" metric up1 = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#Up>0}\");", "E8EDF2")],
        [(" metric eup = ... \"E{#Up}\";   (p2·p1·p0 동일 형식)", "8FA8BC")],
        [("}", "E8EDF2")],
        [("main { up1 = solve(Shared2R2,up1);  ...", "E8EDF2")],
        [(" println(\"RESULT,r2,0,\"..up1..\",\"..eup..\",...\"); }", "E8EDF2")],
    ], size=10.5, title="models/shared2_r2.mry (실제 파일, 초록 줄 = r1과 다른 줄)")
    tx(s, 8.55, 2.15, 4.3, 4.2,
       "4회차 파일에서 달라진 것 —\n\n"
       "•  place Repairman(tokens=2)\n    (r1은 tokens=1)\n"
       "•  모델명 Shared2R2, 출력 태그 r2\n    (구분용, 의미 없음)\n\n"
       "metric 5종과 main은 r1과\n완전히 같습니다.\n\n"
       "전문은 models/ 디렉터리의\n원본 파일로 확인하세요.",
       size=12.5, color=TEXT, leading=1.45)
    tx(s, 0.55, 6.65, 7.6, 0.4, "stationaryAnalysis(method=\"direct\") = 7회차 GUI의 Direct-GTH와 같은 해석입니다.",
       size=11.5, color=MUTED)
    note(s, "실제 파일에서는 metric 5개가 모두 풀어져 있음 — 슬라이드는 요약 표기. 초록 줄이 곧 실험 설계.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "diff — 두 모델의 차이는 한 줄", "실험 설계가 곧 diff입니다")
    code_block(s, 0.55, 2.0, 5.9, 1.85, [
        [("SPN Shared2 {", "E8EDF2")],
        [(" place Up(tokens=2);  place Down(tokens=0);", "E8EDF2")],
        [(" place Repairman(tokens=1);", "E8EDF2")],
        [(" ... (전이·metric·main 모두 동일)", "8FA8BC")],
    ], size=10.5, title="shared2_r1.mry — 인력 1")
    code_block(s, 6.75, 2.0, 6.05, 1.85, [
        [("SPN Shared2R2 {", "E8EDF2")],
        [(" place Up(tokens=2);  place Down(tokens=0);", "E8EDF2")],
        [(" place Repairman(tokens=2);", "7FD1A8")],
        [(" ... (전이·metric·main 모두 동일)", "8FA8BC")],
    ], size=10.5, title="shared2_r2.mry — 인력 2 (초록 줄만 변경)")
    rect(s, 0.55, 4.2, 12.25, 1.15, fill=GTINT, round_=0.05)
    tx(s, 0.85, 4.42, 11.7, 0.8,
       "diff 한 줄 = 비교 실험 하나 — “Repairman의 tokens 1→2”가 곧 7장의 비교 설계이고, 34장의 개선량 표로 되돌아옵니다.\n"
       "GUI라면 Place Properties의 Marking 한 칸(22장)이 같은 역할을 합니다.",
       size=13, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.6, 12.2, 0.9,
       "재현성 — 어떤 줄이 달라서 어떤 숫자가 달라졌는지 파일로 남습니다. 이것이 설계 비교를 CLI(.mry)로 기록하는 이유입니다.\n"
       "두 파일의 실행 결과는 31–32장, 개선량은 34장에서 나란히 놓습니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "모델명·태그(r1/r2)도 다르지만 구분용. '의미 있는 diff는 한 줄'임을 못박는 장.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "실행 창 미리보기 — Stationary Analysis", "7–8회차에 쓴 창, 오늘은 두 번 돌립니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig88_stationary_window.png", 0.7, 2.0, 4.3, 4.4)
    tx(s, 0.7, 6.5, 4.3, 0.3, "Stationary Analysis 창 (공식 매뉴얼 Figure 88)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["요소", "오늘 값", "설명"],
        ["Method", "Direct - GTH", "direct(직접법) — CLI의 method=\"direct\""],
        ["Run / Close", "Run", "r1 모델, r2 모델 순서로 두 번"],
        ["Experiment", "체크 안 함", "37–39장에서 체크하고 시연"],
        ["Options", "Error 1e-7", "기본값 그대로 사용"],
        ["Results", "창 하단 영역", "metric 5종의 값이 갱신됨(36장)"],
    ]
    tbl(s, 5.45, 2.15, 7.4, rows, col_w=[1.5,1.9,4.0], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 5.45, 5.75, 7.35, 0.8,
       "8회차와 같은 창입니다 — 오늘 새로운 것은 창이 아니라\n같은 절차를 두 모델에 반복하고 차이를 읽는 일입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "Iterative-Gauss-Seidel은 큰 상태공간용 — 오늘 CTMC 크기 3으로 direct면 충분. Experiment 체크박스 위치를 미리 짚어 두기.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "조작 정리와 전환", "여기까지 만든 것 — 이제 숫자를 받습니다")
    rows = [
        ["구성", "설정", "비고"],
        ["모델 r1", "4·8회차 파일 그대로 (Repairman=1)", "기준 모델"],
        ["모델 r2", "Repairman Marking 1→2, 다른 이름 저장", "비교 모델 — diff 한 줄"],
        ["구조 검증", "토큰 보존(장비 2·인력 r), Token Game 순서 동일", "18·24장"],
        ["해석 계획", "stationary direct × 2회, 지표 5종", "기준값 대기 (15·16장)"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.5,3.9,2.5], size=12, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 5.3, 7.9, 0.8,
       "남은 질문은 하나 — 실제로 0.991736이 나오는가, 그리고 개선량은 손계산과 같은가.",
       size=14, bold=True, color=INK, leading=1.3)
    stat(s, 8.8, 2.3, 4.0, "+0.008129", "예약된 개선량 — 실행값과 대조합니다", color=AMBER, size=30, lsize=13)
    rect(s, 8.8, 4.1, 4.0, 1.9, fill=TINT, round_=0.05)
    tx(s, 9.05, 4.3, 3.5, 1.55,
       "다음 장부터 —\n① CLI 실행 방법\n② r1·r2 결과 표 두 장\n③ 기준값 대조\n④ 개선량 표와 해석",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "약 55분 경과. 조작 5분이면 끝 — 이후 실행·해석에 집중.")

# ---------- E. 실행과 결과 ----------
def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "E", "실행 방법", "두 모델을 같은 방식으로 — 한 줄 명령")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.0, 7.3, 2.75, [
        [("$ java -jar Mercury6.2.jar -cli shared2_r1.mry", "8FA8BC")],
        [("$ java -jar Mercury6.2.jar -cli shared2_r2.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,r1,0,0.9836065496881906,1.8032786744283493,", "E8EDF2")],
        [("  0.8196721247401588,0.16393442494803176,0.016393450311809436", "E8EDF2")],
        [("RESULT,r2,0,0.9917355332818464,1.8181818110167185,", "E8EDF2")],
        [("  0.826446277734872,0.1652892555469744,0.008264466718153545", "E8EDF2")],
    ], size=10.5, title="실행 명령과 출력 (stdout 원본)")
    tx(s, 8.15, 2.15, 4.7, 2.6,
       "패키지 실행기 —\n\n"
       "  python3 run_sample.py\n\n"
       "두 모델을 실행하고 기준값 4종과\nπ₀ 반감을 자동 대조합니다.\n원본 stdout은 results/에 보존.",
       size=13, color=TEXT, leading=1.45)
    rect(s, 0.55, 5.05, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.25, 11.7, 0.95,
       "출력 형식 — RESULT,태그,시각(0=정상상태),P{#Up>0},E{#Up},π₂,π₁,π₀.\n"
       "두 실행의 명령·옵션은 완전히 같습니다 — 다른 것은 입력 파일 한 줄뿐(27장). 이것이 통제된 비교의 실행 모습입니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "강의실에서는 run_sample.py 실행 화면 + results/stdout 파일 열기로 충분.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "E", "실행 결과 ① — 인력 1 (기준)", "실제 출력값 · models/shared2_r1.mry")
    chip(s, 0.55, 1.62, "실행값")
    r = _read_result("shared2_r1")
    rows = [
        ["지표", "식", "실측값 (stdout 원본)", "6자리"],
        ["가용도", "P{#Up>0}", f"{r['up1']!r}", f"{r['up1']:.6f}"],
        ["평균 작동 대수", "E{#Up}", f"{r['eup']!r}", f"{r['eup']:.6f}"],
        ["π₂ (2대 작동)", "P{#Up=2}", f"{r['p2']!r}", f"{r['p2']:.6f}"],
        ["π₁ (1대 작동)", "P{#Up=1}", f"{r['p1']!r}", f"{r['p1']:.6f}"],
        ["π₀ (전원고장)", "P{#Up=0}", f"{r['p0']!r}", f"{r['p0']:.6f}"],
    ]
    tbl(s, 0.55, 1.95, 7.8, rows, col_w=[1.7,1.4,3.4,1.3], size=11.5, row_h=0.5, bold_col0=True)
    code_block(s, 8.6, 1.95, 4.2, 1.75, [
        "EIC",
        "RESULT,r1,0,0.9836065496881906,",
        "  1.8032786744283493,0.8196721247401588,",
        "  0.16393442494803176,0.016393450311809436",
    ], size=9.5, title="stdout 원본 (한 줄)")
    tx(s, 8.6, 3.95, 4.2, 1.5,
       "4·8회차 결과와 같은 값입니다 —\n같은 모델·같은 방법이므로\n재현됩니다. 오늘은 이 표가\n비교의 '기준 열'입니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.15, 7.8, 1.0,
       "읽는 법 — π 세 값을 세로로 읽으면 정상상태에서 시간의 81.97%는 2대 모두 작동,\n16.39%는 1대만 작동, 1.64%는 전원 고장입니다. 가용도 0.983607 = 1 − 0.016393.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "실측값 표기 규칙(계획서): 표는 원본 전체 자릿수 + 6자리 반올림 병기, 코드블록은 원본 그대로.")

def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 결과 ② — 인력 2 (비교)", "실제 출력값 · models/shared2_r2.mry")
    chip(s, 0.55, 1.62, "실행값")
    r = _read_result("shared2_r2")
    rows = [
        ["지표", "식", "실측값 (stdout 원본)", "6자리"],
        ["가용도", "P{#Up>0}", f"{r['up1']!r}", f"{r['up1']:.6f}"],
        ["평균 작동 대수", "E{#Up}", f"{r['eup']!r}", f"{r['eup']:.6f}"],
        ["π₂ (2대 작동)", "P{#Up=2}", f"{r['p2']!r}", f"{r['p2']:.6f}"],
        ["π₁ (1대 작동)", "P{#Up=1}", f"{r['p1']!r}", f"{r['p1']:.6f}"],
        ["π₀ (전원고장)", "P{#Up=0}", f"{r['p0']!r}", f"{r['p0']:.6f}"],
    ]
    tbl(s, 0.55, 1.95, 7.8, rows, col_w=[1.7,1.4,3.4,1.3], size=11.5, row_h=0.5, bold_col0=True)
    code_block(s, 8.6, 1.95, 4.2, 1.75, [
        "EIC",
        "RESULT,r2,0,0.9917355332818464,",
        "  1.8181818110167185,0.826446277734872,",
        "  0.1652892555469744,0.008264466718153545",
    ], size=9.5, title="stdout 원본 (한 줄)")
    tx(s, 8.6, 3.95, 4.2, 1.5,
       "10장 예측의 답 — 0.991736으로\n0.99를 돌파(②). 개선량은\n+0.008로 '소폭'이기도 합니다.\n둘 다 참인 것을 다음 장에서\n정확히 대조합니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.15, 7.8, 1.0,
       "읽는 법 — 2대 모두 작동 82.64%(+0.68%p), 전원고장 0.83%(−0.81%p).\nπ₂와 π₀가 서로 주고받은 만큼 가용도가 오른 구조입니다. π₁은 거의 그대로(0.1639→0.1653).",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "π₁ 변화가 작다는 관찰이 41장 예측의 씨앗 — 개선은 π₀→π₂ 이동이 주도.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "기준값 대조 — 손계산 vs 실행", "오늘 결과 검증 ①: 인력 2 모델")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값 (14–15장)", "실제 실행값 (Mercury)", "절대 오차"],
        ["π₂ = P{#Up=2}", "0.826446 (=100/121)", "0.826446277734872", "< 3×10⁻⁷"],
        ["π₁ = P{#Up=1}", "0.165289 (=20/121)", "0.1652892555469744", "< 3×10⁻⁷"],
        ["π₀ = P{#Up=0}", "0.008264 (=1/121)", "0.008264466718153545", "< 5×10⁻⁷"],
        ["가용도 P{#Up>0}", "0.991736 (=120/121)", "0.9917355332818464", "< 5×10⁻⁷"],
        ["평균 작동 E{#Up}", "1.818182 (=220/121)", "1.8181818110167185", "< 2×10⁻⁷"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[2.5,2.9,3.6,1.6], size=12, row_h=0.54, bold_col0=True)
    tx(s, 0.55, 5.0, 12.2, 0.5,
       "확인 — 다섯 지표 모두 손계산과 소수 6자리 일치. 오차 크기는 direct 해석의 정밀도(10⁻⁷)와 같은 자릿수입니다.",
       size=14, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 0.55, 5.55, 12.2, 1.0,
       "검산 관례(계획서) — 기준값과 절대 오차를 기록하고, 오차의 출처(여기서는 수치해석 정밀도)를 밝힙니다.\n"
       "인력 1 모델도 같은 방식으로 대조합니다: 0.983607 / 1.803279 / (0.819672, 0.163934, 0.016393) — 4·8회차 결과와 동일.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'유도→실행→일치' 사이클의 완성 장. 인력 1 대조는 구두로 충분(16장 표에 이미 있음).")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "개선량 표", "설계 질문의 답 — 실행값 기반")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "인력 1 (실측)", "인력 2 (실측)", "개선량", "비고"],
        ["가용도 P{#Up>0}", "0.9836065496881906", "0.9917355332818464", "+0.008129", "98.3607% → 99.1736%"],
        ["평균 작동 E{#Up}", "1.8032786744283493", "1.8181818110167185", "+0.014903대", "장비 2대 중 평균"],
        ["π₀ 전원고장", "0.016393450311809436", "0.008264466718153545", "×0.504 (반감)", "61/121 — 정확히 이 비율"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[2.2,2.7,2.7,1.7,2.6], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.4, 12.2, 0.5,
       "개선량은 실측값끼리의 차이로 계산합니다 — 손계산(17장)과 같은 값이 나와야 합니다(나옵니다).",
       size=14, bold=True, color=INK)
    bullets(s, 0.62, 5.0, 12.0, 1.6, [
        ("단위를 함께", "가용도는 비율(+0.81%p), E{#Up}는 대수(+0.0149대) — 숫자만 쓰면 잘못 읽힙니다"),
        ("π₁은 거의 불변", "0.163934 → 0.165289 (+0.0014) — 개선은 π₀→π₂ 이동이 주도"),
    ], size=13, gap=8)
    note(s, "17장 손계산 개선량과 동일 — 예약→확인 완료. 표 양식이 과제 보고서의 개선량 섹션.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "개선량 해석 — 0.008 은 큰가 작은가", "단위를 바꿔 읽으면 체감이 생깁니다")
    cards = [
        ("연간 추가 가동", "+130.6 h/년", "E{#Up} 개선 0.014903대 × 8760h\n— 장비 한 대 치의 연 가동시간이\n좀 더 늘어나는 규모", PRIMARY),
        ("전원고장 시간", "143.6 → 72.4 h/년", "π₀ × 8760h — 둘 다 켜진 시간이\n없는 시간이 절반으로 줄었습니다", ACCENT),
        ("비율로 보면", "+0.81 %p", "98.36% → 99.17%. '두 배 인력에\n0.8%포인트' — 개선은 분명,\n크기는 조용합니다", AMBER),
    ]
    for i, (t, v, d, c) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 2.0, 3.9, 2.9, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        tx(s, x+0.25, 2.2, 3.4, 0.35, t, size=13.5, bold=True, color=MUTED)
        tx(s, x+0.25, 2.6, 3.45, 0.5, v, size=21, bold=True, color=c, font=F)
        tx(s, x+0.25, 3.3, 3.5, 1.4, d, size=11.5, color=MUTED, leading=1.3)
    rect(s, 0.55, 5.25, 12.25, 1.25, fill=ATINT, round_=0.05)
    tx(s, 0.85, 5.45, 11.7, 0.9,
       "해석의 규칙 — 개선량은 반드시 둘 이상의 단위(비율·시간·비용)로 읽어야 판단이 됩니다.\n"
       "SLA가 '가동 99% 이상'이라면 이 0.81%p가 합격·불합격의 차이입니다(43장). 그렇지 않다면 인력 비용과 비교할 일입니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "파생 계산 관례: 연 환산값은 실측 π·E 값에 8760h를 곱한 계산값 — stdout에는 없는 수치임을 기록에 남깁니다")
    note(s, "8760h=365일. 130.6h=0.014903×8760, 143.6h=0.016393×8760, 72.4h=0.008264×8760. 판정은 43장.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "GUI에서 같은 실행 — metric 갱신 확인", "Run 뒤에는 그림 영역에 값이 표시됩니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig90_stationary_metric_updated.png", 5.35, 1.95, 7.45, 3.3)
    tx(s, 5.35, 5.3, 7.45, 0.3, "Stationary Analysis 후 metric이 갱신된 모습 (공식 매뉴얼 Figure 90)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["보이는 것", "설명"],
        ["Metric: Availability\n0.9803921568627451", "매뉴얼 예시 모델의 결과 —\n트리와 그림 아래에 갱신"],
        ["Definitions\nMTTF 1000 · MTTR 20", "파라미터를 정의로 뺀 예 —\n37장 Experiment의 재료"],
        ["우리 모델이면", "r2 실행 후 이 자리에\navail = 0.9917355332818464"],
    ]
    tbl(s, 0.55, 1.95, 4.5, rows, col_w=[2.0,2.5], size=11, row_h=0.78, bold_col0=True)
    tx(s, 0.55, 5.35, 4.5, 1.2,
       "CLI의 RESULT 줄과 GUI의 갱신 표시는\n같은 계산의 두 출력 — 기록에는\nstdout(31–32장)을 남기는 것이\n이 수업의 관례입니다.",
       size=12, color=MUTED, leading=1.35)
    note(s, "Figure 90은 매뉴얼 예시(MTTF 1000/MTTR 20) — 우리 값이 아님을 명확히. 0.980392=1000/1020.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "Experiment 준비 — Definition으로 변수화", "인력 수를 '값'이 아니라 '변수'로 만들면 스윕이 됩니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig56_definition_props.png", 0.7, 2.0, 4.7, 3.1)
    tx(s, 0.7, 5.2, 4.7, 0.3, "Definition Properties (공식 매뉴얼 Figure 56)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "예시 값", "의미"],
        ["Name", "R", "정의 이름 — 모델 곳곳에서 참조"],
        ["Value", "2", "디폴트 값 (오늘 r2에 해당)"],
        ["사용처", "Repairman marking = R", "Place Properties에서 R을 참조"],
    ]
    tbl(s, 5.85, 2.0, 7.0, rows, col_w=[1.3,2.3,3.4], size=12, row_h=0.6, bold_col0=True)
    rect(s, 5.85, 5.0, 7.0, 1.35, fill=GTINT, round_=0.05)
    tx(s, 6.1, 5.2, 6.5, 1.0,
       "오늘 우리 파일은 tokens=1 / tokens=2 로 값을 직접 적었습니다(27장 diff).\n"
       "대신 R이라는 정의를 만들어 marking=R 로 두면, 파일을 고치지 않고 R=1,2,3을\n돌려가며 실행할 수 있습니다 — 이것이 Experiment의 입력 재료입니다.",
       size=12, color=TEXT, leading=1.3)
    footer(s, "매뉴얼: “Definitions are useful to support experiments. In this case, by changing the value of a definition …”")
    note(s, "강사 시연용 준비 장. Definitions는 15회차(용량 파라미터)에서 정식 사용 — 오늘은 Experiment 소개용.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "Experiment 실행 — 파라미터 스윕", "인력 1→3을 한 번에 돌립니다 (강사 시연)")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig91_stationary_experiment.png", 0.7, 2.0, 4.4, 3.2)
    tx(s, 0.7, 5.3, 4.4, 0.3, "SPN Experiment 대화상자 (공식 매뉴얼 Figure 91)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드 (Figure 91)", "오늘 시연 값", "뜻"],
        ["Parameter", "R (definition)", "값을 바꿀 변수 — 인력 수"],
        ["Minimum / Maximum", "1 / 3", "R=1, 2, 3 을 차례로"],
        ["Type", "Linear", "등간격 증가"],
        ["Interval (step)", "1", "스텝 크기"],
        ["Metric", "avail (P{#Up>0})", "평가할 지표"],
    ]
    tbl(s, 5.55, 2.05, 7.3, rows, col_w=[2.3,2.3,3.1], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 5.55, 5.25, 7.25, 1.1,
       "실행 방법 — Stationary Analysis 창(28장)에서 Experiment 체크 → Run.\n"
       "끝나면 결과 표(Figure 92)와 그래프(Figure 93, 다음 장)가 나옵니다.\n"
       "우리의 CLI 두 파일 실행은 이 스윕 중 R=1, 2에 해당합니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "시연 안내 — 이 장과 다음 장의 화면은 매뉴얼 예시이며, 우리 값(R=1..3)으로는 강의 중 직접 실행해 봅니다")
    note(s, "Experiment는 GUI 전용 기능이라 CLI 기록이 없음 — '시연'임을 학생에게 명확히. R=3의 값은 41장에서 유도 예측.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "Experiment 결과와 그래프", "R을 1→3으로 돌리면 어떤 모양이 나올까")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig92_stationary_experiment_results.png", 0.55, 2.0, 6.1, 2.5)
    tx(s, 0.55, 4.55, 6.1, 0.3, "Experiment 결과 표 (공식 매뉴얼 Figure 92)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    px2, py2, iw2, ih2 = img_h(s, f"{FIG}/fig93_stationary_experiment_graph.png", 6.9, 2.0, 5.95, 2.5)
    tx(s, 6.9, 4.55, 5.95, 0.3, "Experiment 그래프 (공식 매뉴얼 Figure 93)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 0.55, 5.0, 12.2, 0.5,
       "읽어야 할 모양 — 파라미터(R)를 늘릴 때 지표(avail)가 어디까지 오르고 어디서 멈추는가.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.55, 12.2, 1.0,
       "우리 실험(R=1,2,3)의 예상 결과표는 — R=1: 0.983607, R=2: 0.991736, R=3: ?. \n"
       "R=3에서 그래프가 계속 오를까, 수평이 될까? 이 질문이 다음 장의 예측 문제입니다(정답은 41장).",
       size=13, color=TEXT, leading=1.35)
    note(s, "매뉴얼 그림은 다른 모델의 예시 — '표+그래프가 함께 나온다'는 형태만 보여줌. R=3 예측 장으로 바로 연결.")

# ---------- F. 비교·확장 ----------
def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "F", "예측 문제 — 인력 3명이면?", "오늘의 반전이 이 질문에 숨어 있습니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 1.1,
       "Q. Repairman 토큰을 3으로 늘리면 가용도는 얼마일까요?\n0.991736에서 더 오를까요, 그대로일까요?",
       size=20, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.95, 12.2, 1.4, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.18, 11.6, 0.95,
       "힌트 — 8장의 표를 다시 쓰세요. Repair의 총 수리율은 min(#Down, r)·μ.\n"
       "고장 건수 #Down이 가질 수 있는 최댓값은 장비 수가 결정합니다. 그 최댓값에서 min(3, #Down)은?",
       size=14.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.7, 12.2, 0.8,
       "π 비율 (1 : 0.2 : □)의 빈칸이 관건입니다 — 실측 없이 유도만으로 답합니다(41장).",
       size=13.5, color=MUTED)
    note(s, "정답: 그대로 0.991736. 빈칸은 0.01 — r≥2이면 0→1 수리율이 2μ로 포화. 학생 직관(더 오른다)과 충돌하는 지점.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "F", "예측 회수 — 2명이면 충분합니다", "세 번째 인력은 항상 유휴입니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.1, 6.3, [
        ("수리율의 상한", "고장 건수 ≤ 장비 수 = 2\nmin(2, 3)·μ = 2μ — r=2와 동일"),
        ("CTMC 불변 확인", "r=3의 전이율은 r=2와\n전부 같음 (12장 그림 그대로)"),
        ("π 도 같음", "π 비율 (1 : 0.2 : 0.01)\navail = 0.991736 그대로"),
        ("결론", "3명째는 수리할 고장이\n없어 대기 — 유휴 인력"),
    ], gap=1.05)
    rect(s, 7.25, 2.1, 5.55, 2.0, fill=GTINT, round_=0.06)
    tx(s, 7.5, 2.32, 5.05, 0.4, "유효 인력 = min(장비 수, 인력 수)", size=14.5, bold=True,
       color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.5, 2.8, 5.1, 1.2,
       "고장은 최대 2건(장비 2대)까지밖에 날 수 없으므로\n세 번째 인력이 수리에 참여할 일이 없습니다.\n"
       "Experiment 그래프(39장)의 R=2→3 구간은 수평이 됩니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 7.25, 4.3, 5.55, 1.7, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.5, 4.5, 5.1, 1.35,
       "설계적 결론 — 이 시스템에서 인력의 '최적'은 2명.\n"
       "한 명 더의 비용을 쓰려면 고장 건수 상한(장비 수)을\n늘리는 투자(장비 추가)와 함께여야 의미가 있습니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "실행 없이 유도로 답한 첫 사례 — 모델 구조(전이율 표)를 읽으면 예측이 공짜로 되는 경우가 있습니다")
    note(s, "이 회차의 백미. '인력 3' 모델을 실제로 만들지 않고 답하는 힘이 구조 읽기. 시간 남으면 r=3 실행으로 확인해도 좋음(값 동일).")

def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "그럼 언제 3명이 필요한가?", "장비 수를 늘리면 수리율 상한이 올라갑니다")
    chip(s, 0.55, 1.62, "모식도")
    _shared_net(s, 0.7, 2.1, sc=0.62, up=3, repairmen=3)
    tx(s, 0.7, 4.85, 3.65, 0.55, "장비 3대 · 인력 3명 —\n상태 #Up=0에서 총 수리율 3μ", size=12,
       bold=True, color=PRIMARY, align=PP_ALIGN.CENTER, leading=1.25)
    rows = [
        ["모델", "고장 최대 건수", "수리율 상한 min(N, r)·μ", "유휴 발생 조건"],
        ["장비 2 · 인력 2", "2건", "0.2 /h", "r ≥ 3 이면 유휴"],
        ["장비 3 · 인력 2", "3건", "0.2 /h (3건째 대기)", "r = 2 부족"],
        ["장비 3 · 인력 3", "3건", "0.3 /h", "r ≥ 4 이면 유휴"],
    ]
    tbl(s, 4.75, 2.15, 8.1, rows, col_w=[2.0,1.8,2.6,1.9], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 4.75, 4.65, 8.1, 1.5,
       "일반화 — 인력이 소용 있는 구간은 '동시 고장 가능 건수'까지입니다.\n"
       "장비 수 N과 인력 수 r의 균형(min(N, r))이 설계 공간의 두 축.\n"
       "장비 3대 모델은 Up 토큰만 3으로 바꾸면 됩니다 — 또 다른 한 줄 diff 실험입니다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "4회차 모델의 확장 경로 — 과제 ②에서 장비 3대·인력 3명 모델의 avail을 예측·실행합니다")
    note(s, "Up(tokens=3) 확장은 과제로. π 유도(3상태 이상)도 상세평형 같은 골격 — 도전 과제로 권장.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "목표 기준으로 결정하기", "개선량은 '목표'와 비교해야 판정이 됩니다")
    rows = [
        ["목표(예시 SLA)", "인력 1: 0.983607", "인력 2: 0.991736", "판정"],
        ["가용도 ≥ 98%", "달성", "달성", "r=1로 충분 — 추가 비용 불필요"],
        ["가용도 ≥ 99%", "미달 (98.36%)", "달성 (99.17%)", "r=2 선택 — 인력 1명의 가치 명확"],
        ["가용도 ≥ 99.5%", "미달", "미달 (99.17%)", "인력이 아니라 μ(수리 속도)를 올려야"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[2.6,2.3,2.3,4.4], size=12, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 4.5, 12.2, 0.5,
       "같은 데이터, 목표에 따라 결론이 달라집니다 — 그래서 개선량 표(34장)에 판정 문장이 필요합니다.",
       size=14.5, bold=True, color=INK)
    bullets(s, 0.62, 5.15, 12.0, 1.5, [
        ("판정의 3요소", "목푯값(99%), 실측값(0.991736), 판정(달성/미달) — 세 가지를 한 문장으로"),
        ("미달일 때의 다음 질문", "무엇을 바꿀까 — 인력 r(오늘) 외에 μ·λ(7회차)·장비 구성 등이 후보"),
    ], size=13, gap=8)
    note(s, "17·18회차 종합의 '목표 충족 후보 중 최소 비용 선택' 프레임의 예행. SLA 수치는 예시임을 명시.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "설계 비교의 관례 — 정리", "오늘 절차가 곧 보고서 양식입니다")
    steps = [
        ("① 질문", "“X를 바꾸면 Y는 얼마나?”\n단위까지 명확한 설계 질문"),
        ("② 설계", "바꾸는 것 1개 + 고정 목록\n(7장 표) — diff 한 줄로 구현"),
        ("③ 기준값", "손계산으로 먼저 예약\n(14–17장) 후 실행 대조(33장)"),
        ("④ 개선량", "실측 차이 + 단위 환산\n(34–35장) + 목표 판정(43장)"),
    ]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.3, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        tx(s, x+0.1, 2.5, 2.7, 0.4, t, size=15, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.18, 3.05, 2.56, 1.3, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.3)
        if i < 3:
            arrow(s, x+2.92, 3.3, x+3.14, 3.3, color=PRIMARY, w=2.0)
    rect(s, 0.55, 4.95, 12.25, 1.35, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.15, 11.7, 1.0,
       "기록 목록 — 비교 설계 표(25장) · 모델 diff(27장) · 결과 표 두 장(31–32장) · 대조표(33장) · 개선량 표(34장).\n"
       "이 다섯 가지가 파일로 남으면 누구나 같은 비교를 재현할 수 있습니다 — 다음 회차 과제 채점 기준입니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "17·18회차 종합 예제는 이 관례를 처음부터 끝까지 학생이 직접 수행하는 것으로 구성됩니다")
    note(s, "4단계 카드 = 오늘 덱의 목차 그 자체. 47장 확인 문제와 48장 한 줄이 이 관례를 요약.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "17회차 종합 예고 — 이 흐름의 확장판", "같은 질문, 처음부터 스스로")
    tx(s, 0.55, 1.8, 12.2, 0.9,
       "“수리 인력 한 명을 더 배치하면 가용도가 얼마나 바뀌는가?” — 17회차 종합 예제 ①의 질문은\n오늘과 같습니다. 차이는 처음부터 학생이 직접 만든다는 것.",
       size=14.5, bold=True, color=INK, leading=1.4)
    rows = [
        ["단계", "오늘 (9회차)", "17회차 종합"],
        ["모델", "4회차 파일 수정(토큰 1→2)", "빈 모델에서 직접 작성"],
        ["검증", "Token Game + 기준값 대조", "SPN View → Token Game → Metric → 실행을 한 흐름으로"],
        ["보고", "개선량 표(34장)", "기준·비교 가용도·평균 작동 대수 + 원인 설명(동시 수리)"],
    ]
    tbl(s, 0.55, 2.9, 12.2, rows, col_w=[1.3,4.3,6.0], size=12.5, row_h=0.62, bold_col0=True)
    tx(s, 0.55, 5.4, 12.2, 0.9,
       "18회차는 대기열 용량 선택 — '바꾸는 것 하나'가 인력 토큰에서 용량 파라미터로 바뀔 뿐\n같은 비교 골격입니다. 오늘의 관례(44장)가 두 회차 내내 통합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "계획서 17·18회차 행 참조. '오늘 배운 것 = 종합의 재료'임을 못박아 동기 부여.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "완성 모델·입력값 요약", "다음 회차에 이 파일들로 이어갑니다")
    rows = [
        ["구성", "설정", "비고"],
        ["모델 r1", "Up=2, Down=0, Repairman=1 · delay 100/10 · InfiniteServer", "기준 — M/M/1//2"],
        ["모델 r2", "Repairman=2 (유일한 차이)", "비교 — M/M/2//2"],
        ["지표", "P{#Up>0}, E{#Up}, π₂, π₁, π₀", "stationary direct"],
        ["핵심 결과", "0.983607→0.991736 (+0.008129)", "E{#Up} +0.014903, π₀ 반감"],
        ["예측", "인력 3 = 인력 2 (유휴)", "min(2,r)·μ 포화 — 실측 없이 유도"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.4,4.3,2.4], size=11.5, row_h=0.56, bold_col0=True)
    _shared_net(s, 9.35, 1.95, sc=0.52, up=2, repairmen=2)
    rect(s, 8.95, 4.35, 3.9, 2.15, fill=TINT, round_=0.05)
    tx(s, 9.2, 4.55, 3.4, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.2, 4.98, 3.5, 1.45,
       "models/ shared2_r1.mry · shared2_r2.mry\nresults/ *_stdout.txt (실행 원본)\n         execution.json\nrun_sample.py (자동 대조 실행기)",
       size=10.5, color=TEXT, font=F, leading=1.4)
    tx(s, 0.55, 5.85, 8.15, 0.8,
       "다음 10회차 예고 — 같은 장비 한 대 모델로 '시간 t'의 질문(과도해석)과\n곡선을 적분한 기대 가동시간(누적 보상)을 구합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표 = 과제 '비교 실험 보고서' 양식. 파일명 그대로 제출하게 안내.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "9회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "47 / 48", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "인력을 3명으로 늘리면 가용도는?",
         "그대로 0.991736 — 고장은 최대 2건이라\n세 번째 인력은 유휴. min(2,r)·μ 포화(41장)."),
        ("Q2", "장비 3대·인력 2명에서 상태 #Up=0의\n총 수리율은?",
         "2μ = 0.2/h — min(3, 2)·0.1. 세 건째 고장은\n인력 반납을 기다립니다(42장)."),
        ("Q3", "E{#Up} 개선 +0.014903대를 연간으로\n풀면?",
         "약 +130.6h/년 (0.014903 × 8760h) — 장비\n한 대 치의 연 가동시간 규모(35장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "과제 ① Repair delay를 5h(μ=0.2)로 바꾼 r1·r2를 실행해 개선량 표 만들기  ·  과제 ② 장비 3대(Up tokens=3)·인력 3명 모델의 avail 예측·실행",
       size=12, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "과제 ①: μ를 올리면 π₀가 줄어 개선폭도 작아짐(예상 — 기준 π₀ 감소). 과제 ②: 상태가 4개(#Up=0,1,2,3) — 4상태 birth-death로 확장.")

def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "9회차 마무리 — 오늘의 한 줄", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "48 / 48", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.35, 11.6, 1.35,
       "“인력을 한 명 더 두는 가치는 정상상태 보상 하나로 답한다 —\n0.983607 → 0.991736 (+0.008129), 그리고 세 번째는 유휴.”",
       size=23, bold=True, color=WHITE, leading=1.35)
    items = [
        ("설계", "질문 형식 + 통제된 비교(고정 7항목)"),
        ("손계산", "π 비율 (1:0.2:0.01)/1.21 → 0.991736"),
        ("실행", "diff 한 줄(r1/r2) → 실측 대조 일치"),
        ("해석", "+0.008129 = 연 130.6h · π₀ 반감"),
        ("확장", "인력 3 = 인력 2 · 목표(99%)로 판정"),
    ]
    for i, (t, d) in enumerate(items):
        x = 0.9 + (i % 3)*3.95; y = 3.25 + (i//3)*1.6
        rect(s, x, y, 3.65, 1.3, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.22, y+0.18, 3.2, 0.35, t, size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.22, y+0.58, 3.25, 0.6, d, size=11, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.55, 11.6, 0.6,
       "다음 10회차 — 과도해석과 누적 보상: “10시간 뒤 작동 확률은? 첫 10시간의 기대 가동시간은?” (정상상태가 아니라 시간 t의 질문)",
       size=13, color=RGBColor(0xC7,0xD3,0xDE))
    note(s, "한 줄 요약 + 10회차 예고. '정상상태=장기 비율, 과도=시간 t' 구분이 다음 시간의 문을 여는 말.")
