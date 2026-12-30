# -*- coding: utf-8 -*-
"""7회차 슬라이드 26–50번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.util import Inches, Pt

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from slides_a import S10, S20, SC, _res

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "초기 marking을 바꿔도 π는?", "1회차 예측의 직접 확인")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig49_place_props.png", 0.7, 2.0, 5.0, 3.4)
    tx(s, 0.7, 5.55, 5.0, 0.3, "Place Properties — Up 0, Down 1로 변경 (매뉴얼 Figure 49)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["설정", "작동 시작", "고장 시작"],
        ["Up / Down marking", "1 / 0", "0 / 1"],
        ["transient t=10 (1회차)", "0.939352", "0.606481"],
        ["정상상태 π(Up)", "10/11", "10/11  ← 같음"],
    ]
    tbl(s, 6.1, 2.1, 6.7, rows, col_w=[2.3,2.0,2.4], size=12.5, row_h=0.6, bold_col0=True)
    tx(s, 6.1, 5.0, 6.7, 1.4,
       "해석 — transient는 시작에 따라 다르지만(1회차 50·51장) π는 같습니다.\n"
       "정상상태 질문에서 초기 marking은 답에 들어가지 않습니다(6장).\n"
       "실습으로 확인: marking을 바꾸고 Stationary Analysis 재실행.",
       size=13, color=TEXT, leading=1.35)
    note(s, "1회차 25장 예측('같아진다')의 π 버전 확인. transient 두 값은 1회차 50·51장 실측 인용.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "Transient와의 대조", "같은 모델, 두 해석 — 창에서의 차이")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig94_transient_window.png", 0.7, 2.0, 6.5, 4.3)
    tx(s, 0.7, 6.4, 6.5, 0.3, "Transient Analysis 창 (매뉴얼 Figure 94) — Time과 Precision",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["항목", "Transient", "Stationary"],
        ["물음", "t시간에 작동 확률?", "장기 작동 비율?"],
        ["필요 입력", "Time (관찰 시점)", "Method (direct/iterative)"],
        ["출력", "시점마다 값(곡선)", "값 하나"],
        ["관계", "t→∞ 극한", "그 극한 자체"],
    ]
    tbl(s, 7.55, 2.2, 5.25, rows, col_w=[1.1,2.1,2.2], size=11.5, row_h=0.62, bold_col0=True)
    tx(s, 7.55, 5.6, 5.25, 1.1,
       "오늘 곡선(36장)은 transient를 t=10..400까지\n돌린 것 — π에 접근해 가는 모습입니다.\nstationary는 그 접근을 건너뜁니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "9장 질문 구분표의 화면 버전. 'Time을 계속 키우는 것'과 '무한을 한 번에'의 실용적 차이.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", ".mry 전문 — steady_delay10", "stationaryAnalysis 문법이 전부입니다")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.7, 4.3, [
        [("SPN S10 {", "E8EDF2")],
        [(" place Up(tokens=1);", "E8EDF2")],
        [(" place Down(tokens=0);", "E8EDF2")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);", "E8EDF2")],
        [(" timedTransition Repair(inputs=[Down], outputs=[Up], delay=10);", "E8EDF2")],
        [(" metric availD = stationaryAnalysis(method=\"direct\",", "7FD1A8")],
        [("   expression=\"P{#Up=1}\");", "7FD1A8")],
        [(" metric availI = stationaryAnalysis(method=\"iterative\",", "7FD1A8")],
        [("   expression=\"P{#Up=1}\");", "7FD1A8")],
        [("}", "E8EDF2")],
        [("main {", "8FA8BC")],
        [(" d = solve(S10,availD);", "E8EDF2")],
        [(" i = solve(S10,availI);", "E8EDF2")],
        [(" println(\"RESULT,s10,0,\"..d..\",\"..i);", "E8EDF2")],
        [("}", "8FA8BC")],
    ], size=10, title="steady_delay10.mry (실제 파일 전문)")
    tx(s, 8.5, 2.15, 4.35, 4.0,
       "읽는 법 —\n\n"
       "•  모델 부분은 1회차와 동일\n    (Up·Down, 100/10)\n"
       "•  metric 두 개가 direct·iterative\n    각각 선언 (21장)\n"
       "•  time= 인자가 없다 — 무한을\n    한 번에 구한다는 뜻\n"
       "•  main은 두 값을 한 줄에 출력",
       size=12.5, color=TEXT, leading=1.4)
    footer(s, "파일: lectures/lecture07/models/steady_delay10.mry — 실행 결과는 33장")
    note(s, "transient와 diff 하면 metric 두 줄만 다름 — 6회차 .mry와 나란히 떠올리게.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", ".mry — delay20과 곡선용", "한 줄 diff가 곧 실험 설계")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.7, 2.3, [
        [("SPN S20 {", "E8EDF2")],
        [(" place Up(tokens=1);  place Down(tokens=0);", "E8EDF2")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down], delay=100);", "E8EDF2")],
        [(" timedTransition Repair(inputs=[Down], outputs=[Up], delay=20);", "7FD1A8")],
        [(" metric availD = stationaryAnalysis(method=\"direct\", ...", "E8EDF2")],
        [("  (metric·main은 steady_delay10과 동일 — 이름만 S20/s20)", "8FA8BC")],
    ], size=10, title="steady_delay20.mry — 초록 줄만 변경")
    code_block(s, 0.55, 4.5, 7.7, 2.0, [
        [("SPN C10 { ... metric a = transientAnalysis(time=evalTime,", "E8EDF2")],
        [("   expression=\"P{#Up=1}\"); }", "E8EDF2")],
        [("SPN C20 { ... delay=20 ... }   // 두 SPN, 같은 골격", "E8EDF2")],
        [("for evalTime in [10.0,25.0,50.0,75.0,100.0,150.0,200.0,", "8FA8BC")],
        [("  250.0,300.0,400.0] { ... println(\"RESULT,sc,\"..t..\",\"..x..\",\"..y); }", "8FA8BC")],
    ], size=10, title="steady_curve.mry — 곡선용 (요약)")
    tx(s, 8.5, 2.15, 4.35, 4.2,
       "세 파일의 역할 —\n\n"
       "•  steady_delay10: π 두 방법\n•  steady_delay20: 비교 모델 π\n•  steady_curve: t=10..400에서\n    두 모델의 접근 곡선(transient)\n\n"
       "GUI라면 delay 한 줄 고치고\n같은 창에서 Run — 세 번.\nCLI는 세 파일로 기록을 남깁니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "2회차 39장(diff=실험설계) 패턴의 재등장. 곡선 데이터가 36장 차트의 재료.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "GUI와 CLI 대응", "같은 일을 두 경로에서")
    rows = [
        ["작업", "GUI", "CLI (.mry)"],
        ["π 계산(direct)", "Stationary 창 → Method direct → Run", "metric … method=\"direct\""],
        ["π 계산(iterative)", "Method만 iterative로 변경", "metric … method=\"iterative\""],
        ["delay 10→20", "Timed Transition Properties 한 줄", "delay=20 한 단어"],
        ["곡선 t=10..400", "Time을 10번 바꿔 Run", "for evalTime in [...]"],
        ["기록", "스크린샷·직접 복사", "stdout 파일 자동 보존"],
    ]
    tbl(s, 0.55, 1.95, 12.3, rows, col_w=[2.3,4.9,4.6], size=12, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.85, 12.3, 0.8,
       "이 수업의 관례 — 화면으로 배우고(22–25장), CLI로 실행 기록을 남깁니다(32장).\n"
       "두 경로의 결과는 같은 계산이므로 같은 수가 나와야 합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "1회차 41장 원칙의 재확인. 결과 비교(33장 이상)는 전부 CLI stdout 기준.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "조작 정리와 전환", "실행 앞 상태 점검")
    rows = [
        ["구성", "설정", "비고"],
        ["모델", "1회차 구조 그대로 (Up·Down 100/10)", "재사용 — 새 그림 없음"],
        ["metric", "availD(direct) · availI(iterative)", "식은 둘 다 P{#Up=1}"],
        ["비교 모델", "Repair delay 20", "한 줄 diff (29장)"],
        ["기준값", "π = 10/11 · 5/6", "14·16장 유도"],
    ]
    tbl(s, 0.55, 1.95, 8.0, rows, col_w=[1.4,3.9,2.7], size=12.5, row_h=0.56, bold_col0=True)
    stat(s, 9.0, 2.2, 3.9, "10/11", "수리 10h의 π(Up) — 실측 대조 대기", color=AMBER, size=34, lsize=13)
    tx(s, 9.0, 3.9, 3.9, 1.6,
       "그리고 5/6(수리 20h).\n\n직접 계산한 두 값이\nMercury 출력과 몇 자리에서\n만나는지 지금부터 봅니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.5, 8.0, 0.9,
       "예측(18장)을 다시 확인 — 수리 2배 지연의 효과는 5/6 = 0.833333,\n약 −7.6 포인트. 실행값이 이를 따르는지 봅니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "약 100분 경과. E섹션(실행·해석)으로 전환.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 방법", "세 파일 한 줄 명령")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 1.95, 7.7, 3.2, [
        [("$ java -jar Mercury6.2.jar -cli steady_delay10.mry", "8FA8BC")],
        [("$ java -jar Mercury6.2.jar -cli steady_delay20.mry", "8FA8BC")],
        [("$ java -jar Mercury6.2.jar -cli steady_curve.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,s10,0,0.9090909090909091,0.9090909090908862", "E8EDF2")],
        [("RESULT,s20,0,0.8333333333333334,0.8333333333332997", "E8EDF2")],
        [("RESULT,sc,10,0.9393519480000001,0.9248019770000001", "E8EDF2")],
        [("  ...  (sc는 총 10개 시점)", "8FA8BC")],
    ], size=10.5, title="실행 명령과 출력")
    tx(s, 8.5, 2.15, 4.35, 3.4,
       "출력 형식 —\n\nRESULT,s10,0,direct,iterative\nRESULT,s20,0,direct,iterative\nRESULT,sc,t,delay10,delay20\n\n세 stdout 원본이\nresults/에 보존돼 있습니다.",
       size=12.5, color=TEXT, leading=1.4)
    rect(s, 0.55, 5.45, 12.3, 1.0, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.62, 11.8, 0.75,
       "눈여겨볼 자리 — s10·s20의 두 값(direct·iterative)이 거의 같지만 끝자리가 다릅니다.\n"
       "그 차이의 크기를 다음 두 장에서 측정합니다.",
       size=13, color=TEXT, leading=1.3)
    note(s, "실행은 패키지 run_sample.py가 재현. 강의장에서는 stdout 파일을 열어 바로 읽게.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "실행 결과 ① — 수리 10h", "π(Up) = P{#Up=1} · 실제 출력값")
    chip(s, 0.55, 1.62, "실행값")
    d10, i10 = S10[0][1], S10[0][2]
    rows = [
        ["방법", "실행값 (stdout 원본)", "기준값 10/11", "절대 오차"],
        ["direct (GTH)", f"{d10}", "0.9090909090909091", f"{abs(d10-10/11):.1e}"],
        ["iterative (Gauss-Seidel)", f"{i10}", "0.9090909090909091", f"{abs(i10-10/11):.1e}"],
        ["direct − iterative", f"{d10-i10:.1e}", "—", "—"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[2.4,2.9,2.0,1.3], size=11.5, row_h=0.56, bold_col0=True)
    stat(s, 9.15, 2.15, 3.7, "0.909090", "π(Up) = 10/11 — 1회차 수렴값과 같은 수",
         color=PRIMARY, size=30, lsize=13)
    tx(s, 9.15, 3.8, 3.7, 2.4,
       "판정 —\n\n• direct: 기준값과 float 비트\n  하나까지 일치(오차 0)\n• iterative: 2.3×10⁻¹⁴ 차이\n  — 허용오차에서 멈춘 잔여\n\n6자리 반올림 0.909091 —\n1회차 t=200h 관찰값(0.909091003)과\n같은 수로 수렴했던 그 값.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.6, 8.3, 1.6,
       "해석 — direct의 오차 0.0은 프로그램 버그가 아니라 2상태 소거가 정확하기 때문입니다.\n"
       "iterative의 2.3×10⁻¹⁴는 반복 종료 조건이 남긴 값 — 실무에서 무시 가능한 크기입니다(35장).\n"
       "즉 “손계산 10/11 = Mercury 0.9090909090909091” — 계산과 실행이 만났습니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "기준값 열은 14장 유도, 실행값 열은 stdout 원본 전체 자릿수 — 구분 규칙(계획서) 준수.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "실행 결과 ② — 수리 20h", "18장 예측의 회수")
    chip(s, 0.55, 1.62, "실행값")
    d20, i20 = S20[0][1], S20[0][2]
    rows = [
        ["방법", "실행값 (stdout 원본)", "기준값 5/6", "절대 오차"],
        ["direct (GTH)", f"{d20}", "0.8333333333333334", f"{abs(d20-5/6):.1e}"],
        ["iterative (Gauss-Seidel)", f"{i20}", "0.8333333333333334", f"{abs(i20-5/6):.1e}"],
        ["direct − iterative", f"{d20-i20:.1e}", "—", "—"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[2.4,2.9,2.0,1.3], size=11.5, row_h=0.56, bold_col0=True)
    stat(s, 9.15, 2.15, 3.7, "0.833333", "π(Up) = 5/6 — 예측과 일치", color=ACCENT, size=30, lsize=13)
    tx(s, 9.15, 3.8, 3.7, 2.4,
       "18장 예측 회수 —\n\n• 절반(x) • 그대로(x)\n• 5/6 = 0.833333 (o)\n\n0.909091 → 0.833333\n(−7.58 포인트)\n\n수리가 2배 느려지자\n가용도가 8 포인트가까이\n내려갔습니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.6, 8.3, 1.6,
       "해석 — 오차 구조도 33장과 동일합니다. direct는 비트 일치, iterative는 3.4×10⁻¹⁴ 잔여.\n"
       "delay 10 → 20은 모델에서 한 단어 차이였지만(29장) π는 10/11 → 5/6으로 정확히 예측된 대로 움직였습니다.\n"
       "“πQ=0로 계산한 값이 실행값” — 오늘의 검증이 완성되는 장면입니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "예측→실행→일치 사이클 완성. 다음 장에서 두 방법 오차를 따로 떼어 설명.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "direct vs iterative — 오차의 정체", "왜 한쪽은 0이고 한쪽은 10⁻¹⁴인가")
    rows = [
        ["항목", "direct (GTH)", "iterative (Gauss-Seidel)"],
        ["계산 방식", "식 소거로 한 번에", "초기값 → 반복 대입 → 수렴"],
        ["멈춤 조건", "없음 — 끝까지 계산", "갱신 크기 < 허용오차"],
        ["수리 10h 오차", "0.0 (비트 일치)", f"{abs(S10[0][2]-10/11):.1e}"],
        ["수리 20h 오차", "0.0 (비트 일치)", f"{abs(S20[0][2]-5/6):.1e}"],
        ["규모 적합성", "수백 상태까지", "수만 상태까지"],
    ]
    tbl(s, 0.55, 1.95, 8.6, rows, col_w=[1.9,2.9,3.7], size=12, row_h=0.52, bold_col0=True)
    rect(s, 9.45, 1.95, 3.35, 3.5, fill=GTINT, round_=0.05)
    tx(s, 9.7, 2.2, 2.9, 0.4, "기록 요령", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.7, 2.65, 2.95, 2.6,
       "과제 보고서에는 두 방법\n값과 그 차이를 함께:\n\n"
       "0.9090909090909091\n0.9090909090908862\n차 2.3×10⁻¹⁴\n\n→ “iterative 허용오차로\n  설명 가능한 차이” 라고.",
       size=11.5, color=TEXT, font=F, leading=1.4)
    tx(s, 0.55, 5.4, 8.6, 1.0,
       "판정 기준 — 오차가 지표 해석에 영향 주지 않는 수준(오늘은 10⁻¹³ 이하)이면 두 방법 모두 유효.\n"
       "오차가 커지면(반복이 덜 돈 경우) 허용오차를 줄이거나 direct를 씁니다 — 13회차 시뮬레이션과 대비되는 지점.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'오차 0'과 '오차 10⁻¹⁴'의 의미를 정확히: 전자는 방법의 성질, 후자는 설계된 종료 조건. 둘 다 오류가 아님.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "곡선 — π로의 접근", "steady_curve · t=10..400 · 실측")
    chip(s, 0.55, 1.62, "실행값")
    cd = XyChartData()
    s1 = cd.add_series("수리 10h — π=10/11로")
    s2 = cd.add_series("수리 20h — π=5/6로")
    for t, x, y in SC:
        s1.add_data_point(t, x); s2.add_data_point(t, y)
    s3 = cd.add_series("기준선 10/11 = 0.909091")
    s3.add_data_point(10, 10/11); s3.add_data_point(400, 10/11)
    s4 = cd.add_series("기준선 5/6 = 0.833333")
    s4.add_data_point(10, 5/6); s4.add_data_point(400, 5/6)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                            Inches(0.55), Inches(1.95), Inches(8.1), Inches(4.7), cd)
    ch = gf.chart
    ch.has_title = False; ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(11)
    va = ch.value_axis; va.minimum_scale = 0.8; va.maximum_scale = 1.0
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE2,0xE8,0xEE)
    va.tick_labels.font.size = Pt(11)
    va.has_title = True; va.axis_title.text_frame.text = "P{#Up=1} (작동 확률)"
    va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    ca = ch.category_axis; ca.tick_labels.font.size = Pt(11)
    ca.has_major_gridlines = False
    ca.has_title = True; ca.axis_title.text_frame.text = "시간 t (h)"
    ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12)
    for ser, c, wd in zip(ch.plots[0].series,
                          [PRIMARY, ACCENT, AMBER, AMBER], [2.5, 2.5, 1.2, 1.2]):
        ser.format.line.color.rgb = c; ser.format.line.width = Pt(wd)
    tx(s, 9.0, 2.2, 3.85, 3.2,
       "읽는 법\n\n"
       "•  파랑(수리 10h): 위에서 기준선\n    10/11로 내려와 붙음\n"
       "•  초록(수리 20h): 위에서 5/6로\n    내려와 붙음 — 더 느리게\n"
       "•  시작 t=10에서 이미 0.94·0.92\n\n"
       "π는 시간축이 아니라 '비율'축의\n답 — 곡선은 그 비율로 가는 길.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 9.0, 5.7, 3.85, 0.9,
       "두 곡선은 서로 다른 π로 갑니다 —\n수리 정책이 장기 비율을 바꿉니다.",
       size=12, color=MUTED, leading=1.3)
    footer(s, "데이터: results/steady_curve_stdout.txt — t=10,25,50,75,100,150,200,250,300,400 (10점)")
    note(s, "1회차 52장 곡선의 '수리 시간 비교' 버전. 초록이 더 느리게 수렴하는 이유는 다음 장(시정수).")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "곡선 읽기 — 수렴 속도", "왜 수리 20h이 더 느리게 붙는가")
    rows = [["t (h)", "수리 10h 실측", "π(10/11)까지", "수리 20h 실측", "π(5/6)까지"]]
    for t, x, y in SC[2:7]:
        rows.append([f"{t:g}", f"{x:.6f}", f"{x-10/11:+.1e}", f"{y:.6f}", f"{y-5/6:+.1e}"])
    tbl(s, 0.55, 2.0, 8.6, rows, col_w=[0.9,1.9,1.8,1.9,1.8], size=12, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.35, 8.6, 1.0,
       "t=50 값 — 0.909462481 (π보다 3.7×10⁻⁴ 위), 0.841631257 (5/6보다 8.3×10⁻³ 위).\n"
       "'거의 수렴'처럼 보여도 여전히 자릿수 차가 남아 있습니다.",
       size=13, color=TEXT, leading=1.35)
    rect(s, 9.45, 2.0, 3.35, 3.6, fill=ATINT, round_=0.05)
    tx(s, 9.7, 2.25, 2.9, 0.4, "왜 느린가", size=13.5, bold=True, color=AMBER)
    tx(s, 9.7, 2.7, 2.95, 2.7,
       "접근 속도는\n총율 λ+μ로 결정:\n\n• 10h: 0.01+0.1 = 0.11\n   → 시정수 9.1h\n• 20h: 0.01+0.05 = 0.06\n   → 시정수 16.7h\n\n느린 수리는 π도 낮추고\n수렴도 늦춥니다.",
       size=12, color=TEXT, leading=1.4)
    footer(s, "t≥250의 잔여(예: 0.8333335000000001)는 계산 정밀도(10⁻⁷) 바닥 — 33–35장 오차 논의와 같은 맥락")
    note(s, "'거의 수렴'과 '수렴' 구분 — 보고서에서 6자리 고정 시점(t≥150·t≥250)을 언급하게 지도.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "검산 — 대조표", "손계산 · 두 방법 실행 · 1회차 관찰")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "값", "비교 대상", "절대 오차"],
        ["π(Up), 수리 10h — 유도", "10/11 = 0.9090909090909091", "direct 실행값", "0.0 (비트 일치)"],
        ["π(Up), 수리 20h — 유도", "5/6 = 0.8333333333333334", "direct 실행값", "0.0 (비트 일치)"],
        ["iterative, 수리 10h", "0.9090909090908862", "10/11", "2.3×10⁻¹⁴"],
        ["iterative, 수리 20h", "0.8333333333332997", "5/6", "3.4×10⁻¹⁴"],
        ["1회차 t=200h transient", "0.909091003", "10/11", "9.4×10⁻⁸ (수치 정밀도)"],
    ]
    tbl(s, 0.55, 2.0, 12.3, rows, col_w=[3.2,3.6,2.6,2.4], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.65, 12.3, 0.9,
       "오차의 세 종류가 각각 다른 곳에서 왔습니다 — ① 유도 vs direct: 0  ② iterative 잔여: 허용오차  ③ transient 잔여: 수치 정밀도.\n"
       "오차의 '출처'를 쓰는 것이 검산 보고의 핵심(2회차 관례) — t=200h의 유한 시간 몫은 e^(−22)/11 ≈ 2.5×10⁻¹¹로 무시할 만합니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "오늘 검증의 종합 장. 세 오차 출처 구분은 과제 채점 기준에도 들어감(계획서 검산 관례).")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "π의 공식과 해석", "π(Up) = MTBF / (MTBF + MTTR)")
    tx(s, 0.55, 1.9, 12.2, 0.5, "π(Up) = 100 / (100 + 수리시간 d)  —  2상태 모덈의 일반 공식",
       size=17, bold=True, color=INK, font=F)
    rows = [
        ["d (수리시간)", "10h (기준)", "20h (오늘 비교)", "50h", "100h"],
        ["π(Up)", "10/11 = 0.909091", "5/6 = 0.833333", "2/3 = 0.666667", "1/2 = 0.5"],
        ["π(Down)", "1/11 = 0.090909", "1/6 = 0.166667", "1/3 = 0.333333", "1/2 = 0.5"],
    ]
    tbl(s, 0.55, 2.55, 12.3, rows, col_w=[2.0,2.6,2.6,2.5,2.5], size=12, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.55, 12.2, 0.5,
       "해석 — “수리가 느려지면 가용도 하락.” 수리시간이 작동시간과 같아지면(100h) 가용도는 0.5.",
       size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 0.55, 5.15, 12.2, 1.0,
       "공식 유도 — π(Up):π(Down) = μ:λ (14장 비율 읽기)를 정리하면 π(Up) = μ/(λ+μ) = (1/d_R)/(1/100+1/d_R).\n"
       "분자분모에 100·d_R을 곱하면 100/(100+d_R). MTBF=100h, MTTR=d_R인 셈입니다.",
       size=13, color=MUTED, leading=1.35)
    footer(s, "민감도 표 전체는 44장 — 오늘 실행한 두 점(10h·20h)이 표의 한 행·두 열입니다")
    note(s, "공식 암기가 아니라 '14장 비율에서 3줄로 나온다'가 포인트. 44장에서 d를 연속적으로 바라봄.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "π의 시간 비율 해석", "숫자를 운영 문장으로 바꾸기")
    cards = [
        ("수리 10h", "0.909091", "1,000시간 운영 중 약 909시간 작동,\n약 91시간 정지(수리)", PRIMARY),
        ("수리 20h", "0.833333", "1,000시간 중 약 833시간 작동,\n약 167시간 정지 — 정지 83% 증가", ACCENT),
        ("초기 무관", "동일 π", "작동 시작이든 고장 시작이든\n장기 비율은 같습니다(26장 실습)", AMBER),
    ]
    for i, (t, v, d, c) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 2.0, 3.9, 2.5, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        tx(s, x+0.25, 2.22, 3.4, 0.35, t, size=13.5, bold=True, color=MUTED)
        tx(s, x+0.25, 2.6, 3.4, 0.55, v, size=26, bold=True, color=c, font=F)
        tx(s, x+0.25, 3.35, 3.5, 1.0, d, size=12, color=TEXT, leading=1.3)
    rect(s, 0.55, 4.85, 12.3, 1.35, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.05, 11.8, 1.0,
       "주의할 번역 — π는 '한 번의 고장이 평균 91시간 지속'이 아닙니다(그것은 체류시간 1/μ=10h).\n"
       "π는 '전체 운영 시간 중 정지 상태에 있는 비율'입니다. 시간 길이와 비율을 섞지 않는 것이 해석의 핵심.",
       size=13.5, color=TEXT, leading=1.35)
    note(s, "'평균 정지 91시간?' 오해 가장 흔함 — 체류시간(10h)과 비율(9.1%) 구분 문제로 자주 출제.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "결과 요약", "오늘 실행으로 확보한 사실")
    rows = [
        ["항목", "값", "근거"],
        ["π(Up), 수리 10h", "0.9090909090909091 (direct)", "= 10/11 — 33장"],
        ["π(Up), 수리 20h", "0.8333333333333334 (direct)", "= 5/6 — 34장"],
        ["두 방법 오차", "2.3·3.4×10⁻¹⁴", "35장"],
        ["수렴 관찰", "t≥150 (10h) · t≥250 (20h)", "36–37장"],
        ["1회차 수렴값", "0.909091003 → π와 9.4×10⁻⁸", "17·38장"],
    ]
    tbl(s, 0.55, 1.95, 8.3, rows, col_w=[2.4,3.4,2.0], size=12, row_h=0.52, bold_col0=True)
    rect(s, 9.15, 1.95, 3.65, 3.5, fill=GTINT, round_=0.05)
    tx(s, 9.4, 2.2, 3.2, 0.4, "다음 질문", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.4, 2.65, 3.25, 2.6,
       "장비 2대·인력 1명이라면?\n\n“한 대라도 작동할 확률”은\nP{#Up>0} — π 하나로\n끝나지 않습니다.\n\n상태 3개의 π에 '점수'를\n곱하는 도구가 필요합니다\n— 8회차 보상.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.55, 8.3, 0.9,
       "F섹션에서는 오늘의 변경(10→20)을 절차·해석으로 정리하고 π 공식을 민감도 도구로 확장합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "E 마무리. 'π 하나로 끝나는 질문'과 '아닌 질문' 경계짓기가 8회차로 넘어가는 다리.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "변경 절차 요약", "실험 전체가 속성 한 줄이었습니다")
    rows = [
        ["단계", "조작", "위치", "시간"],
        ["① 값 예측", "π(Up) = 5/6 계산", "종이 (16장)", "3분"],
        ["② 속성 변경", "Delay 10 → 20", "Timed Transition Properties (25장)", "30초"],
        ["③ 재실행", "Stationary Analysis Run", "같은 창 (22장)", "10초"],
        ["④ 대조", "0.833333 = 5/6 확인", "결과 표 (34장)", "1분"],
    ]
    tbl(s, 0.55, 1.95, 8.6, rows, col_w=[1.5,3.0,3.0,0.9], size=12.5, row_h=0.56, bold_col0=True)
    code_block(s, 0.55, 4.85, 8.6, 1.35, [
        [(" steady_delay10.mry:  timedTransition Repair(..., delay=10);", "E8EDF2")],
        [(" steady_delay20.mry:  timedTransition Repair(..., delay=20);", "7FD1A8")],
    ], size=10.5, title="CLI 기록 — 한 줄 diff (29장)")
    rect(s, 9.45, 1.95, 3.35, 4.25, fill=ATINT, round_=0.05)
    tx(s, 9.7, 2.2, 2.9, 0.4, "이 패턴의 가치", size=13.5, bold=True, color=AMBER)
    tx(s, 9.7, 2.65, 2.95, 3.3,
       "파라미터 하나 바꾸는\n설계 질문에 5분이면 답:\n\n예측 → 30초 변경 →\n재실행 → 대조.\n\n9·17회차의 설계 비교,\n16회차 민감도 분석이\n전부 이 골격입니다.",
       size=12, color=TEXT, leading=1.4)
    note(s, "'예측 먼저'가 실험의 첫 단계 — 이 순서가 2회차부터 반복된 수업의 실험 문법.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "두 지표의 변화 해석", "같은 π, 두 가지 읽기")
    rows = [
        ["지표", "수리 10h", "수리 20h", "변화"],
        ["π(Up) — 가용도", "10/11 = 0.909091", "5/6 = 0.833333", "−7.58 포인트"],
        ["π(Down) — 정지 비율", "1/11 = 0.090909", "1/6 = 0.166667", "+83% (11/6배)"],
        ["연간 정지시간 (8760h 기준)", "약 796 h", "약 1,460 h", "+664 h"],
    ]
    tbl(s, 0.55, 2.0, 12.3, rows, col_w=[3.3,2.9,2.9,2.6], size=12.5, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 4.75, 12.2, 0.5,
       "“수리가 느려지면 가용도 하락” — 그 크기는 비대칭입니다.",
       size=15.5, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 1.1,
       "가용도는 7.6포인트 내려갔지만 정지 비율은 83% 늘었습니다 — 같은 사실의 두 표현(합이 1이므로).\n"
       "운영 관점(SLA·정책)에서는 π(Down)의 변화율이 더 크게 느껴집니다. 어느 지표로 보고할지도 해석의 선택입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "π(Up)+π(Down)=1의 실무적 결과 — '하락 7.6pp'와 '정지 +83%'가 같은 말임을 계산해보게 함.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "민감도 — 수리시간을 계속 바꾸면", "π(Up) = 100/(100+d)의 표")
    chip(s, 0.55, 1.62, "기준값")
    rows = [["수리시간 d (h)", "5", "10 (기준)", "20 (오늘)", "50", "100"]]
    vals = [100/(100+d) for d in (5, 10, 20, 50, 100)]
    rows.append(["π(Up) = 100/(100+d)"] + [f"{v:.6f}" for v in vals])
    rows.append(["π(Down) = 1 − π(Up)"] + [f"{1-v:.6f}" for v in vals])
    rows.append(["상태 실행 여부", "—", "33장 실행 o", "34장 실행 o", "과제 ①", "과제 ①"])
    tbl(s, 0.55, 2.05, 12.3, rows, col_w=[3.3,1.8,2.0,2.0,1.8,1.8], size=12.5, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 4.85, 12.2, 0.5,
       "읽는 법 — 수리시간이 짧을수록 가용도는 1에, 길수록 0에 접근. 곡선은 완만한 하락입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.45, 12.2, 1.0,
       "가용도 목표 0.99를 요구한다면? — 100/(100+d) ≥ 0.99 → d ≤ 100/0.99 − 100 ≈ 1.01h.\n"
       "평균 수리시간을 1시간으로 못 줄인다면 이 모델 구조로는 달성 불가 — 구조 변경(인력 추가)이 필요합니다. 9회차 주제.",
       size=13, color=MUTED, leading=1.35)
    note(s, "오늘 실행 두 점(10·20h)이 표의 한 열씩 — 나머지는 과제로 직접 실행. 0.99 역산은 9회차 예고.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "고장율을 바꾸면? — 대칭", "π는 rate의 '비'에만 의존합니다")
    rows = [
        ["시나리오", "Fail rate", "Repair rate", "비 μ:λ", "π(Up)"],
        ["기준", "0.01 (100h)", "0.1 (10h)", "10 : 1", "10/11"],
        ["수리 2배 느림 (오늘)", "0.01 (100h)", "0.05 (20h)", "5 : 1", "5/6"],
        ["고장 2배 잦음", "0.02 (50h)", "0.1 (10h)", "5 : 1", "5/6  ← 같음"],
    ]
    tbl(s, 0.55, 2.0, 12.3, rows, col_w=[2.9,2.1,2.2,1.5,2.0], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.5, 12.2, 0.5,
       "같은 비, 같은 π — 수리를 느리게 하든 고장을 자주 나게 하든 비가 같으면 장기 분포는 같습니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 1.0,
       "단, 과도 거동은 다릅니다 — 고장 2배 모델의 총율은 0.12로 더 빨라 수렴도 빠릅니다(37장 시정수 논의).\n"
       "정상상태가 같다고 모델이 같은 것은 아닙니다 — 질문이 '비율'인지 '시점'인지 먼저 확인하세요(9장).",
       size=13, color=MUTED, leading=1.35)
    note(s, "'같은 π, 다른 곡선' — 9장 질문 구분의 확장 예. 확인문제 Q3(49장)로 연결.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "F", "정리 — 오늘의 계산 골격", "Q → πQ=0 → π → 지표")
    steps = [("Q 작성", "6회차 방법 재사용\nrate·행합 0"),
             ("평형식", "πQ=0, Σπ=1\n2상태는 두 줄"),
             ("π", "비율로 읽기 μ:λ\n10/11·5/6"),
             ("지표", "π(Up)=가용도\n보상 확장은 8회차")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.75, 12.2, 0.5,
       "과제 보고서 형식 — Q / πQ=0 대입 / π 값 / direct·iterative 실행값과 오차 순서로 적습니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "오늘 덱의 12·15·33·38장이 곧 양식입니다.\n"
       "π가 두 개 이상 필요한 질문(장비 2대)에서는 π에 보상을 곱하는 다음 단계로 넘어갑니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "6회차 골격(SPN→Q)에 이어 오늘 골격(Q→π). 두 골격을 붙이면 'SPN→π→지표' 전체 경로 완성.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "F", "다음 회차 예고 — SRN과 보상", "π에 점수를 곱하면 성능 지표가 됩니다")
    rows = [
        ["marking (#Up)", "π", "r = #Up (보상)", "π × r"],
        ["2 (둘 다 작동)", "0.8197", "2", "1.639"],
        ["1 (한 대 작동)", "0.1639", "1", "0.164"],
        ["0 (모두 정지)", "0.0164", "0", "0"],
    ]
    tbl(s, 6.6, 2.1, 6.25, rows, col_w=[2.0,1.2,1.7,1.2], size=12, row_h=0.52, bold_col0=True)
    tx(s, 6.6, 4.5, 6.25, 1.8,
       "E{#Up} = Σ π·r = 1.803 — “평균 작동 대수”.\n"
       "P{#Up>0} = 0.9836 — “한 대라도 살아 있을 확률”.\n"
       "두 값 모두 4회차 모델(장비 2·인력 1)의 실측입니다.",
       size=13, color=TEXT, leading=1.35)
    pn_model(s, 0.7, 2.2, 5.5, 3.2,
             places=[("Up", 0.1, 0.22, 2), ("Down", 0.93, 0.5, 0), ("Repairman", 0.1, 0.85, 1)],
             transitions=[("Fail", 0.5, 0.22, "timed", None), ("Repair", 0.5, 0.78, "timed", None)],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
                   ("Down", "Repair", "io", None), ("Repair", "Up", "io", None),
                   ("Repairman", "Repair", "io", None), ("Repair", "Repairman", "io", None)],
             place_d=0.56, size=10)
    tx(s, 0.7, 5.5, 5.5, 0.5, "4회차 모델(장비 2·인력 1)로 내일 실습합니다",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "π 열 값은 8회차 실측(0.8196721247401588 등)의 6자리 미리보기 — 오늘은 'π에 점수 곱하기' 구조만.")

# ---------- G/H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "G", "완성 모델·입력값 요약", "다음 회차에 이어질 개념들")
    rows = [
        ["구성", "설정", "비고"],
        ["모델", "1회차 구조 (Up·Down, Fail 100h)", "재사용"],
        ["실험 변수", "Repair delay 10h ↔ 20h", "속성 한 줄 (25장)"],
        ["지표", "P{#Up=1} = π(Up) = 가용도", "stationary direct·iterative"],
        ["핵심 결과", "10/11 = 0.9090909090909091", "direct와 비트 일치 (33장)"],
        ["비교 결과", "5/6 = 0.8333333333333334", "가용도 −7.58pp (34장)"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.5,3.7,2.7], size=11.5, row_h=0.56, bold_col0=True)
    draw_pn(s, 8.95, 2.0, s=0.6, up=1, down=0, names=True)
    rect(s, 8.9, 4.45, 4.0, 2.1, fill=TINT, round_=0.05)
    tx(s, 9.15, 4.65, 3.5, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.15, 5.08, 3.55, 1.35,
       "models/ steady_delay10.mry · steady_delay20.mry\n        steady_curve.mry\nresults/ *_stdout.txt · execution.json",
       size=11, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 5.85, 8.15, 0.8,
       "다음 8회차 예고 — π에 보상 r(M)을 곱해 P{#Up>0}·E{#Up} 같은 성능 지표를 정의하고\n4회차 2장비 모델로 실측합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표 = 과제 'π 계산 근거·오차 기록' 양식. 8회차 예고의 1.803·0.9836은 47장 미리보기 값.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "7회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "Fail delay 100h, Repair delay 40h이면\nπ(Up)는?",
         "rate 0.01 : 0.025 = μ:λ → π(Up)=0.025/0.035\n= 5/7 ≈ 0.714286. 또는 100/140 (39장 공식)."),
        ("Q2", "direct 0.9090909090909091,\niterative 0.9090909090908862. 무엇을 알 수 있나?",
         "두 방법이 10⁻¹⁴ 이하로 일치 — iterative의\n작은 잔여는 허용오차에서 온 것(35장)."),
        ("Q3", "고장 2배 잦음(50h)과 수리 2배 느림(20h),\nπ는 같다(5/6). 곡선도 같을까?",
         "다르다 — 총율 0.12 vs 0.06, 시정수 8.3h vs\n16.7h. 정상상태가 같아도 과도는 다름(45장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.55 + (i//3)*2.95
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A,0x2C,0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 5.7, 11.6, 0.8,
       "과제 ① — 수리 50h·100h 두 점을 실행해 44장 표의 나머지 칸 채우기  ·  "
       "과제 ② — 초기 marking (0,1)로 바꿔 π가 같음을 실행으로 확인(26장) 후 한 문단 정리",
       size=11.5, color=RGBColor(0x9F,0xB4,0xC6), leading=1.3)
    note(s, "Q1은 39장 공식(100/140=5/7), Q2는 35장, Q3은 45장 근거. 과제 ②는 1회차 25장 예측의 최종 회수.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 8회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 10.5, 1.0, "다음 주제 — SRN과 보상", size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.0, 0.8,
       "π에 marking별 점수 r(M)를 곱해 P{#Up>0}·E{#Up} 같은 성능 지표를 만듭니다.\n4회차의 장비 2대·인력 1명 모델이 무대입니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "다음 회차 준비물: 4회차 shared2 모델 구조 복습(2토큰·Repairman). Metric Properties 창이 8회차 핵심 화면.")
