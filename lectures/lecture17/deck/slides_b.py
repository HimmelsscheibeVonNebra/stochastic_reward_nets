# -*- coding: utf-8 -*-
"""17회차 슬라이드 26–50번 — 종합 예제 ① 공유 수리."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

import slides_a as SA
_snet = SA._snet
R1, R2, R3 = SA.R1, SA.R2, SA.R3
GREEN_D = RGBColor(0x14, 0x6A, 0x3A)

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", ".mry 전문 — shared2_r1.mry", "CLI 기록 파일의 실제 내용")
    chip(s, 0.55, 1.62, "모식도")
    code_block(s, 0.55, 2.05, 7.9, 4.55, [
        [("SPN Shared2 {", "E8EDF2")],
        [(" place Up(tokens=2);", "E8EDF2")],
        [(" place Down(tokens=0);", "E8EDF2")],
        [(" place Repairman(tokens=1);", "7FD1A8")],
        [(" timedTransition Fail(inputs=[Up], outputs=[Down],", "E8EDF2")],
        [("   delay=100, serverType=\"InfiniteServer\");", "E8EDF2")],
        [(" timedTransition Repair(inputs=[Down,Repairman],", "E8EDF2")],
        [("   outputs=[Up,Repairman], delay=10,", "E8EDF2")],
        [("   serverType=\"InfiniteServer\");", "E8EDF2")],
        [(" metric up1 = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#Up>0}\");", "E8EDF2")],
        [(" metric eup = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"E{#Up}\");", "E8EDF2")],
        [(" metric p2..p0 = ... P{#Up=2} / P{#Up=1} / P{#Up=0} ...", "8FA8BC")],
        [("}", "E8EDF2")],
        [("main { ... println(\"RESULT,r1,0,\"..up1..\",\"..eup..\",\"..p2..\",\"..p1..\",\"..p0); }", "8FA8BC")],
    ], size=10, title="models/shared2_r1.mry (metric 3개·main 요약 표기)")
    tx(s, 8.75, 2.2, 4.05, 4.2,
       "읽는 포인트 —\n\n"
       "•  초록: Repairman(tokens=1)\n    — r 실험의 변경점\n"
       "•  serverType 두 곳 —\n    12장 전이율의 근거\n"
       "•  metric 5개가 한 줄 println에\n    붙어 출력(32장)\n\n"
       "4회차 문법 그대로 — 새 키워드는\n0개입니다.",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "전문은 models/shared2_r1.mry 참조(p2·p1·p0 세 metric과 main은 요약 표기). 8회차 metric 문법의 반복.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "r1 → r2 → r3 — diff 두 층", "값 한 줄, 이름 한 줄")
    code_block(s, 0.55, 2.05, 7.9, 2.9, [
        [("# shared2_r2.mry — r1과의 차이", "8FA8BC")],
        [("SPN Shared2R2 {", "7FD1A8")],
        [(" ... 동일 ...", "8FA8BC")],
        [(" place Repairman(tokens=2);", "7FD1A8")],
        [("", "E8EDF2")],
        [("# shared2_r3.mry — r2와의 차이", "8FA8BC")],
        [("SPN Shared2R3R2 {", "7FD1A8")],
        [(" ... marking·전이·metric 전부 r2와 동일 ...", "8FA8BC")],
        [("main ... println(\"RESULT,r3,0,\"..);", "7FD1A8")],
    ], size=10.5, title="세 파일의 관계")
    rows = [
        ["모델", "Repairman", "SPN 이름", "결과 태그"],
        ["r1", "tokens=1", "Shared2", "r1"],
        ["r2", "tokens=2", "Shared2R2", "r2"],
        ["r3", "tokens=2 (r2와 동일)", "Shared2R3R2", "r3"],
    ]
    tbl(s, 0.55, 5.2, 7.9, rows, col_w=[1.2,2.7,2.3,1.4], size=11.5, row_h=0.5, bold_col0=True)
    rect(s, 8.75, 2.05, 4.05, 3.9, fill=ATINT, round_=0.05)
    tx(s, 9.0, 2.28, 3.55, 0.4, "r3의 정체", size=13.5, bold=True, color=AMBER)
    tx(s, 9.0, 2.72, 3.6, 3.0,
       "‘인력 3명’을 굳이 토큰 3으로\n넣지 않았습니다 — 세 번째 토큰이\n소비되는 marking이 하나도 없어\n(동시 수리 최대 2건) 결과가 r2와\n"
       "같아지기 때문입니다.\n\n"
       "그래서 r3는 r2와 같은 marking에\n이름만 R3R2(=R3지만 R2)로 둔\n‘예측 잠금용’ 파일입니다.",
       size=11.5, color=TEXT, leading=1.4)
    note(s, "'Shared2R3R2'라는 이름 자체가 설명(r3=r2). 35장의 17자리 동일이 이 설계의 증명 역할.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "완성 net과 구성표", "모델 최종 점검")
    chip(s, 0.55, 1.62, "모식도")
    _snet(s, 0.7, 2.3, w=6.2, h=3.4, rm=1, size=12, place_d=0.66)
    tx(s, 0.7, 5.95, 6.2, 0.35, "r1 모습 — Repairman 토큰이 1·2·3으로 바뀌는 것이 실험 전부",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["구성", "설정", "비고"],
        ["place 3", "Up(2)·Down(0)·Repairman(r)", "marking (2,0,r)"],
        ["timed 2", "Fail 100h·Repair 10h", "InfiniteServer 양쪽"],
        ["arc 6", "장비 순환 4 + 인력 왕복 2", "4회차 구조"],
        ["metric 5", "up1·eup·p2·p1·p0", "stationary direct"],
    ]
    tbl(s, 7.25, 2.3, 5.55, rows, col_w=[1.3,3.0,2.3], size=11.5, row_h=0.6, bold_col0=True)
    tx(s, 7.25, 5.5, 5.55, 0.8,
       "불변량 — #Up+#Down=2, #Repairman=r.\n어느 발화에서도 보존(5회차). 구조 검사 통과.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "저장 직전 최종 점검 장. 19장 체크리스트 ②단계의 완료 선언 위치.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "Token Game — 두 번째 고장", "인력이 왜 대기가 되는지 (4회차 회수)")
    chip(s, 0.55, 1.62, "모식도")
    _snet(s, 0.7, 2.3, w=6.2, h=3.4, up=0, down=2, rm=0, size=12, place_d=0.66)
    tx(s, 0.7, 5.95, 6.2, 0.35, "marking (0, 2, 0) — 둘 다 고장, 인력은 1건에 빌려감",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["전이", "활성 조건", "지금", "판정"],
        ["Fail", "#Up≥1", "#Up=0", "비활성"],
        ["Repair", "#Down≥1, #Repairman≥1", "#Repairman=0", "비활성 — 대기!"],
    ]
    tbl(s, 7.25, 2.35, 5.55, rows, col_w=[1.1,2.5,1.2,1.5], size=11.5, row_h=0.6, bold_col0=True)
    tx(s, 7.25, 4.4, 5.55, 1.6,
       "r=1에서의 이 marking이 인력 추가 질문의 출발 —\n수리 중인 1건이 끝나야(10h 평균) 인력이\n돌아와 두 번째 건을 시작합니다.\n\n"
       "r=2라면 Repair가 곧바로 활성 — 이 차이가\n전이율 μ→2μ(12장)의 물리적 정체입니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "4회차 29장의 재현. r=3에서 이 marking에 변화가 없음(인력 2명으로 충분)을 눈으로 확인시키면 17장이 닫힘.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "Stationary Analysis — 결과가 모델에 남습니다", "정의·결과가 한 화면에 동반")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig90_stationary_metric_updated.png", 5.35, 1.95, 7.45, 3.3)
    tx(s, 5.35, 5.3, 7.45, 0.3, "Stationary Analysis 후 metric이 갱신된 모습 (매뉴얼 Figure 90)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["보이는 것", "설명"],
        ["Metric: Availability\n0.9803921568627451", "매뉴얼 예시 결과 —\n트리·그림 아래에 갱신"],
        ["Definitions", "파라미터가 정의로\n보임 — 25장 R과 동일"],
        ["우리 모델이면", "up1 = 0.9917355332818464\n(r2 실행 후)"],
    ]
    tbl(s, 0.55, 1.95, 4.5, rows, col_w=[2.0,2.5], size=11, row_h=0.78, bold_col0=True)
    tx(s, 0.55, 5.35, 4.5, 1.2,
       "GUI의 갱신 표시와 CLI의 RESULT 줄은\n같은 계산의 두 출력 — 기록은\nstdout를 남기는 것이 관례입니다.",
       size=12, color=MUTED, leading=1.35)
    note(s, "Figure 90의 0.980392=1000/1020(매뉴얼 예시) — 우리 값이 아님을 명확히(9회차 36장과 동일 운용).")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "조작 정리와 전환", "실행 앞 상태 점검")
    rows = [
        ["준비물", "상태", "대조 상대(예약값)"],
        ["shared2_r1.mry", "완성", "0.983607 / 1.803279"],
        ["shared2_r2.mry", "완성", "0.991736 / 1.818182"],
        ["shared2_r3.mry", "완성", "r2와 완전 동일(예측)"],
        ["구조 검사", "통과 — 불변량 2종·Token Game", "—"],
        ["Experiment 시연", "R 1→3 준비", "그래프 수평 확인"],
    ]
    tbl(s, 0.55, 1.95, 8.15, rows, col_w=[2.5,3.0,2.6], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.15, 8.15, 0.8,
       "뼈대 ③단계(독립 검산)까지 통과했습니다 — 남은 것은 실행과 해석,\n그리고 예측(r3=r2)을 잠그는 일입니다.",
       size=14, bold=True, color=INK, leading=1.3)
    rect(s, 8.95, 2.0, 3.9, 3.5, fill=ATINT, round_=0.05)
    tx(s, 9.2, 2.22, 3.4, 0.4, "관찰 계획", size=13.5, bold=True, color=AMBER)
    tx(s, 9.2, 2.68, 3.45, 2.6,
       "3모델 × 5지표 = 15개 값.\n\n"
       "핵심 대조 —\n"
       "•  r1 vs r2: 개선량\n"
       "•  r2 vs r3: 동일성(백미)\n"
       "•  p₂+p₁+p₀ = 1 검산",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "약 100분 경과. 15개 값을 다 읽지 않고 3개 대조로 읽는 법 — 결과 슬라이드가 3장(r1·r2·r3)인 이유.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 방법", "세 파일 한 줄 명령 + 자동 대조")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.9, 2.5, [
        [("$ cd lectures/lecture17", "8FA8BC")],
        [("$ python3 run_sample.py", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,r1,0,0.9836065496881906,", "E8EDF2")],
        [("  1.8032786744283493,0.8196721247401588,", "E8EDF2")],
        [("  0.16393442494803176,0.016393450311809436", "E8EDF2")],
    ], size=10.5, title="실행과 출력 시작 (r1)")
    tx(s, 8.75, 2.2, 4.05, 3.6,
       "run_sample.py —\n\n"
       "•  3모델 실행 + 기준값 4항목\n    자동 대조(tol 5×10⁻⁷)\n"
       "•  extra_check — r2와 r3의 모든\n    지표가 동일(차 <10⁻¹²)함을\n    자동 검증하고 보고합니다\n\n"
       "출력 형식 — RESULT,태그,0,\nup1,eup,p2,p1,p0 (5열).",
       size=12.5, color=TEXT, leading=1.45)
    rect(s, 0.55, 5.0, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.2, 11.7, 1.0,
       "extra_check의 존재가 종합 예제다운 장치입니다 — ‘3번째 인력은 유휴’라는 주장을 사람이 아니라 실행기가 검증합니다.\n"
       "기준값 대조 + 관계 대조(동일성)의 두 층이 자동으로 남습니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "stdout 원본 3통은 results/에 보존. 다음 세 장이 r1·r2·r3를 차례로 읽는 순서.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "실행 결과 ① — r1 (인력 1)", "기준 모델의 다섯 값")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "실행값(r1)", "기준값(13장)", "읽기"],
        ["up1 가용도", "0.983607", "0.983607", "98.36% — 1대 이상 가동"],
        ["eup 평균 작동", "1.803279", "1.803279", "2대 중 평균 1.80대"],
        ["p2 전원 가동", "0.819672", "0.819672", "시간의 82% 완전 가동"],
        ["p1 부분 가동", "0.163934", "0.163934", "16% 동안 1대 정지"],
        ["p0 전원 고장", "0.016393", "0.016393", "1.6% 동안 전원 정지"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[2.0,1.8,1.7,2.6], size=12, row_h=0.52, bold_col0=True)
    code_block(s, 8.4, 1.95, 4.4, 2.1, [
        "RESULT,r1,0,0.9836065496881906,",
        "  1.8032786744283493,",
        "  0.8196721247401588,",
        "  0.16393442494803176,",
        "  0.016393450311809436",
    ], size=9.5, title="stdout 원본")
    tx(s, 0.55, 4.85, 7.6, 1.4,
       "검산 — p2+p1+p0 = 0.819672+0.163934+0.016393 = 1.000000 (실행값끼리 합).\n"
       "기준값과 소수 6자리 일치, 차이는 7.7×10⁻⁹ 수준(direct 수치오차 — 36장).\n"
       "up1 = p1+p2 = 1−p0 도 확인됩니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 8.4, 4.35, 4.4, 1.7,
       "년 환산(파생) —\n"
       "p0 0.016393×8760h\n  = 143.6h/년\n"
       "전원고장 시간(39장 재료).",
       size=12, color=MUTED, leading=1.4)
    note(s, "'값-기준-읽기' 3열 구조가 보고서 표 양식. 9회차와 같은 값이지만 유도(13장)를 거쳐 도착한 것이 오늘의 차이.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "실행 결과 ② — r2 (인력 2)", "예약값과의 대조")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "실행값(r2)", "기준값(14장)", "r1→r2 변화"],
        ["up1 가용도", "0.991736", "0.991736", "+0.008129"],
        ["eup 평균 작동", "1.818182", "1.818182", "+0.014903대"],
        ["p2 전원 가동", "0.826446", "0.826446", "+0.006774"],
        ["p1 부분 가동", "0.165289", "0.165289", "+0.001355"],
        ["p0 전원 고장", "0.008264", "0.008264", "−0.008129 (반감)"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[2.0,1.8,1.7,2.5], size=12, row_h=0.52, bold_col0=True)
    code_block(s, 8.4, 1.95, 4.4, 2.1, [
        "RESULT,r2,0,0.9917355332818464,",
        "  1.8181818110167185,",
        "  0.826446277734872,",
        "  0.1652892555469744,",
        "  0.008264466718153545",
    ], size=9.5, title="stdout 원본")
    tx(s, 0.55, 4.85, 7.6, 1.4,
       "개선량 열이 15장의 유도값과 정확히 일치합니다 — 예측(유도)과 실행이 같은 숫자를\n"
       "독립적으로 만들어 냈습니다. 이것이 독립 검산의 완성 형태입니다.\n"
       "변화의 대부분은 p0→p2 이동(+0.0068)에서 옵니다.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 8.4, 4.35, 4.4, 1.7,
       "년 환산(파생) —\n"
       "p0 0.008264×8760h\n  = 72.4h/년\n"
       "143.6 → 72.4 (−71.2h).",
       size=12, color=MUTED, leading=1.4)
    note(s, "π 내역(p2·p1·p0)까지 대조하는 것이 9회차 대비 심화 — '어느 상태에서 어느 상태로' 이동이 보임.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "실행 결과 ③ — r3 = r2", "17장의 백미 — 3번째 인력은 계산상 존재하지 않습니다")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.0, 7.6, 2.3, [
        "RESULT,r2,0,0.9917355332818464,",
        "  1.8181818110167185,0.826446277734872,",
        "  0.1652892555469744,0.008264466718153545",
        "RESULT,r3,0,0.9917355332818464,",
        "  1.8181818110167185,0.826446277734872,",
        "  0.1652892555469744,0.008264466718153545",
    ], size=10, title="stdout 원본 — 두 줄을 겹쳐 보세요")
    rows = [
        ["지표", "r2", "r3", "차이"],
        ["가용도", "0.9917355332818464", "0.9917355332818464", "0"],
        ["평균 작동", "1.8181818110167185", "1.8181818110167185", "0"],
        ["p₂·p₁·p₀", "전부 동일", "전부 동일", "0"],
    ]
    tbl(s, 0.55, 4.7, 7.6, rows, col_w=[1.7,2.5,2.5,0.9], size=11, row_h=0.5, bold_col0=True)
    rect(s, 8.4, 2.0, 4.4, 3.9, fill=GTINT, round_=0.05)
    tx(s, 8.65, 2.25, 3.9, 0.4, "무엇이 증명되었나", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.65, 2.7, 3.95, 3.0,
       "다섯 지표 전부가 소수점 이하 끝자리\n(16자리)까지 r2와 동일합니다.\n\n"
       "•  유효 인력 = min(장비 2, 인력 3) = 2\n"
       "•  3번째 인력 토큰이 쓰이는 marking이\n    하나도 존재하지 않음\n"
       "•  CTMC → π → 지표 전 단계 동일\n\n"
       "run_sample extra_check가 동일성을\n자동 검증(차 <10⁻¹²).",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 6.85, 12.2, 0.5,
       "“인력 3명은 계산상 존재가 없다” — 9회차의 유도 예측이 실행값 17자리로 잠겼습니다.",
       size=13.5, bold=True, color=INK)
    note(s, "이 덱의 정점. '돈을 더 써도 모델이 모른다'는 구조적 사실 — 비용 논의(42장)로 자연 연결.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "기준값 대조표", "유도 vs 실행 — 여덟 개의 일치")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값(손계산)", "실제 실행값(Mercury)", "절대 오차"],
        ["r1 가용도", "0.983607 (13장)", "0.983607", "7.7×10⁻⁹"],
        ["r1 평균 작동", "1.803279 (13장)", "1.803279", "1.3×10⁻⁸"],
        ["r1 π₀ 전원고장", "0.016393 (13장)", "0.016393", "7.7×10⁻⁹"],
        ["r2 가용도", "0.991736 (14장)", "0.991736", "3.8×10⁻⁹"],
        ["r2 평균 작동", "1.818182 (14장)", "1.818182", "7.0×10⁻⁹"],
        ["r2 π₀ 전원고장", "0.008264 (14장)", "0.008264", "3.6×10⁻⁹"],
        ["r3 = r2 동일성", "예측 — 완전 동일 (17장)", "끝자리까지 동일", "0"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.5,3.2,3.1,1.6], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 6.15, 12.2, 0.5,
       "오차 출처 — direct(GTH) 수치해석 오차(10⁻⁸ 수준, 정밀도 10⁻⁷ 이내). 유도·실행 모두 유효합니다.",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 6.7, 12.2, 0.9,
       "run_sample.py의 허용오차는 5×10⁻⁷ — 수치오차보다 여유를 둔 실용값입니다. 관례대로 ‘기준값·실행값·\n"
       "절대 오차·오차 출처’를 한 표에 남기면 검증 기록이 완성됩니다(과제 양식).",
       size=13, color=MUTED, leading=1.35)
    note(s, "마지막 행(동일성 예측)도 대조표의 한 행으로 취급 — 예측의 종류가 '값'과 '관계' 둘임을 보여줌.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "개선량·한계 효과", "설계 질문의 답 — 실행값 기반")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "r1 (실측)", "r2 (실측)", "r3 (실측)", "한계 효과"],
        ["가용도", "0.983607", "0.991736", "0.991736", "+0.008129 → +0"],
        ["평균 작동(대)", "1.803279", "1.818182", "1.818182", "+0.014903 → +0"],
        ["π₀ 전원고장", "0.016393", "0.008264", "0.008264", "반감 → 동결"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.2,2.1,2.1,2.1,3.0], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.6, 12.0, 1.8, [
        ("개선은 1명째에서 끝", "r=2에서 이미 유효 인력이 포화(min(2,r)=2) — 3명째는 순수 여유(유휴)입니다"),
        ("유도값과의 일치", "개선량 열의 +0.008129·+0.014903는 15·18장 유도값과 동일 — 예측 확정"),
        ("읽는 문장", "“인력 한 명 추가로 전원고장 시간이 절반(143.6→72.4h/년)이 되고, 둘째부터는 변화가 없다”"),
    ], size=13, gap=8)
    note(s, "'한계 효과' 열이 종합 예제 보고서의 핵심 열. 9회차 34장 표에 r3 열과 한계효과 열을 더한 확장판.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "해석 — 왜 π₀만 줄어드나", "인력의 효과는 가장 깊은 상태에만 닿습니다")
    rows = [
        ["상태(#Up)", "r=1 π", "r=2 π", "변화의 의미"],
        ["2 (전원 가동)", "0.819672", "0.826446", "약간 증가"],
        ["1 (부분 가동)", "0.163934", "0.165289", "거의 불변"],
        ["0 (전원 고장)", "0.016393", "0.008264", "절반 — 유일한 큰 변화"],
    ]
    tbl(s, 0.55, 2.0, 7.4, rows, col_w=[2.1,1.5,1.5,2.3], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.25, 2.0, 4.55, 3.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 8.5, 2.25, 4.05, 0.4, "인과 사슬", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.5, 2.7, 4.1, 2.4,
       "인력 2명\n→ 두 번째 고장도 즉시 수리\n    (0→1 전이율 μ→2μ)\n→ 전원고장 상태 체류시간 절반\n→ π₀ 절반, 그 질량이 π₂·π₁으로\n→ 가용도 +0.81%p\n\n"
       "14장 비율표의 0.02→0.01이\n이 이야기의 숫자 버전입니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.9, 7.4, 1.4,
       "π₁이 거의 불변인 이유 — 1대만 고장난 상태는 인력 1명으로도 즉시 수리가 시작됩니다(대기 없음).\n"
       "인력 추가가 바꾸는 것은 ‘둘 다 고장난 순간의 고통’뿐이라는 해석이 보고서의 통찰 문장이 됩니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "'고통의 지점' 표현 — 설계 개입이 어디에 작동하는지 말하기. 42장 비용 논의(전원고장의 비용이 큰 조직일수록 r=2의 값↑).")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "단위를 바꿔 읽기", "0.008129는 큰가 작은가")
    cards = [
        ("전원고장 시간", "143.6 → 72.4 h/년", "π₀×8760h — 둘 다 죽어\n있는 시간이 연 71h 줄었습니다", AMBER),
        ("추가 가동", "+130.6 h/년", "E{#Up} 개선 0.014903대×8760h\n— 장비 가동시간 관점", GREEN_D),
        ("비율로 보면", "+0.81 %p", "98.36% → 99.17%.\n‘인건비 한 몫’과 비교할 크기", PRIMARY),
    ]
    for i, (t, v, d, c) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 2.0, 3.9, 2.5, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        tx(s, x+0.25, 2.25, 3.4, 0.35, t, size=13.5, bold=True, color=MUTED)
        tx(s, x+0.25, 2.65, 3.45, 0.5, v, size=19, bold=True, color=c)
        tx(s, x+0.25, 3.25, 3.45, 1.1, d, size=12, color=TEXT, leading=1.3)
    rect(s, 0.55, 4.9, 12.25, 1.4, fill=TINT, round_=0.05)
    tx(s, 0.85, 5.1, 11.7, 1.05,
       "같은 개선량의 세 가지 읽기 — 시간(h/년), 대수·시간(h/년), 비율(%p). 어느 단위가 의사결정을 움직이는지는\n"
       "조직마다 다릅니다. SLA(서비스 수준)가 ‘가용도 99%’라면 r2가 필요·충분이고, ‘전원고장 ≤ 연 100h’라면 r1로도 부족합니다.",
       size=13, color=TEXT, leading=1.4)
    footer(s, "파생 계산 관례 — 8760h=365일 환산값은 stdout에 없는 계산임을 기록에 남깁니다")
    note(s, "SLA 두 문장(99% vs 연 100h)이 같은 개선을 다르게 판정함 — '목표 설정이 결론을 만든다'가 18회차 주제와 직결.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "독립 검산 총정리", "오늘의 증거 지도 — 뼈대 ③의 완성")
    rows = [
        ["검증", "방법", "결과", "근거 장"],
        ["구조", "불변량 #Up+#Down=2·#Repairman=r", "통과", "16·28장"],
        ["수치-분포", "π 비율 (1:0.2:0.02)/1.22 등", "6자리 일치", "13·14·36장"],
        ["수치-합", "p₂+p₁+p₀ = 1 (실행값끼리)", "1.000000", "33장"],
        ["수치-기대", "E{#Up} = (2·1+0.2)/1.22", "일치", "13·16장"],
        ["관계", "개선량 = π₀ 감소 (부호·크기)", "일치", "15·37장"],
        ["관계", "r3 = r2 (유효 인력 포화)", "끝자리 동일", "35장"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[1.5,5.2,2.2,3.0], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.55, 12.2, 0.9,
       "여섯 검증이 각자 다른 경로입니다 — 하나가 틀려도 나머지가 잡아줍니다. 보고서의 ‘검증’ 절은 이 표를\n"
       "그대로 옮기면 되고, 각 행의 근거 장이 곧 재현 지점입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "16회차 검증 3층(구조·초깃값·수치)의 종합 예제 버전. '근거 장' 열이 셀프 체크를 유도.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "결과 요약", "뼈대 ④까지 완료")
    rows = [
        ["사실", "근거"],
        ["인력 1→2 : 가용도 0.983607→0.991736 (+0.81%p)", "33·34장 대조"],
        ["개선의 실체 — 전원고장 확률 절감(π₀ 반감)", "38장"],
        ["인력 3 — 다섯 지표 전부 r2와 끝자리까지 동일", "35장"],
        ["유도·실행 독립 일치 — 여섯 검증 통과", "36·40장"],
        ["유효 인력 상한 min(장비 수, 인력 수) 실증", "12·17·35장"],
    ]
    tbl(s, 0.55, 1.95, 8.0, rows, col_w=[5.2,2.8], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.85, 1.95, 3.95, 3.4, fill=ATINT, round_=0.05)
    tx(s, 9.1, 2.18, 3.45, 0.4, "남은 단계 ⑤ — 한계", size=13.5, bold=True, color=AMBER)
    tx(s, 9.1, 2.65, 3.5, 2.5,
       "숫자는 확정했습니다. 이제 —\n\n"
       "•  +0.008129는 인건비 한 몫의\n    값어치가 있는가? (42장)\n"
       "•  이 결론이 성립하는 조건은?\n    (43장)\n"
       "•  다음에 물을 질문은? (44장)",
       size=12.5, color=TEXT, leading=1.45)
    tx(s, 0.55, 5.4, 8.0, 0.8,
       "“얼마나”는 답했고 “할까 말까”는 아직 — 해석 다음 단계가 판단입니다.",
       size=14, bold=True, color=INK)
    note(s, "뼈대 ④→⑤ 전환 장. '모델은 값을 주고 판단은 사람이'가 다음 세 장의 목차.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "비용 관점 — 정답 없는 판단", "숫자는 판단의 재료일 뿐입니다")
    rows = [
        ["대안", "얻는 것(실측)", "비용의 성격", "판단 포인트"],
        ["r=1 유지", "가용도 98.36%\n전원고장 143.6h/년", "인건비 0", "전원고장의 업무 비용이 작다면 합리"],
        ["r=2 추가", "+0.81%p, 72.4h/년\nπ₀ 반감", "인건비 +1몫(상시)", "SLA 99% 요구 시 사실상 필수"],
        ["r=3 추가", "+0 (17자리 동일)", "인건비 +1몫(유휴)", "모델이 ‘아무 것도 약속 못 함’"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[1.5,3.1,2.9,4.7], size=11.5, row_h=0.72, bold_col0=True)
    rect(s, 0.55, 4.85, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.05, 11.7, 1.2,
       "보고서의 판단문 예 — “SLA가 가용도 99%라면 r=2가 필요·충분하다(0.991736 ≥ 0.99, r=3의 추가 효과는 0).\n"
       "전원고장 연 143.6h의 손실이 인건비를 넘는다면 r=2, 그렇지 않으면 r=1 — 근거는 본 표와 37장 개선량이다.”\n"
       "목표와 비용이 주어지면 답이 나옵니다 — 모델의 역할은 이 조건문을 숫자로 채우는 것까지입니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "'정답 없음'의 정직한 마무리 — 조건이 곧 답. 18회차는 목표(차단≤0.20)를 먼저 주고 시작하는 대칭 구조.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "어디까지 믿을 수 있나 — 모델의 한계", "결론의 유효 범위를 명시합니다")
    cards = [
        ("가정", "고장·수리가 지수분포\n(무기억)", "마모·점검 주기가 있으면\nπ가 달라질 수 있음 — 14회차 위상 참고", PRIMARY, TINT),
        ("범위", "장비 2대·λ=0.01·μ=0.1\n고정", "장비를 늘리면 유효 인력 상한이\n바뀌어 r의 답도 달라짐", AMBER, ATINT),
        ("빠진 것", "비용 모델 없음 —\n인건비·고장손실 수치 없음", "판단문의 빈칸(□)은 현장 데이터로\n채워야 완성됩니다", MUTED, RGBColor(0xF1,0xF4,0xF6)),
    ]
    for i, (t, a, d, c, tint) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 2.0, 3.9, 2.9, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.25, 3.4, 0.4, t, size=15, bold=True, color=c)
        tx(s, x+0.25, 2.72, 3.45, 0.75, a, size=12.5, bold=True, color=INK, leading=1.3)
        tx(s, x+0.25, 3.55, 3.45, 1.2, d, size=12, color=TEXT, leading=1.3)
    rect(s, 0.55, 5.25, 12.25, 1.1, fill=GTINT, round_=0.05)
    tx(s, 0.85, 5.45, 11.7, 0.85,
       "한계 명시는 약점이 아니라 신뢰의 표시 — “이 결론은 λ=0.01/h, μ=0.1/h, 장비 2대, 지수 가정에서만 유효하다”\n"
       "한 문장을 보고서에 적는 것이 종합 예제의 마지막 의무입니다(18회차가 정식화합니다).",
       size=13, color=TEXT, leading=1.4)
    note(s, "'다음 질문'의 목록이 곧 한계의 목록 — 한계 3장이 다음 설계 질문 후보로 이어지는 구조.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "다음 설계 질문 후보", "이 모델이 부르는 질문들")
    rows = [
        ["질문", "필요한 모델 변경", "답할 회차"],
        ["장비를 3대로 늘리면 인력 몇 명?", "Up tokens=3 — 유효 인력 상한 변화", "프로젝트/심화"],
        ["예비 부품을 늘리면 고장률이 낮아질까?", "λ 변경 실험 — 16회차 감도 골격", "심화"],
        ["대기 공간을 늘려 차단을 줄일까?", "15회차 대기열 — 용량 k 선택", "18회차 (다음)"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[5.0,4.4,2.8], size=12.5, row_h=0.66, bold_col0=True)
    _qnet_prev = None
    tx(s, 0.55, 4.45, 12.2, 0.5,
       "오늘의 질문이 자식 질문을 낳습니다 — 종합 예제는 하나로 끝나지 않습니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.05, 12.2, 1.0,
       "다음 회차는 세 번째 행 — 대기열 용량 선택입니다. 오늘의 재료(π 비율·개선량 표·조건 명시)가 그대로 쓰이고,\n"
       "‘가용도 대신 차단확률 목표’라는 새 지표가 주인공이 됩니다. 같은 뼈대, 다른 질문.",
       size=13, color=MUTED, leading=1.35)
    note(s, "18회차 예고의 F버전 — 47장(정식 예고)과 짝. 질문 생성 능력이 프로젝트 주제 선정의 실력.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "정리 — 뼈대와 총동원", "오늘 돌린 사이클의 최종 점검")
    steps = [("① 질문", "인력 추가의\n가용도 효과"),
             ("② 모델·보상", "shared2 계열\n+ metric 5"),
             ("③ 검산", "π·합·E·불변량\n6검증"),
             ("④ 해석", "r1·r2·r3\n개선량·한계"),
             ("⑤ 한계", "비용·조건·\n다음 질문")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*2.5
        rect(s, x, 2.1, 2.3, 1.6, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        tx(s, x+0.1, 2.3, 2.1, 0.35, t, size=12.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.08, 2.68, 2.14, 0.85, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
        if i < 4:
            arrow(s, x+2.31, 2.9, x+2.49, 2.9, color=PRIMARY, w=1.8)
    rows = [
        ["오늘의 재사용", "내용"],
        ["총동원 (4장 회수)", "marking(4)·불변량(5)·CTMC(6)·π(7)·보상(8)·비교(9)"],
        ["16회차 골격", "감도(Δ)·진단 4단계 — 검증 3층으로 재결합"],
        ["9회차 승계", "r1·r2 데이터 재인용 + R=3 예측의 실행 확정"],
    ]
    tbl(s, 0.55, 4.1, 12.2, rows, col_w=[2.3,9.9], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 6.15, 12.2, 0.5,
       "이 뼈대에 새 질문만 끼우면 18회차입니다 — 질문을 바꾸는 것이 실력의 마지막 조각.",
       size=13.5, bold=True, color=INK)
    note(s, "5단 카드는 6장과 동일 모양(완주 후 회수) — '한 바퀴 돌았다'는 시각 증거.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "확인 문제", "덱 안에 해설이 있습니다")
    qs = [
        ("Q1", "인력을 4명으로 늘리면 가용도는\n얼마인가?",
         "0.991736 그대로 — min(2,4)=2로\nr=2와 동일. 3·4번째는 전부 유휴\n(17·35장)."),
        ("Q2", "π₁(부분 가동)이 인력 추가에도\n거의 변하지 않은 이유는?",
         "1대 고장 상태는 인력 1명으로도\n수리가 즉시 시작 — 대기가 없음.\n변하는 것은 π₀뿐(38장)."),
        ("Q3", "이 결론이 무효가 되는 조건 하나를\n말해 보라.",
         "예) 장비가 3대로 늘면 유효 인력\n상한이 3으로 — r=2와 3이 달라짐.\n조건 명시의 의미(43장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.55 + (i % 3)*4.15
        rect(s, x, 2.0, 3.9, 3.7, fill=TINT if i % 2 == 0 else GTINT, round_=0.06)
        tx(s, x+0.25, 2.25, 1.0, 0.4, no, size=18, bold=True, color=PRIMARY)
        tx(s, x+0.25, 2.75, 3.4, 1.1, q, size=13.5, bold=True, color=INK, leading=1.3)
        tx(s, x+0.25, 4.0, 3.45, 1.55, "해설 — " + a, size=11.5, color=MUTED, leading=1.35)
    tx(s, 0.55, 6.1, 12.2, 0.6,
       "해설 근거 — Q1은 12·17장, Q2는 38장, Q3은 43장. 세 문제 모두 '조건'을 묻고 있습니다.",
       size=12.5, color=MUTED)
    note(s, "Q1은 35장 논리의 일반화(r≥2 전부 동일). Q3은 개방형 — 여러 답 인정하되 조건 언어로 말하게 하기.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "다음 회차 예고", "종합 예제 ② 대기열 용량 선택 — 18회차")
    pn_model(s, 0.7, 2.2, 5.6, 2.4,
             places=[("generated", 0.24, 0.25, 0), ("buffer", 0.78, 0.25, 0),
                     ("free", 0.63, 0.75, 3)],
             transitions=[("generate", 0.05, 0.25, "timed", None),
                          ("enter", 0.50, 0.25, "imm", None),
                          ("loss", 0.47, 0.75, "imm", None),
                          ("service", 0.86, 0.45, "timed", None)],
             arcs=[("generate", "generated", "io", None), ("generated", "enter", "io", None),
                   ("enter", "buffer", "io", None), ("free", "enter", "io", None),
                   ("generated", "loss", "io", None), ("free", "loss", "inh", None),
                   ("buffer", "service", "io", None), ("service", "free", "io", None)],
             place_d=0.54, size=9.5)
    tx(s, 0.7, 4.85, 5.6, 0.55, "15회차 대기열 net — 오늘 뼈대의 새 재료\n(free 토큰=k가 선택 변수)",
       size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
    bullets(s, 6.8, 2.2, 6.0, 3.8, [
        ("설계 질문", "“차단확률 20% 이하를 보이는 가장 작은 용량 k는?”"),
        ("후보 비교", "k=1..4 실행값 — 만원 0.4444 / 0.2623 / 0.1734 / 0.1218"),
        ("선택과 트레이드오프", "목표 만족 최소 k + 평균 고객 증가의 대가"),
        ("마지막 회차", "재현 패키지 — 실행 명령·기록·보고서 관례 총정리"),
    ], size=13, gap=10)
    note(s, "오늘 뼈대 5단이 그대로 반복되고 질문만 교체됨을 강조 — 18회차는 '질문에 목표 숫자가 있는' 버전.")

# ---------- H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "17회차 마무리 — 오늘의 한 줄", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "48 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.4, 11.6, 1.3,
       "“인력 2명이면 전원고장이 반값이 되고, 3명째는\n계산에조차 존재하지 않는다 — 유효 인력 = min(장비, 인력).”",
       size=22, bold=True, color=WHITE, leading=1.35)
    items = [
        ("뼈대", "질문→모델→검산→해석→한계 5단 완주"),
        ("유도", "(1:0.2:0.02)/1.22 vs (1:0.2:0.01)/1.21"),
        ("실행", "0.983607 / 0.991736 / 0.991736(r3=r2 끝자리 동일)"),
        ("검증", "π 합·E·불변량·개선량·동일성 — 6검증"),
        ("판단", "+0.81%p vs 인건비 — 조건이 답을 만든다"),
    ]
    for i, (t, d) in enumerate(items):
        x = 0.9 + (i % 3)*3.95; y = 3.3 + (i//3)*1.6
        rect(s, x, y, 3.65, 1.3, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.22, y+0.18, 3.2, 0.35, t, size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.22, y+0.56, 3.25, 0.65, d, size=10.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.25)
    note(s, "한 줄 요약은 과정 전체에서 반복될 공식 — '유효 인력' 표현을 칠판에 남겨두고 18회차에서 재사용.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "17회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "E{#Up}가 1.818182 = 2.2/1.21임을\nπ로 검산하라.",
         "(2×1 + 1×0.2)/1.21\n= 2.2/1.21 = 1.818182 —\n13·16장 방식의 r=2 버전."),
        ("Q2", "고장률 λ가 2배(0.02/h)가 되면\nr=2의 가용도는?",
         "비율 (1 : 0.4 : 0.04)/1.44.\navail = 1.4/1.44 = 0.972222.\n(9회차 46장 절차 재적용.)"),
        ("Q3", "오늘 보고서에서 ‘왜 0.991736을\n믿는가’에 답하는 한 문장은?",
         "“독립 경로 두 개(π 유도·Mercury\n실행)가 6자리 일치하고 오차 출처가\n수치오차(10⁻⁸)임을 확인했다.”"),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.15, q, size=13, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "과제 — 오늘 5단 뼈대를 r=4 모델로 한 바퀴 더 돌려 보기(예측 메모·stdout 첨부).",
       size=12, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q2 avail 0.972222=1.4/1.44 — 9회차 45장(λ 대칭)의 오늘 버전. Q3은 8장 독립 검산 정의를 문장으로.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 18회차(마지막)에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 11.0, 1.0, "다음 주제 — 종합 예제 ② 대기열 용량 선택",
       size=28, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.5, 0.9,
       "“차단확률 20% 이하”라는 목표를 만족하는 가장 작은 k를 고릅니다.\n"
       "오늘의 뼈대에 목표 숫자가 얹히고, 과정 전체의 재현 관례로 마무리합니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "마지막 회차 예고 — 15회차 모델·16회차 감도·17회차 뼈대가 전부 소진되는 피날레. 보고서 관례(4–6쪽) 안내로 닫는다.")
