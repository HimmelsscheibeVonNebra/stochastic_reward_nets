# -*- coding: utf-8 -*-
"""8회차 슬라이드 26–50번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from slides_a import R2, UP1, EUP, P2, P1, P0, _shared

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "Expression 입력 ② — 편집기", "P{#Up>0}을 실제로 적는 과정")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig55_expression_editor.png", 0.7, 2.05, 6.6, 4.3)
    tx(s, 0.7, 6.45, 6.6, 0.3, "Expression Editor (공식 매뉴얼 Figure 55)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["지표", "입력할 식", "확인"],
        ["up1", "P{#Up>0}", "공백 없음 · 괄호 짝"],
        ["eup", "E{#Up}", "E인지 P인지"],
        ["p2·p1·p0", "P{#Up=2} 등", "= 부호 방향"],
    ]
    tbl(s, 7.75, 2.2, 5.05, rows, col_w=[1.2,2.0,1.8], size=11.5, row_h=0.62, bold_col0=True)
    tx(s, 7.75, 5.0, 5.05, 1.5,
       "오타 체크 포인트 — ① # 빠뜨림(#Up → Up)\n② 공백 ③ 중괄호 짝. 식이 틀리면 실행 단계에서\n곧바로 오류로 드러나므로 5개 입력 후 바로\n한 번 실행해 보는 것이 빠릅니다(28장).",
       size=12, color=MUTED, leading=1.35)
    note(s, "강사 화면으로 하나 입력해 보이고 나머지 4개는 학생 실습. 실행 오류 메시지를 함께 보여주기.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "Definition — 상수는 이름으로", "규칙④(소수 금지)의 해결책")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig56_definition_props.png", 0.7, 2.05, 5.6, 3.9)
    tx(s, 0.7, 6.05, 5.6, 0.3, "Properties of Definitions (공식 매뉴얼 Figure 56)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["단계", "설명"],
        ["① Definition 버튼", "툴바 8번 — 이름·값 정의"],
        ["② 값 입력", "예: w = 0.5 (한 대 가중치)"],
        ["③ metric에서 사용", "E{w*#Up} — 리터럴 없이"],
    ]
    tbl(s, 6.5, 2.2, 6.3, rows, col_w=[1.9,4.0], size=12, row_h=0.6, bold_col0=True)
    tx(s, 6.5, 5.05, 6.3, 1.4,
       "왜 금지인가 — 소수 리터럴은 식 곳곳에 흩어져 오류를\n낳기 쉽습니다(17장 Figure 45 사례). Definition에\n이름으로 모아두면 값 변경도 한 곳에서 끝납니다.\n15·16회차(용량·민감도)의 준비 단계입니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "오늘 5개 지표엔 상수가 없어 Definition 불필요 — 그러나 9회차 과제(가중 지표)부터 필수. 미리 손맛.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "Stationary Analysis로 실행", "metric 5개를 한 번에 구합니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig88_stationary_window.png", 0.7, 2.0, 6.7, 4.35)
    tx(s, 0.7, 6.45, 6.7, 0.3, "Stationary Analysis 창 (공식 매뉴얼 Figure 88) — 7회차와 같은 창",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.75, 2.15, 5.05, 3.6, [
        ("Method", "direct(GTH) — 오늘 .mry의 선택"),
        ("Metric", "up1 → eup → p2 → p1 → p0 순서로 실행"),
        ("Run", "π를 구한 뒤 각 보상식을 π에 적용"),
        ("결과", "Value가 채워짌 — 다음 장 화면"),
    ], size=12.5, gap=11)
    note(s, "7회차 22장 창의 재사용 — 다른 점은 metric이 5개라는 것뿐. π는 한 번만 구하고 지표만 5번 계산됨.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "해석 후 — metric 값 갱신", "Value 필드에 결과가 들어옵니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig90_stationary_metric_updated.png", 0.7, 2.0, 6.7, 4.35)
    tx(s, 0.7, 6.45, 6.7, 0.3, "해석 후 Metric Properties의 Value 갱신 (매뉴얼 Figure 90)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["metric", "Value (실행값)"],
        ["up1 = P{#Up>0}", f"{UP1:.6f}"],
        ["eup = E{#Up}", f"{EUP:.6f}"],
        ["p2 / p1 / p0", f"{P2:.6f} / {P1:.6f} / {P0:.6f}"],
    ]
    tbl(s, 7.75, 2.2, 5.05, rows, col_w=[2.3,2.6], size=11.5, row_h=0.62, bold_col0=True)
    tx(s, 7.75, 5.05, 5.05, 1.4,
       "값 5개가 한 실행으로 채워집니다 — 각각 다른 보상이지\n서로 다른 π가 아닙니다.\n검산(합 1)은 다음 섹션 35장에서.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "'같은 π, 다른 보상'의 화면 증거. CLI의 stdout 한 줄이 이 5개 값과 동일 — 33장에서 대응.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "GUI와 CLI 대응", "metric 5개를 .mry로 쓰면")
    rows = [
        ["작업", "GUI", "CLI (.mry)"],
        ["지표 정의", "Metric Properties의 Name·Expression", "metric up1 = stationaryAnalysis(...)"],
        ["식 입력", "Expression Editor (25–26장)", "expression=\"P{#Up>0}\""],
        ["실행", "Stationary Analysis Run (28장)", "solve(Shared2, up1)"],
        ["결과 확인", "Value 필드 (29장)", "println RESULT 행"],
        ["기록", "스크린샷·복사", "stdout 파일 자동 보존"],
    ]
    tbl(s, 0.55, 1.95, 12.3, rows, col_w=[2.0,4.9,5.0], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.85, 12.3, 0.8,
       "오늘 실행값은 전부 CLI stdout 기준으로 읽습니다(32장~) — GUI에서 같은 값이 나오는지 대조하는 것도 좋은 실습입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "1회차 41장 이래의 관례 유지. metric 5개가 길어 보이지만 패턴은 하나 — 다음 장 전문에서 확인.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "조작 정리와 전환", "실행 앞 상태 점검")
    rows = [
        ["구성", "설정", "비고"],
        ["모델", "4회차 shared2 구조 그대로", "재사용 (21장)"],
        ["metric", "up1·eup·p2·p1·p0 5개", "정의표 (23장)"],
        ["방법", "stationaryAnalysis method=direct", "7회차와 동일"],
        ["기준값", "π = 50:10:1/61, 지표 60/61·110/61", "13–16장 유도"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[1.3,4.0,2.7], size=12.5, row_h=0.56, bold_col0=True)
    stat(s, 9.0, 2.2, 3.9, "1.803", "E{#Up} 예약값 = 110/61 — 실측 대조 대기", color=AMBER, size=34, lsize=13)
    tx(s, 9.0, 3.9, 3.9, 1.7,
       "그리고 P{#Up>0} = 60/61 = 0.983607.\n\n두 값이 실행 출력과\n어디까지 같은지 지금부터\n봅니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.5, 8.3, 0.9,
       "준비 끝 — .mry 전문을 먼저 읽고(32장) 실행값을 표로 읽습니다(33장~).\n검산 구조는 14장 보상표가 다 정해 두었습니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "약 100분 경과. E섹션은 표 읽기·검산 중심 — 조작은 이미 끝남.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실제 실행 — .mry 전문", "metric 5개가 전부입니다 (실제 파일)")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.7, 4.3, [
        [("SPN Shared2 {", "E8EDF2")],
        [(" place Up(tokens=2);", "7FD1A8")],
        [(" place Down(tokens=0);", "E8EDF2")],
        [(" place Repairman(tokens=1);", "7FD1A8")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down],", "E8EDF2")],
        [("   delay=100, serverType=\"InfiniteServer\");", "E8EDF2")],
        [(" timedTransition Repair(inputs=[Down,Repairman],", "E8EDF2")],
        [("   outputs=[Up,Repairman], delay=10,", "E8EDF2")],
        [("   serverType=\"InfiniteServer\");", "E8EDF2")],
        [(" metric up1 = stationaryAnalysis(method=\"direct\",", "7FD1A8")],
        [("   expression=\"P{#Up>0}\");", "7FD1A8")],
        [(" metric eup = stationaryAnalysis(method=\"direct\",", "7FD1A8")],
        [("   expression=\"E{#Up}\");", "7FD1A8")],
        [(" metric p2 = ... \"P{#Up=2}\";  metric p1 = ... \"P{#Up=1}\";", "7FD1A8")],
        [(" metric p0 = ... \"P{#Up=0}\";", "7FD1A8")],
        [("}", "E8EDF2")],
        [("main { up1 = solve(Shared2,up1); ... println(\"RESULT,r2,0,\"..up1..", "8FA8BC")],
        [("  ..\",\"..eup..\",\"..p2..\",\"..p1..\",\"..p0); }", "8FA8BC")],
    ], size=9, title="rewards2.mry (실제 파일 — 일부 요약)")
    tx(s, 8.5, 2.15, 4.35, 4.0,
       "읽는 법 —\n\n"
       "•  초록: 4회차와 다른/강조 부분\n    — Up 2토큰, Repairman 1토큰,\n      metric 5개\n"
       "•  E{#Up}가 metric 식에 직접\n    등장 — 보상의 문법\n"
       "•  main은 5개를 한 줄에 출력\n\n(전문은 models/rewards2.mry)",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "실제 파일과의 차이는 p2·p1·p0의 반복 패턴 요약뿐 — 전문은 models/에서 직접 열어 확인하게 안내.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "실행 방법과 출력", "한 줄 명령 — 결과 다섯 개")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.7, 3.0, [
        [("$ java -jar Mercury6.2.jar -cli rewards2.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,r2,0,0.9836065496881906,1.8032786744283493,", "E8EDF2")],
        [("  0.8196721247401588,0.16393442494803176,", "E8EDF2")],
        [("  0.016393450311809436", "E8EDF2")],
    ], size=10.5, title="실행 명령과 stdout 원본 (전체)")
    tx(s, 8.5, 2.15, 4.35, 3.4,
       "출력 순서 —\n\nup1, eup, p2, p1, p0\n(23장 정의표 순서)\n\n다섯 값이 한 줄에 —\n이것이 오늘의 데이터입니다.\nresults/rewards2_stdout.txt",
       size=12.5, color=TEXT, leading=1.4)
    rect(s, 0.55, 5.25, 12.3, 1.15, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.45, 11.8, 0.85,
       "관찰 — 앞의 두 값(0.9836…, 1.8032…)이 2장·5장에서 본 예고 값. 뒤의 세 값은 π 분포 — 합이 1이어야 합니다(35장).",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "stdout 원본 그대로 — 코드블록은 원본 전체 자릿수(계획서 규칙). 표에서는 6자리와 원본을 병기(34장).")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "실행 결과 표", "지표 5개 — 6자리와 원본 자릿수")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "실행값 (원본)", "6자리", "기준값(손)", "읽는 법"],
        ["up1 = P{#Up>0}", f"{UP1}", f"{UP1:.6f}", "60/61", "한 대 이상 작동 확률"],
        ["eup = E{#Up}", f"{EUP}", f"{EUP:.6f}", "110/61", "평균 작동 대수"],
        ["p2 = P{#Up=2}", f"{P2}", f"{P2:.6f}", "50/61", "풀가동 확률"],
        ["p1 = P{#Up=1}", f"{P1}", f"{P1:.6f}", "10/61", "반쪽가동 확률"],
        ["p0 = P{#Up=0}", f"{P0}", f"{P0:.6f}", "1/61", "완전정지 확률"],
    ]
    tbl(s, 0.55, 1.95, 12.3, rows, col_w=[1.9,2.7,1.2,1.0,2.6], size=11, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.7, 12.3, 0.9,
       "첫눈에 확인 — 6자리 열이 기준값 분수와 전부 일치합니다(60/61=0.983607, 110/61=1.803279, 50/61=0.819672 …).\n"
       "전체 자릿수 대조와 오차의 크기는 38장에서 정리합니다.",
       size=13.5, bold=True, color=INK, leading=1.35)
    footer(s, "데이터: results/rewards2_stdout.txt 원본 — 표의 원본 열이 그대로")
    note(s, "'6자리 일치'를 먼저 체감하게 하고 미세 오차는 38장으로 — 검산 리듬은 7회차와 동일.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "π 분포 그림과 합 검산", "세 막대가 전체입니다")
    chip(s, 0.55, 1.62, "실행값")
    x0, base, maxh = 1.15, 5.15, 2.7
    line(s, 0.9, base, 6.6, base, color=LINE, w=2.0)
    data = [("#Up=2", P2, PRIMARY), ("#Up=1", P1, ACCENT), ("#Up=0", P0, AMBER)]
    for i, (lab, v, c) in enumerate(data):
        h = v/0.85*maxh
        x = x0 + i*1.75
        rect(s, x, base-h, 1.15, h, fill=c, round_=0.04)
        tx(s, x-0.25, base-h-0.38, 1.65, 0.3, f"{v:.6f}", size=12.5, bold=True, color=c,
           font=F, align=PP_ALIGN.CENTER)
        tx(s, x-0.25, base+0.08, 1.65, 0.3, lab, size=13, bold=True, color=INK, align=PP_ALIGN.CENTER)
    tx(s, 0.9, 5.6, 5.9, 0.3, "π(실행값) — 세 marking의 장기 체류 비율", size=12,
       color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["검산", "계산", "값"],
        ["π 합", "p2 + p1 + p0", f"{P2+P1+P0:.6f} ✓"],
        ["부분합 = up1", "p2 + p1", f"{P2+P1:.6f} = up1 ✓"],
        ["가중합 = eup", "2·p2 + 1·p1", f"{2*P2+P1:.6f} = eup ✓"],
    ]
    tbl(s, 7.1, 2.15, 5.75, rows, col_w=[1.8,1.9,2.0], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 7.1, 4.6, 5.75, 1.8,
       "실행값끼리의 검산 — π 합은 1, 부분합은 up1,\n가중합은 eup과 정확히 같습니다.\n\n"
       "즉 metric 5개가 서로 모순 없음을 실행값\n자체로 확인했습니다 — 손계산 대조는 36–38장.",
       size=13, color=TEXT, leading=1.4)
    note(s, "π가 막대 3개로 얼마나 치우쳤는지(풀가동 82%) 시각화. 부분합·가중합 검산은 15·16장 손계산의 실행값 버전.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "검산 ① — P{#Up>0}", "부분합 vs 실행값")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "값", "출처"],
        ["π(#Up=2) × r₁", f"{P2:.9f} × 1", "실행값 p2"],
        ["π(#Up=1) × r₁", f"{P1:.9f} × 1", "실행값 p1"],
        ["부분합", f"{P2+P1:.9f}", "손 덧셈"],
        ["up1 실행값", f"{UP1:.9f}", "stdout"],
        ["차이", f"{abs((P2+P1)-UP1):.1e}", "—"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[2.3,2.6,1.6], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 8.4, 2.0, 4.4, 2.7, fill=GTINT, round_=0.05)
    tx(s, 8.65, 2.25, 3.9, 0.4, "15장 손계산 회수", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.65, 2.7, 3.95, 1.8,
       "기준값 60/61 = 0.983606557\n실행값     0.983606550\n\n→ 6자리 일치, 차이 ~8×10⁻⁹\n(38장에서 오차 정리)",
       size=12.5, color=TEXT, font=F, leading=1.4)
    tx(s, 0.55, 5.15, 7.6, 0.9,
       "구조 확인 — 실행값 p2·p1을 더한 값이 metric up1과 일치합니다.\n"
       "Mercury가 P{#Up>0}를 '부분합'으로 계산한다는 것을 실행값끼리 확인한 셈입니다.",
       size=13, bold=True, color=INK, leading=1.35)
    note(s, "부분합=지시보상 공식(7장)의 실측 검증. 오차 7.7e-9는 38장에서 direct 처리 잔여로 묶어 설명.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "검산 ② — E{#Up}", "가중합 vs 실행값")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "값", "출처"],
        ["2 × π(#Up=2)", f"2 × {P2:.9f} = {2*P2:.9f}", "실행값 p2"],
        ["1 × π(#Up=1)", f"1 × {P1:.9f} = {P1:.9f}", "실행값 p1"],
        ["0 × π(#Up=0)", f"0 × {P0:.9f} = 0", "실행값 p0"],
        ["가중합", f"{2*P2+P1:.9f}", "손 덧셈"],
        ["eup 실행값", f"{EUP:.9f}", "stdout"],
        ["차이", f"{abs((2*P2+P1)-EUP):.1e}", "—"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.9,3.0,1.4], size=12, row_h=0.5, bold_col0=True)
    rect(s, 8.4, 2.0, 4.4, 2.9, fill=GTINT, round_=0.05)
    tx(s, 8.65, 2.25, 3.9, 0.4, "16장 손계산 회수", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 8.65, 2.7, 3.95, 2.0,
       "기준값 110/61 = 1.803278689\n실행값     1.803278674\n\n→ 6자리 일치, 차이 ~1.4×10⁻⁸\n\n“2대 중 평균 1.803대 작동”",
       size=12.5, color=TEXT, font=F, leading=1.4)
    tx(s, 0.55, 5.75, 7.6, 0.9,
       "보상이 개수(r=#Up)일 때는 곱셈 후 합 — 8장 공식 E{r}=Σπ·r의 실측 검증입니다.\n"
       "같은 π에서 P{·}(36장)와 E{·}(오늘 장)이 다른 지표를 내는 구조를 두 검산으로 확정했습니다.",
       size=13, bold=True, color=INK, leading=1.35)
    note(s, "π×r 곱셈이 실행값과 정확히 맞물림 — 오늘의 중심 검증 완료. 남은 것: 기준값과의 미세 오차(38장).")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "기준값 대조표", "분수 기준값 vs direct 실행값")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["지표", "기준값(손)", "실행값(direct)", "절대 오차"],
        ["π(#Up=2)", "50/61 = 0.819672131", f"{P2}", f"{abs(50/61-P2):.1e}"],
        ["π(#Up=1)", "10/61 = 0.163934426", f"{P1}", f"{abs(10/61-P1):.1e}"],
        ["π(#Up=0)", "1/61 = 0.016393443", f"{P0}", f"{abs(1/61-P0):.1e}"],
        ["P{#Up>0}", "60/61 = 0.983606557", f"{UP1}", f"{abs(60/61-UP1):.1e}"],
        ["E{#Up}", "110/61 = 1.803278689", f"{EUP}", f"{abs(110/61-EUP):.1e}"],
    ]
    tbl(s, 0.55, 2.0, 12.3, rows, col_w=[1.7,3.0,3.6,1.6], size=11.5, row_h=0.54, bold_col0=True)
    tx(s, 0.55, 5.5, 12.3, 1.0,
       "판정 — 다섯 지표 모두 소수 6자리 일치. 오차 10⁻⁹~10⁻⁸은 7회차(2상태, 비트 일치)보다 큽니다 —\n"
       "3상태 이상에서 direct(GTH)의 내부 처리도 미세한 잔여를 남깁니다. 지표 해석에는 영향이 없는 크기입니다.\n"
       "오차 출처를 함께 쓰는 것이 검산 보고의 형식입니다(7회차 38장과 같은 양식).",
       size=13, color=TEXT, leading=1.4)
    note(s, "'direct=완벽'이라는 7회차 인상을 정교하게 수정하는 장 — 방법에도 잔여가 있음을 정직히 기록.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "해석 실행 화면 — Stationary", "GUI에서 같은 값을 읽는 법")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig88_stationary_window.png", 0.7, 2.0, 6.7, 4.35)
    tx(s, 0.7, 6.45, 6.7, 0.3, "Stationary Analysis 결과 영역 (매뉴얼 Figure 88)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    steps = [
        ("① metric 선택", "목록에서 up1 선택"),
        ("② Run", "π 계산 → 보상 적용"),
        ("③ 결과 읽기", f"{UP1:.6f} — stdout과 동일"),
        ("④ 나머지 4개", "eup·p2·p1·p0 반복"),
    ]
    y = 2.15
    for t, d in steps:
        tx(s, 7.75, y, 5.05, 0.35, t, size=13.5, bold=True, color=PRIMARY)
        tx(s, 7.75, y+0.35, 5.05, 0.5, d, size=12, color=MUTED, font=F, leading=1.2)
        y += 1.0
    tx(s, 7.75, 6.3, 5.05, 0.3, "GUI 5회 반복 = CLI 한 줄", size=12, bold=True, color=INK)
    note(s, "28장 창의 '결과 읽기' 확대판. 강사 화면에서 최소 1개 지표를 직접 Run해 값 일치를 보여줌.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "결과 해석 — 숫자의 의미", "0.9836과 1.803이 말하는 것")
    cards = [
        ("P{#Up>0} = 0.9836", "1,000시간 중 약 16.4시간은 완전 정지.\nSLA 관점의 '다운타임' 지표", PRIMARY),
        ("E{#Up} = 1.803", "2대를 두고도 평균 0.197대가 정지 — 0.182대는 수리 시간,\n0.015대는 인력 1명을 기다리는 몫(16장)", ACCENT),
        ("π(#Up=0) = 0.0164", "완전 정지는 1.6% — 드물지만 영업 손실이\n큰 사건. 확률은 작아도 관리 대상", AMBER),
    ]
    for i, (t, d, c) in enumerate(cards):
        y = 1.9 + i*1.35
        rect(s, 0.55, y, 12.3, 1.15, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
        tx(s, 0.85, y+0.14, 3.4, 0.4, t, size=15.5, bold=True, color=c, font=F)
        tx(s, 4.5, y+0.24, 8.1, 0.7, d, size=13, color=TEXT, leading=1.25)
    rect(s, 0.55, 6.05, 12.3, 0.85, fill=ATINT, round_=0.05)
    tx(s, 0.85, 6.22, 11.8, 0.55,
       "같은 실행, 세 가지 해석 — 어떤 보상을 정의했는지가 '무엇을 걱정할지'를 결정합니다. 그것이 보상 설계입니다.",
       size=13.5, bold=True, color=INK)
    note(s, "0.9836/1.803/0.0164를 각각 다른 이해관계자 언어로 번역 — 실무 보고의 첫 문장감을 기르는 장.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "결과 요약", "오늘 실행으로 확보한 사실")
    rows = [
        ["항목", "값", "근거"],
        ["π 분포 (2·1·0)", "50:10:1 / 61 — 실행 6자리 일치", "13·38장"],
        ["P{#Up>0}", f"{UP1:.6f} = 60/61", "36장"],
        ["E{#Up}", f"{EUP:.6f} = 110/61", "37장"],
        ["실행값 내부 검산", "합 1 · 부분합 = up1 · 가중합 = eup", "35장"],
        ["미세 오차", "10⁻⁹~10⁻⁸ (direct 잔여)", "38장"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[2.2,3.6,1.7], size=12, row_h=0.52, bold_col0=True)
    rect(s, 9.15, 1.95, 3.65, 3.5, fill=GTINT, round_=0.05)
    tx(s, 9.4, 2.2, 3.2, 0.4, "다음 질문", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.4, 2.65, 3.25, 2.6,
       "“가용도 0.9836 —\n목표 0.99에 못 미친다.\n어떻게 맞출까?”\n\n수리 인력을 2명으로\n늘리면? 9회차가 이\n질문을 다룹니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.55, 8.3, 0.9,
       "F섹션에서는 보상 정의를 바꿔 다른 지표를 얻는 연습(E{#Down})과 목표 기반 설계 이야기로 확장합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "E 마무리. 0.99 목표는 44장에서 본격화 — 학생에게 '지금 값으로 부족한 이유'를 먼저 추측하게 하기.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "보상을 바꾸면 — E{#Down}", "18장 예측의 회수")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["marking", "π (실행값)", "r′ = #Down", "π × r′"],
        ["#Up=2 (#Down=0)", f"{P2:.6f}", "0", "0"],
        ["#Up=1 (#Down=1)", f"{P1:.6f}", "1", f"{P1:.6f}"],
        ["#Up=0 (#Down=2)", f"{P0:.6f}", "2", f"{2*P0:.6f}"],
        ["합 = E{#Down}", "—", "—", f"{P1+2*P0:.6f}"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[2.2,1.8,1.4,1.6], size=12.5, row_h=0.52, bold_col0=True)
    steps_calc(s, 8.5, 2.2, 4.3, [
        ("보상표 경로", "Σ π·#Down\n= 0.163934 + 2×0.016393"),
        ("보존식 경로", "E{#Down} = 2 − E{#Up}\n= 2 − 1.803279"),
        ("두 경로 일치", "0.196721 = 12/61\n18장 예측 확정 o"),
    ], gap=1.15, size=12.5)
    tx(s, 0.55, 5.15, 7.6, 0.9,
       "같은 π에서 보상 열만 바꿔 새 지표를 얻었습니다 — 모델 수정 없이.\n"
       "직접 실행 확인은 과제 ③: .mry에 metric edown = … E{#Down} 한 줄을 추가해 실행하면 0.196721이 나옵니다.",
       size=13, bold=True, color=INK, leading=1.35)
    note(s, "18장 두 경로(보상표·보존식) 일치 확인. metric 추가 실습은 파일 한 줄 — 과제 부담 최소.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "지시 보상 vs 기대 보상 — 정리", "같은 π, 질문의 종류가 식을 고름")
    rows = [
        ["구분", "보상 r", "metric", "오늘 예", "답의 성격"],
        ["지시 (0/1)", "1{조건}", "P{조건}", "P{#Up>0}=0.983607", "확률 — 비율로 답"],
        ["기대 (대수)", "#개수", "E{식}", "E{#Up}=1.803279", "평균 — 대수로 답"],
        ["기대 (가중)", "w·개수", "E{w*개수}", "(9회차 과제)", "가중 점수 — Definition 필요"],
    ]
    tbl(s, 0.55, 2.0, 12.3, rows, col_w=[1.7,1.5,1.6,3.2,2.6], size=12, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.85, 12.3, 0.5,
       "선택 기준 — “~할 확률?”이면 P, “평균 ~?”이면 E. 질문을 소리 내어 읽으면 식이 정해집니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.45, 12.3, 1.0,
       "혼동 주의 — P{#Up>0}와 E{#Up>0}은 다릅니다. 후자는 0/1 점수의 평균이므로 결국 P{#Up>0}와 같은 값이지만,\n"
       "E{#Up}와 P{#Up>0}는 다른 지표입니다(1.803 vs 0.984). 무엇에 기대를 걸었는지가 항상 질문의 핵심입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'질문→식' 번역표의 최종판. E{#Up>0}=P{#Up>0} 사실은 언급만 — 확인문제 Q2(49장)로 점검.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "설계 질문 — 가용도 0.99", "지금 값으로는 부족합니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 0.8,
       "요구: P{#Up>0} ≥ 0.99.   현재: 0.983606.   어디를 바꿀 수 있을까?",
       size=20, bold=True, color=INK)
    opts = [
        ("수리 인력 2명", "완전정지·반쪽정지 모두 빨리 복구\nπ(#Up=0)·π(#Up=1) 감소 전망", "9회차 실측"),
        ("수리 시간 단축", "delay 10 → 5h. 인력은 그대로 1명\n수리율 0.1 → 0.2", "7회차 방법"),
        ("장비 3대 도입", "Up 토큰 2 → 3. 정비 비용 상승\nP{#Up>0}는 올라도 E{비용} 악화 가능", "17회차 확장"),
    ]
    for i, (t, d, tag) in enumerate(opts):
        x = 0.55 + i*4.2
        rect(s, x, 3.5, 3.9, 2.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, x+0.2, 3.7, i+1, fill=PRIMARY, size=13, d=0.34)
        tx(s, x+0.62, 3.66, 3.1, 0.4, t, size=14.5, bold=True, color=INK)
        tx(s, x+0.25, 4.2, 3.5, 1.1, d, size=12, color=MUTED, leading=1.3)
        tx(s, x+0.25, 5.4, 3.5, 0.3, "→ " + tag, size=11, bold=True, color=AMBER, font=F)
    tx(s, 0.55, 6.15, 12.3, 0.7,
       "같은 보상 지표(P{#Up>0})를 유지한 채 무엇을 바꿀지 고르는 것 — 이것이 9회차 '정상상태 보상으로 설계 비교'의 출발입니다.",
       size=13.5, bold=True, color=INK, leading=1.3)
    note(s, "정답 없는 설계 논의 — 방향 예측만. 9회차에서 인력 2명 실측(π 구조가 어떻게 바뀌는지)으로 회수.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "더 넓은 보상의 세계", "같은 문법으로 쓰는 다른 지표들")
    cards = [
        ("시간 누적 보상", "보상을 구간에 적분 — “첫 10시간의\n평균 가동시간” (10회차)", TINT, PRIMARY),
        ("등급별 서비스", "r = 2등급 점수 — “품질 가중 가용도”\nDefinition과 결합 (9회차 과제)", GTINT, ACCENT),
        ("비용 보상", "r = 정지 대수 × 시간당 손실 —\nMTTR 비용 모델 (17회차 종합)", ATINT, AMBER),
    ]
    for i, (t, d, tint, c) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 2.0, 3.9, 2.35, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.22, 3.4, 0.4, t, size=15, bold=True, color=c)
        tx(s, x+0.25, 2.75, 3.45, 1.4, d, size=12.5, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.75, 12.3, 1.55, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.95, 11.8, 1.2,
       "공통점 — 모두 “marking에 점수 → π(또는 시간)에 걸기”라는 오늘의 골격입니다. 연구 사례의 SLA 복구 지표(I-COA,\n"
       "1회차 9장)도 정확히 이 자리에서 출발합니다. 지표 설계 능력 = 모델링 능력의 절반입니다.",
       size=13.5, color=TEXT, leading=1.4)
    note(s, "오늘 문법이 어디까지 가는지 지도만 — 각 회차에서 실측과 함께 재등장.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "F", "정리 — π × r 골격", "오늘의 계산 세 단계")
    steps_calc(s, 0.55, 2.2, 5.7, [
        ("π 얻기", "stationaryAnalysis로 상태분포\n(0.819672, 0.163934, 0.016393)"),
        ("r 정의", "marking마다 점수 — 지시(0,1,1) 또는\n대수(0,1,2)"),
        ("합성", "P{#Up>0}=Σπ·r₁ = 0.983607\nE{#Up}=Σπ·r₂ = 1.803279"),
    ], gap=1.15)
    rect(s, 6.6, 2.2, 6.25, 2.0, fill=GTINT, round_=0.06)
    tx(s, 6.85, 2.42, 5.75, 0.4, "같은 π, 다른 질문", size=15, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 6.85, 2.9, 5.8, 1.2,
       "모델이 바뀌지 않아도 보상을 다시 정의하면 새 지표가 나옵니다.\n지표 설계가 곧 모델링 — SRN의 R이 일하는 방식.",
       size=13, color=TEXT, leading=1.35)
    tx(s, 6.6, 4.45, 6.25, 1.2,
       "검산 관례 — π·r 손계산과 실행값이 소수 6자리 일치(33장).\n이 다음 단계는 π를 바꾸는 것: 설계 비교(9회차).",
       size=13, color=MUTED, leading=1.35)
    note(s, "골격 요약 후 9회차로 연결. 'π를 바꾼다 = 모델/자원을 바꾼다' 구분 질문 던지면 좋음.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "완성 모델·결과 요약", "다음 회차에 이어질 것들")
    rows = [
        ["구성", "설정", "값"],
        ["모델", "2장비·1인력 (4회차 net)", "π 3종 실행"],
        ["지표 up1", "P{#Up>0}", f"{UP1:.7f}"],
        ["지표 eup", "E{#Up}", f"{EUP:.7f}"],
        ["검산", "π·r 손계산과 일치", "오차 < 1e-6"],
        ["문법", "Metric Properties — P{}, E{}", "괄호·공백 규칙"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.5,3.3,2.4], size=12, row_h=0.52, bold_col0=True)
    rect(s, 8.75, 1.95, 4.05, 3.0, fill=TINT, round_=0.05)
    tx(s, 9.0, 2.2, 3.55, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.0, 2.65, 3.6, 2.1,
       "models/ rewards2.mry\nresults/ rewards2_stdout.txt\n  · execution.json\nrun_sample.py — 자동 대조 5항목",
       size=11.5, color=TEXT, font=F, leading=1.45)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "다음 9회차 예고 — 같은 모델에서 인력만 1→2명. π가 바뀌면 보상 지표는 얼마나 좋아지는가?\n'지표 설계'에서 '설계 비교'로 — 가용도 0.983607이 0.991736까지 올라갑니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표의 값은 실측 그대로. 9회차 예고 수치는 계획서 기준값 인용.")

def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "G", "과제 안내", "예측을 먼저 적고 실행")
    tasks = [
        ("과제 ① — E{#Down}", "같은 모델에 metric을 하나 추가해 E{#Down}을 실행.\n2 − E{#Up} = 0.196721과 대조.", "예측 먼저"),
        ("과제 ② — 보상 바꾸기", "r(M) = #Down에 대한 π·r 손계산 후 실행값과 대조.", "표 제출"),
        ("과제 ③ — 지표 설계", "'고장 장비당 시간당 손실 5'일 때 기대 손실 rate의\n보상 정의를 쓰고 값 계산(π 표 활용).", "정의 유도"),
    ]
    for i, (t, d, tag) in enumerate(tasks):
        y = 1.85 + i*1.5
        rect(s, 0.55, y, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, 0.85, y+0.22, i+1, fill=PRIMARY, size=14, d=0.38)
        tx(s, 1.45, y+0.18, 3.9, 0.4, t, size=14.5, bold=True, color=INK)
        tx(s, 1.45, y+0.6, 8.2, 0.55, d, size=12, color=MUTED, leading=1.25)
        tx(s, 9.9, y+0.52, 2.6, 0.4, tag, size=11.5, color=AMBER, font=F)
    footer(s, "제출 — 모델 파일 변경분·stdout·π·r 검산표. metric 추가는 27장 절차 참조")
    note(s, "과제 1 정답 0.196721 — E{#Up}+E{#Down}=2 관계로도 검증 가능하다는 점 질문으로.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "8회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "π=(0.8197, 0.1639, 0.0164)일 때\nE{#Up}는?",
         "2·0.8197 + 1·0.1639 = 1.8033.\n보상 (0,1,2)와 π의 곱-합."),
        ("Q2", "P{#Up>0}와 E{#Up} 중 '한 대라도\n돌아가는 비율'인 것은?",
         "P{#Up>0} — 지시 보상 r=(0,1,1).\nE{#Up}는 평균 대수(기대 보상)."),
        ("Q3", "보상식에 0.5 같은 소수를 직접 쓰면?",
         "문법 오류 — 부동소수 리터럴 금지.\nDefinition에 값 정의 후 이름으로 참조."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5, "과제 ①·②·③(48장) 제출 — 검산표와 stdout 원본을 함께.",
       size=12, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q3은 매뉴얼 규칙(45/46장 그림) — Definition 소개는 짧게, 9회차에서 본격 사용.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 2.5, 8.0, 0.4, "SRN · MERCURY 실습 — 9회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.05, 10.8, 1.0, "다음 주제 — 정상상태 보상으로 설계 비교",
       size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.25, 10.0, 0.8,
       "수리 인력을 한 명 더 두면 π가 어떻게 바뀌고, 보상 지표는 얼마나 좋아질까.\n같은 골격(π×r)으로 설계 질문에 답합니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    note(s, "9회차 시작 시 이 덱의 33장(π·r 검산)을 다시 띄워 복습으로 연결.")

