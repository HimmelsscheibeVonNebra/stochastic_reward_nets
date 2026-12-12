# -*- coding: utf-8 -*-
"""15회차 슬라이드 26–50번 — 유한 용량 대기열."""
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
GREEN_D = RGBColor(0x14, 0x6A, 0x3A)

# π 비율 계산값(손계산 기준값)
RHO = 0.8

def _s(n, d):
    return f"{n/d:.6f}"

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", ".mry 전문 — mm11.mry", "CLI 모델 파일의 실제 내용 전체")
    chip(s, 0.55, 1.62, "모식도")
    code_block(s, 0.55, 2.05, 7.6, 4.6, [
        [("SPN MM11 {", "E8EDF2")],
        [(" place buffer;", "E8EDF2")],
        [(" place free(tokens=1);", "7FD1A8")],
        [(" place generated;", "E8EDF2")],
        [(" immediateTransition enter(inputs=[generated,free],", "E8EDF2")],
        [("   outputs=[buffer]);", "E8EDF2")],
        [(" immediateTransition loss(inputs=[generated],", "E8EDF2")],
        [("   inhibitors=[free]);", "7FD1A8")],
        [(" timedTransition generate(outputs=[generated], delay=1.25);", "E8EDF2")],
        [(" timedTransition service(inputs=[buffer], outputs=[free], delay=1);", "E8EDF2")],
        [(" metric full = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#buffer=1}\");", "7FD1A8")],
        [(" metric nq = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"E{#buffer}\");", "E8EDF2")],
        [(" metric busy = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#buffer>0}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("main { ... println(\"RESULT,mm11,0,\"..f..\",\"..n..\",\"..b); }", "8FA8BC")],
    ], size=10, title="models/mm11.mry (실제 파일, main 요약 표기)")
    tx(s, 8.5, 2.2, 4.35, 4.1,
       "읽는 포인트 —\n\n"
       "•  초록 1: free(tokens=1) — 용량 k.\n"
       "    19장 체크리스트의 '억제' 칸이\n"
       "    초록 2: inhibitors=[free]\n"
       "•  초록 3: P{#buffer=1} — k가 식에도 등장\n"
       "•  즉시/immediate, timed 두 종류가\n"
       "    파일에서도 구분됩니다\n\n"
       "구조는 매뉴얼 Figure 334의 M/M/1/K\n예제 패턴 그대로입니다.",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "main{}은 f·n·b 세 solve와 println 한 줄(전문은 models/mm11.mry 참조). 초록 세 곳이 k가 사는 곳 — 다음 장 diff의 대상.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "mm11 → mm12 — 한 줄 실험", "용량을 바꾸는 것 = 숫자 두 곳")
    code_block(s, 0.55, 2.05, 7.6, 2.5, [
        [("SPN MM12 {", "E8EDF2")],
        [(" place buffer;", "E8EDF2")],
        [(" place free(tokens=2);", "7FD1A8")],
        [(" place generated;", "E8EDF2")],
        [(" ... enter·loss·generate·service 동일 ...", "8FA8BC")],
        [(" metric full = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#buffer=2}\");", "7FD1A8")],
        [(" ... nq·busy·main 동일 (태그만 mm12) ...", "8FA8BC")],
    ], size=10.5, title="mm12.mry — mm11과의 차이는 초록 두 줄")
    rows = [
        ["항목", "mm11 (k=1)", "mm12 (k=2)", "고정 여부"],
        ["free 초기 토큰", "1", "2", "변경"],
        ["metric full 식", "P{#buffer=1}", "P{#buffer=2}", "변경"],
        ["delay·enter·loss·service", "동일", "동일", "고정"],
    ]
    tbl(s, 0.55, 4.85, 7.6, rows, col_w=[2.3,1.8,1.8,1.5], size=11.5, row_h=0.5, bold_col0=True)
    rect(s, 8.5, 2.05, 4.35, 3.1, fill=GTINT, round_=0.05)
    tx(s, 8.75, 2.28, 3.85, 0.4, "왜 식도 바꿔야 하나", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.75, 2.75, 3.9, 2.2,
       "만원의 정의가 #buffer=k이므로 k가\n바뀌면 P{#buffer=k}의 k도 함께.\n\n"
       "nq(E{#buffer})·busy(P{#buffer>0})는\nk와 무관한 식 — 그대로 둡니다.\n\n"
       "이 '두 곳만 고친다'가 16회차\n스윕의 절차가 됩니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 8.5, 5.35, 4.35, 0.5, "GUI라면 — Place Properties의 Marking과\nmetric 식 두 곳만 수정합니다.",
       size=12, color=MUTED, leading=1.3)
    note(s, "'용량 파라미터가 두 군데 산다'는 실수의 온상 — Definitions로 K 하나로 묶는 동기(25장) 재강조.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "net 구조 읽기", "여덟 arc가 각자 맡은 일")
    chip(s, 0.55, 1.62, "모식도")
    _qnet(s, 0.55, 2.25, w=7.4, h=2.6, k=2)
    tx(s, 0.55, 5.1, 7.4, 0.4, "buffer + free = k 항상 성립 — 자리 토큰의 순환",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["arc", "역할"],
        ["generate → generated", "도착 생성(유일한 외부 입력)"],
        ["generated → enter", "판정 요청"],
        ["free → enter", "자리 예약(소비)"],
        ["enter → buffer", "입장 확정"],
        ["buffer → service", "서비스 착수"],
        ["service → free", "자리 반환"],
        ["generated → loss", "거절 — 토큰 소멸"],
        ["free ⇢ loss (억제)", "free=0일 때만 발화 허용"],
    ]
    tbl(s, 8.2, 2.0, 4.65, rows, col_w=[2.1,2.55], size=10.5, row_h=0.42, bold_col0=True)
    tx(s, 8.2, 5.7, 4.65, 0.5, "loss의 출력이 없습니다 — 도착 토큰은 그냥 사라집니다.",
       size=12, bold=True, color=PRIMARY, leading=1.25)
    note(s, "8개 arc를 소리 내어 읽어주면 모델이 문장이 됨. '출력 없는 전이'는 2회차 흡수의 즉시 전이 버전.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "Token Game ① — 자리가 있을 때", "enter만 초록, loss는 억제로 꺼져 있습니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig98_token_game_on.png", 0.6, 2.05, 7.2, 4.1)
    tx(s, 0.6, 6.25, 7.2, 0.3, "Token Game On (매뉴얼 Figure 98) — 활성 전이가 초록으로 강조",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["전이", "활성 조건", "지금(2,0,1)", "판정"],
        ["enter", "generated≥1, free≥1", "성립", "활성 — 입장"],
        ["loss", "generated≥1, free=0", "free=2로 실패", "억제됨"],
        ["service", "buffer≥1", "buffer=0", "비활성"],
    ]
    tbl(s, 8.1, 2.15, 4.75, rows, col_w=[0.9,1.85,1.15,1.15], size=11, row_h=0.62, bold_col0=True)
    tx(s, 8.1, 5.0, 4.75, 1.2,
       "marking (#buffer,#free,#generated) = (2,0,1)이 아니라\n(0,2,1) — 그림의 net은 매뉴얼 예시,\n판정 표는 우리 marking 기준입니다.\n자리가 있는 한 도착은 절대 버려지지 않습니다.",
       size=11.5, color=MUTED, leading=1.35)
    note(s, "Token Game은 '순서 검증' 도구(1회차 원칙). 매뉴얼 net과 우리 net의 marking 표기를 혼동하지 않도록 표 기준을 명시.")

def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "D", "Token Game ② — 만원일 때", "이번엔 loss만 초록입니다")
    chip(s, 0.55, 1.62, "모식도")
    _qnet(s, 0.7, 2.25, w=6.4, h=2.6, k=0, buf=2, gen=1, size=10, place_d=0.58)
    tx(s, 0.7, 5.15, 6.4, 0.4, "marking (2, 0, 1) — buffer=2(만원), free=0",
       size=12.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
    rows = [
        ["전이", "활성 조건", "지금(2,0,1)", "판정"],
        ["enter", "generated≥1, free≥1", "free=0 — 입력 부족", "비활성"],
        ["loss", "generated≥1, free=0", "성립(억제 해제)", "활성 — 거절"],
        ["service", "buffer≥1", "buffer=2", "활성 — 만원 퇴장"],
    ]
    tbl(s, 7.4, 2.15, 5.45, rows, col_w=[0.9,1.9,1.5,1.35], size=11.5, row_h=0.62, bold_col0=True)
    tx(s, 7.4, 5.0, 5.45, 1.3,
       "loss와 service가 동시에 활성입니다 — 경쟁이 아니라\n서로 다른 토큰을 씁니다(generated / buffer).\n"
       "loss를 발화시키면 generated가 사라지고 marking은\n그대로 (2,0,0) — 도착만 없던 일이 됩니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "'버려지는 도착'을 눈으로 보는 장. Undo 후 service를 발화하면 (1,1,0) — 자리가 하나 나면서 다음 도착은 다시 enter.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "D", "조작 정리와 전환", "실행 앞 상태 점검")
    rows = [
        ["구성", "설정", "비고"],
        ["place 3개", "buffer(0) · free(k) · generated(0)", "k=1 → mm11, k=2 → mm12"],
        ["즉시 2개", "enter, loss (억제 free)", "weight·priority 기본값"],
        ["timed 2개", "generate 1.25h, service 1h", "단일 서버(M/M/1)"],
        ["metric 3개", "full·nq·busy", "stationary, direct"],
        ["Token Game", "여유→enter / 만원→loss 확인", "구조 검증 완료"],
    ]
    tbl(s, 0.55, 1.95, 8.15, rows, col_w=[1.5,3.9,2.7], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.15, 8.15, 0.8,
       "이제 남은 질문 — 손으로 예약한 0.444444와 0.262295·0.852459·0.590164가\n그대로 나오는가? 결과를 읽습니다.",
       size=14, bold=True, color=INK, leading=1.3)
    rect(s, 8.95, 2.0, 3.9, 3.5, fill=ATINT, round_=0.05)
    tx(s, 9.2, 2.22, 3.4, 0.4, "관찰 계획", size=13.5, bold=True, color=AMBER)
    tx(s, 9.2, 2.68, 3.45, 2.6,
       "두 모델 × 세 지표 = 여섯 숫자.\n\n"
       "대조 상대 —\n"
       "• mm11: 0.444444 ×3 (17장)\n"
       "• mm12: 0.262295 / 0.852459 /\n   0.590164 (15·17장)\n\n"
       "일치 기준 — 소수 6자리\n(해석 정밀도 10⁻⁷).",
       size=12, color=TEXT, leading=1.4)
    note(s, "약 105분 경과. 실행·해석 35분 + 비교·마무리로. 관찰 대상을 먼저 못박으면 결과 장이 표 읽기로 짧아짐.")

# ---------- E. 실행과 결과 ----------
def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "E", "실행 방법", "한 줄 명령 — 7회차와 같은 절차")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.6, 2.75, [
        [("$ java -jar Mercury6.2.jar -cli mm11.mry", "8FA8BC")],
        [("$ java -jar Mercury6.2.jar -cli mm12.mry", "8FA8BC")],
        [("", "E8EDF2")],
        [("EIC", "7FD1A8")],
        [("RESULT,mm11,0,0.4444444444444444,", "E8EDF2")],
        [("  0.4444444444444444,0.4444444444444444", "E8EDF2")],
        [("RESULT,mm12,0,0.26229506351396237,", "E8EDF2")],
        [("  0.8524589876883859,0.5901639241744235", "E8EDF2")],
    ], size=11, title="실행 명령과 출력 원본")
    tx(s, 8.5, 2.2, 4.35, 3.6,
       "패키지 실행기 —\n\n"
       "  python3 run_sample.py\n\n"
       "mm11·mm12 두 모델을 실행하고\n기준값 5개와 자동 대조합니다\n"
       "(허용오차 5×10⁻⁸).\n"
       "원본 stdout은 results/에 보존.",
       size=12.5, color=TEXT, leading=1.45)
    rect(s, 0.55, 5.15, 12.25, 1.15, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.35, 11.7, 0.85,
       "출력 형식 — RESULT,태그,시각,full,nq,busy. 시각 칸의 0은 정상상태 해석(특정 시각 없음)의 표시입니다.\n"
       "자릿수는 Mercury 출력 그대로 보존합니다(1회차 관례).",
       size=13, color=TEXT, leading=1.3)
    note(s, "강의실에서는 run_sample.py 실행 장면과 results/mm12_stdout.txt를 열어 보여주는 것으로 충분.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "E", "실행 결과 ① — M/M/1/1", "세 지표가 모두 0.444444")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "식", "실행값(mm11)", "기준값(14장)", "판정"],
        ["full 차단확률", "P{#buffer=1}", "0.444444", "0.444444", "일치"],
        ["nq 평균 고객", "E{#buffer}", "0.444444", "0.444444", "일치"],
        ["busy 가동률", "P{#buffer>0}", "0.444444", "0.444444", "일치"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.8,1.7,1.7,1.7,0.9], size=12, row_h=0.52, bold_col0=True)
    code_block(s, 8.4, 1.95, 4.4, 1.7, [
        "EIC",
        "RESULT,mm11,0,0.4444444444444444,",
        "  0.4444444444444444,",
        "  0.4444444444444444",
    ], size=10, title="stdout 원본")
    tx(s, 0.55, 4.4, 7.6, 0.5,
       "셋이 같은 이유 — 상태가 0과 1뿐이므로 E{#buffer} = P{#buffer=1} = P{#buffer>0} (38장).",
       size=13.5, bold=True, color=INK)
    tx(s, 0.55, 5.05, 7.6, 1.0,
       "읽기 — 도착 100명 중 44명이 차단됩니다. 처리율 X = busy×μ = 0.444444명/h\n"
       "(λ=0.8의 절반도 못 흘림). 자리가 하나뿐인 시스템의 손실이 생각보다 큽니다.",
       size=13, color=TEXT, leading=1.35)
    tx(s, 8.4, 3.95, 4.4, 1.6,
       "오차 — 실행값과 기준값의 차는\n0(정확히 같은 자릿수). 2상태는\ndirect(GTH)가 닫힌 해를 줍니다.\n"
       "0.444444 = 0.8/1.8 = 4/9.",
       size=12, color=MUTED, leading=1.4)
    note(s, "'같은 숫자 세 개'가 이상해 보이면 38장으로. 44% 차단은 18회차가 'k를 늘려라'가 되는 출발 숫자.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "E", "실행 결과 ② — M/M/1/2", "예약한 네 숫자와 대조합니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "실행값(mm12)", "기준값(15·17장)", "절대 오차"],
        ["full 만원확률", "0.262295", "0.262295", "1.8×10⁻⁸"],
        ["nq 평균 고객(명)", "0.852459", "0.852459", "2.9×10⁻⁸"],
        ["busy 가동률", "0.590164", "0.590164", "1.0×10⁻⁸"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[2.0,1.9,2.0,1.6], size=12.5, row_h=0.56, bold_col0=True)
    code_block(s, 8.4, 1.95, 4.4, 1.9, [
        "EIC",
        "RESULT,mm12,0,0.26229506351396237,",
        "  0.8524589876883859,",
        "  0.5901639241744235",
    ], size=10, title="stdout 원본")
    tx(s, 0.55, 4.5, 7.6, 0.5, "여섯 숫자 전부 소수 6자리 일치 — 모델·손계산·실행이 서로를 확인합니다.",
       size=14, bold=True, color=GREEN_D)
    tx(s, 0.55, 5.15, 7.6, 1.0,
       "자릿수의 정체 — 10⁻⁸ 자리의 미세 차는 direct(GTH) 수치해석의 계산 오차입니다(해석 정밀도 10⁻⁷ 이내).\n"
       "기준값 대조 관례(계획서): 절대 오차와 그 출처를 함께 기록합니다.",
       size=13, color=TEXT, leading=1.35)
    tx(s, 8.4, 4.15, 4.4, 1.8,
       "π 전체(기준값) —\n"
       "(0.409836, 0.327869, 0.262295)\n"
       "합 = 1 검산 완료(15장).\n\n"
       "만원 0.262295는 π₂ 자체 —\n별도 계산 없이 metric full이\n곧 차단확률입니다.",
       size=12, color=MUTED, leading=1.4)
    note(s, "오차 출처 설명이 검증 교육의 핵심(2회차 36장 관례). π₂=metric full임을 명확히 — '만원확률=π의 마지막 항'.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "E", "기준값 대조표", "오늘 결과 검증 전체 — 유도 vs 실행")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값(손계산)", "실제 실행값(Mercury)", "절대 오차"],
        ["M/M/1/1 차단확률 π₁", "0.444444 (14장)", "0.444444 (mm11)", "0"],
        ["M/M/1/1 평균 고객", "0.444444", "0.444444 (mm11)", "0"],
        ["M/M/1/2 만원확률 π₂", "0.262295 (15장)", "0.262295 (mm12)", "1.8×10⁻⁸"],
        ["M/M/1/2 평균 고객", "0.852459 (17장)", "0.852459 (mm12)", "2.9×10⁻⁸"],
        ["M/M/1/2 가동률", "0.590164 (17장)", "0.590164 (mm12)", "1.0×10⁻⁸"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[3.0,2.9,3.3,1.6], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.3, 12.2, 0.5,
       "run_sample.py가 이 대조를 자동 수행합니다 — 허용오차 5×10⁻⁸, 5개 항목 전부 통과.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.9, 12.2, 0.9,
       "관례 정리 — 수치해석 결과는 '기준값 + 절대 오차 + 오차 출처' 세 가지를 세트로 기록합니다.\n"
       "오늘의 출처는 direct(GTH) 계산 오차(10⁻⁸ 수준) — 유한 시간 잔여(2회차)와는 다른 종류입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "과제 보고서의 대조표 양식. 2회차와 오차 종류가 다름을 비교하게 하면 '오차의 출처 말하기'가 정착됨.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "E", "검산 — 처리율 두 경로", "같은 양을 세는 두 방법이 일치해야 합니다")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["경로", "식", "대입", "값(명/h)"],
        ["서버 관점", "μ × busy(실행값)", "1 × 0.5901639241744235", "0.590164"],
        ["고객 관점", "λ(1 − π₂)", "0.8 × (1 − 0.262295)", "0.590164"],
        ["판정", "두 값 일치", "—", "일치"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.4,2.1,2.7,1.3], size=12, row_h=0.56, bold_col0=True)
    rect(s, 8.45, 2.0, 4.35, 2.9, fill=GTINT, round_=0.05)
    tx(s, 8.7, 2.25, 3.85, 0.4, "이 검산이 말해 주는 것", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.7, 2.7, 3.9, 2.0,
       "•  서버가 바빴던 시간(실측 busy)이\n    손계산 π와 정합\n•  버려지지 않은 도착의 흐름 =\n    서비스 완료의 흐름\n•  λ ≠ X 확인(0.8 vs 0.59)\n\n모델·π·metric이 한 덩어리로 검증됩니다.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.35, 7.6, 1.4,
       "λ(1−π₂) 계산 — 1−0.262295 = 0.737705는 '수용되는 도착의 비율'. π₀가 아니라 (1−π₂)임에 주의:\n"
       "빈 가게 순간의 도착도 결국 서비스를 받습니다. mm11에서도 같습니다 — X = 0.8×(1−0.444444) = 0.444444.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "파생 계산 관례 — μ×busy·λ(1−π₂)는 stdout에 없는 계산값임을 기록에 남깁니다")
    note(s, "'1−π₀이 아니라 1−π_k'가 이 장의 함정. mm11에서 (1−π₀)=(1−π_k)라 우연히 같지만 k≥2부터 갈림 — 38장과 연결.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "E", "M/M/1/1 vs M/M/1/2", "자리 하나가 만든 차이")
    chip(s, 0.55, 1.62, "실행값")
    rows = [
        ["지표", "k=1 (mm11)", "k=2 (mm12)", "변화"],
        ["차단확률", "0.444444", "0.262295", "−0.182149 (44%→26%)"],
        ["평균 고객(명)", "0.444444", "0.852459", "+0.408015"],
        ["가동률", "0.444444", "0.590164", "+0.145720"],
        ["처리율(명/h)", "0.444444", "0.590164", "+0.145720"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.0,2.2,2.2,3.4], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 5.05, 12.0, 1.6, [
        ("차단 18%p 감소", "자리 하나로 거절의 4할(0.182/0.444)을 없앱니다 — 첫 추가 자리의 효과가 가장 큽니다"),
        ("처리율 +33%", "0.4444→0.5902(상대) — 버리던 도착을 흘려보내기 시작합니다"),
        ("대가", "평균 재고(고객) 0.44→0.85명 — 대기 비용이 0에서 생깁니다"),
    ], size=13, gap=8)
    note(s, "'첫 자리의 한계 효과가 크다'는 16·18회차 스윕의 전조. k=3(0.1734)은 차단을 절반로 못 줄임 — 42장에서 확인.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "E", "k=1의 특이함 — 세 지표가 같다", "상태가 둘뿐이면 셋 다 한 식입니다")
    rows = [
        ["지표", "일반식", "k=1에서는"],
        ["차단확률", "π_k", "π₁"],
        ["평균 고객 E{#buffer}", "Σ n·π_n", "0·π₀ + 1·π₁ = π₁"],
        ["가동률 P{#buffer>0}", "1 − π₀", "π₁ (π₀+π₁=1)"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[2.6,2.0,2.6], size=13, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.4, 7.3, 1.2,
       "그래서 mm11의 실행값 세 칸이 전부 0.444444였습니다(33장) — 버그가 아니라 구조의 결과.\n"
       "k≥2부터 세 지표가 갈라집니다(π₂ ≠ 1−π₀ ≠ E{#buffer}).",
       size=13.5, color=TEXT, leading=1.35)
    rect(s, 8.15, 2.0, 4.65, 3.3, fill=ATINT, round_=0.05)
    tx(s, 8.4, 2.25, 4.15, 0.4, "경계 사례로 배운다 (검증 관례)", size=13.5, bold=True, color=AMBER)
    tx(s, 8.4, 2.72, 4.2, 2.4,
       "k=1은 모델의 '경계값'입니다.\n\n"
       "•  세 지표가 우연히 같음 →\n    실행값 중복은 정상 신호\n"
       "•  k=0이면? buffer 항상 0,\n    전부 loss — 16회차의 오류\n    모델(mm12_broken)이 바로 이 상태",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "경계 사례 검증은 계획서 검증 목표의 하나. mm12_broken(free=0) 사전 포석 — '만원확률 0'이 최악의 신호일 수 있음.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "E", "π 분포를 나란히", "확률 질량이 어떻게 놓이는지")
    rows1 = [
        ["#buffer", "0", "1"],
        ["M/M/1/1 π", "0.555556", "0.444444"],
    ]
    tbl(s, 0.55, 2.1, 5.3, rows1, col_w=[1.7,1.8,1.8], size=13, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 3.25, 5.3, 0.35, "k=1 — 두 상태", size=12.5, bold=True, color=PRIMARY)
    rows2 = [
        ["#buffer", "0", "1", "2"],
        ["M/M/1/2 π", "0.409836", "0.327869", "0.262295"],
    ]
    tbl(s, 0.55, 3.95, 5.3, rows2, col_w=[1.45,1.3,1.3,1.3], size=13, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.1, 5.3, 0.35, "k=2 — 세 상태", size=12.5, bold=True, color=PRIMARY)
    # 세로 막대 시각화(개념용 — 표 대신 막대 rect)
    x0 = 6.6
    for gi, (vals, base) in enumerate([([0.555556, 0.444444], 1.0), ([0.409836, 0.327869, 0.262295], 1.0)]):
        bx = x0 + gi*3.3
        tx(s, bx, 1.95, 3.0, 0.3, "k=%d의 π" % (gi+1), size=12.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        bw = 0.62; gap = 0.16
        for i, v in enumerate(vals):
            hh = v*3.0
            xx = bx + 0.25 + i*(bw+gap)
            rect(s, xx, 5.3-hh, bw, hh, fill=PRIMARY if i == 0 else (TINT if v < 0.4 else PRIM_D),
                 line=None)
            tx(s, xx-0.19, 5.34, 1.0, 0.28, str(i), size=11.5, color=MUTED, align=PP_ALIGN.CENTER)
            tx(s, xx-0.19, 5.3-hh-0.30, 1.0, 0.26, f"{v:.3f}", size=10.5, bold=True,
               color=INK, align=PP_ALIGN.CENTER)
        tx(s, bx, 5.65, 3.0, 0.3, "가로축 = #buffer", size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    tx(s, 6.6, 6.1, 6.2, 0.5,
       "k가 커질수록 질량이 오른쪽 상태로도 퍼집니다 — 만원(마지막 칸)의 막대가 곧 차단확률.",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "막대 높이가 곧 π — '차단확률=분포의 끝값'을 눈으로. 42장 k 스윕 예고 그림으로 재사용되는 시각.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "E", "숫자를 운영 문장으로", "보고서에는 해석이 필요합니다")
    cards = [
        ("만원 0.262295", "도착 100명 중 26명이\n문을 돌아섭니다 — 4명 중 1명 꼴", AMBER, ATINT),
        ("처리율 0.590164명/h", "한 시간에 0.59명을 끝냅니다\n— 8시간이면 약 4.7명", PRIMARY, TINT),
        ("평균 0.852459명", "임의의 순간 매장 안 사람\n기대치 — 대기석 1개로 충분", GREEN_D, GTINT),
    ]
    for i, (t, d, c, tint) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 2.0, 3.9, 2.35, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.25, 3.4, 0.4, t, size=15, bold=True, color=c)
        tx(s, x+0.25, 2.78, 3.45, 1.4, d, size=13, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.75, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.95, 11.7, 1.15,
       "판단의 뼈대 — 차단확률은 고객 손실 비용, 평균 고객은 공간·대기 비용, 처리율은 매출 흐름에 대응합니다.\n"
       "세 지표를 함께 놓아야 '자리를 늘릴 것인가'를 논할 수 있습니다 — 이 판단 구조를 정식으로 다루는 것이 18회차입니다.",
       size=13.5, color=TEXT, leading=1.4)
    footer(s, "8시간 4.7명 = 0.590164×8 — 파생 계산(기록에 계산식 남기기)")
    note(s, "'숫자 → 문장 → 판단' 변환 연습. 매출·공간 비용 수치를 붙이면 18회차 보고서 예습이 됨.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "E", "결과 요약", "오늘 실행으로 확보한 사실")
    rows = [
        ["사실", "근거"],
        ["π 비율 (1:ρ:…:ρᵏ)은 실험값과 6자리 일치", "mm11·mm12 대조(35장)"],
        ["차단확률 = metric full = π_k", "0.262295 직접 대응(34장)"],
        ["처리율은 두 경로에서 같다", "μ·busy = λ(1−π₂) = 0.590164(36장)"],
        ["k=1에서 세 지표가 같다", "상태 2개의 구조적 결과(38장)"],
        ["자리 1개 추가로 차단 44%→26%", "mm11 vs mm12(37장)"],
    ]
    tbl(s, 0.55, 1.95, 8.0, rows, col_w=[4.6,3.4], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.85, 1.95, 3.95, 3.4, fill=TINT, round_=0.05)
    tx(s, 9.1, 2.18, 3.45, 0.4, "다음 질문(16회차)", size=13.5, bold=True, color=PRIMARY)
    tx(s, 9.1, 2.65, 3.5, 2.5,
       "k를 1 더 늘리면 0.1734?\n(18장 예측 — 실측 예정)\n\n"
       "서비스를 2배 빠르게 하면?\n(μ가 k와 같은 축인가)\n\n"
       "그리고 — 모델이 조용히 죽는\n경우는 어떻게 알아채나.",
       size=12.5, color=TEXT, leading=1.45)
    tx(s, 0.55, 5.4, 8.0, 0.8,
       "예측·대조·검산의 사이클이 한 바퀴 돌았습니다 — 다음 회차는 이 사이클을\n파라미터 여러 개에 적용하고, 고장난 모델을 해부합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "여기서 16회차 예고 3개(용량·속도·오류)를 전부 던져두면 다음 회차 도입이 매끄러움.")

# ---------- F. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "F", "k를 계속 늘리면 — 예측 회수", "π 공식 하나로 k 전체를 예측합니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["k", "비율 (1:ρ:…:ρᵏ)", "분모", "π_k 만원확률", "실행값"],
        ["1", "1 : 0.8", "1.8", "0.444444", "mm11 — 일치(33장)"],
        ["2", "1 : 0.8 : 0.64", "2.44", "0.262295", "mm12 — 일치(34장)"],
        ["3", "1 : 0.8 : 0.64 : 0.512", "2.952", "0.173442", "16회차 mm13 예정"],
        ["4", "(… : 0.4096)", "3.3616", "0.121847", "18회차 mm14 예정"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[0.6,3.4,1.0,1.9,2.6], size=12, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.05, 12.2, 0.5,
       "18장 예측 회수 — k=3의 만원확률은 0.512/2.952 = 0.173442. 0.262295보다 약 0.09 줄어듭니다(절반 미달).",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.7, 12.2, 1.0,
       "한계 효과의 감쇠 — 감소량 0.182 → 0.089 → 0.052 : 자리 하나의 값은 계속 작아집니다.\n"
       "ρ<1이므로 k→∞면 π_k→0 — 이 극한이 바로 무한 대기열 M/M/1입니다(다음 장).",
       size=13, color=TEXT, leading=1.35)
    note(s, "k=3·4 기준값을 여기서 미리 계산해 두면 16·18회차 덱의 숫자와 자동으로 연결. 감소량의 등비적 감쇠(×ρ²≈0.49씩?) 구두 설명.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "F", "버려진 도착의 시각화", "loss는 기록도 없이 사라집니다")
    chip(s, 0.55, 1.62, "모식도")
    _qnet(s, 0.7, 2.3, w=6.4, h=2.6, k=0, buf=2, gen=1, size=10, place_d=0.58)
    tx(s, 0.7, 5.2, 6.4, 0.35, "만원 순간 — 도착 토큰은 loss로 즉시 소멸",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    cards = [
        ("전화망", "회선 가득 → busy signal,\n통화 시도 자체가 사라짐", PRIMARY),
        ("네트워크", "큐 가득 → packet drop —\n재전송은 윗계층의 일", ACCENT),
        ("서비스점", "대기표 소진 → 손님 이탈,\n'얼마나 놓쳤는지'가 π_k", AMBER),
    ]
    for i, (t, d, c) in enumerate(cards):
        y = 2.05 + i*1.25
        rect(s, 7.6, y, 5.2, 1.1, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        tx(s, 7.85, y+0.14, 1.6, 0.4, t, size=13.5, bold=True, color=c)
        tx(s, 9.5, y+0.16, 3.2, 0.8, d, size=11.5, color=MUTED, leading=1.25)
    tx(s, 7.6, 5.95, 5.2, 0.5,
       "공통점 — 대기 공간이 비용이라 만원을 견제하고, 넘는 양은 즉시 폐기합니다.",
       size=12, color=TEXT, leading=1.3)
    note(s, "loss 모델링이 '설계 선택'임을 강조 — block(기다리게 함)과 drop(버림)의 대비. 후자가 유한 용량 대기열의 세계.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "F", "무한 대기열과의 만남 — M/M/1", "k→∞ 극한에서 달라지는 것")
    rows = [
        ["항목", "유한 k (오늘)", "무한 k = M/M/1"],
        ["차단확률 π_k", "0.262295 (k=2)", "0 — 아무도 버려지지 않음"],
        ["평균 고객 L", "0.852459명 (k=2)", "ρ/(1−ρ) = 4명"],
        ["처리율 X", "λ(1−π_k) = 0.590164", "λ = 0.8"],
        ["줄의 운명", "절대 k을 넘지 않음", "길어졌다 짧아졌다 — 평균 4명"],
    ]
    tbl(s, 0.55, 2.0, 8.1, rows, col_w=[1.7,2.5,3.9], size=12, row_h=0.56, bold_col0=True)
    rect(s, 8.95, 2.0, 3.85, 3.3, fill=ATINT, round_=0.05)
    tx(s, 9.2, 2.25, 3.35, 0.4, "공식 유래", size=13.5, bold=True, color=AMBER)
    tx(s, 9.2, 2.7, 3.4, 2.4,
       "k→∞면 분모가 등비급수로\n\n  1/(1−ρ) = 1/0.2 = 5\n\nπ_n = (1−ρ)ρⁿ.\n평균 L = ρ/(1−ρ) = 0.8/0.2 = 4명\n— k=4의 1.56명보다 훨씬 큽니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.5, 12.2, 0.9,
       "선택의 구조 — 무한 대기열은 차단이 없는 대신 긴 줄(대기 비용)을 감당하고, 유한 대기열은 줄을 버리는 대신 손실(차단 비용)을 감당합니다.\n"
       "ρ가 1에 가까워지면 무한 줄은 폭증합니다(L→∞) — 이때 유한 k의 '비용 상한'이 설계적으로 값져집니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "1–14회차 모델은 사실 무한 버퍼였다는 관점 전환. L=4명 공식 유도는 k→∞ 극한만 보여주기(증명은 교과서).")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "F", "정리 — 오늘의 계산 골격", "ρ → 비율 → π → 지표")
    steps = [("환산", "1.25h·1h → λ=0.8,\nμ=1, ρ=0.8"),
             ("π 비율", "(1:ρ:…:ρᵏ)\n정규화 분모 = 등비합"),
             ("지표", "π_k 차단 · E{#buffer}\n· 1−π₀ 가동"),
             ("검산", "μ·busy = λ(1−π_k)\n실측과 6자리 일치")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.7, 12.2, 0.5, "이 골격은 16회차(민감도 스윕)·18회차(용량 선택)에서 k와 μ를 바꿔 재사용됩니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.3, 12.2, 0.9,
       "새 도구 정리 — 즉시 전이(enter·loss)는 '정책', 억제 arc(free⇢loss)는 '조건의 부정', free 토큰은 '자원'.\n"
       "3·4회차 도구가 실전 모델의 부품이 되었고, 남은 회차들은 이 대기열을 계속 재료로 씁니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "골격 카드는 48장 요약의 시각 버전. 'k와 μ를 바꿔 재사용'이 다음 두 회차 + 18회차의 정확한 예고.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "과제 안내", "개인 실습 — 예측을 먼저 적고 실행")
    tasks = [
        ("과제 ① — k=0 경계 사례", "free 토큰을 0으로 둔 모델을 만들어 세 지표를 예측·실행.",
         "세 값 모두 0 — 근거는 38장"),
        ("과제 ② — λ 바꾸기", "generate delay 1.25→1(λ=1, ρ=1)에서 k=2 만원확률 예측 후 실행.",
         "비율 (1:1:1)/3 → 0.333333"),
        ("과제 ③ — 처리율 보고서", "37장 표에 μ·busy와 λ(1−π_k) 두 열을 추가해 계산 근거 제출.",
         "36장 형식"),
    ]
    for i, (t, d, hint) in enumerate(tasks):
        y = 1.85 + i*1.5
        rect(s, 0.55, y, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        badge(s, 0.85, y+0.22, i+1, fill=PRIMARY, size=14, d=0.38)
        tx(s, 1.45, y+0.18, 4.4, 0.4, t, size=15, bold=True, color=INK)
        tx(s, 1.45, y+0.62, 8.1, 0.5, d, size=12.5, color=MUTED)
        tx(s, 9.75, y+0.5, 2.85, 0.6, hint, size=11.5, color=AMBER, font=F)
    footer(s, "제출 — 모델 파일·stdout·예측 메모. 16회차 deck이 과제 ①과 같은 모델(mm12_broken)을 다룹니다")
    note(s, "과제 ①은 16회차 broken 실측(0,0,0)과 동일 — 학생이 미리 부딪혀 보게 하는 설계. ②는 ρ=1 경계(분모 3, 만원 1/3).")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "다음 회차 예고", "민감도와 오류 진단 — 16회차")
    _qnet(s, 0.7, 2.3, w=5.9, h=2.5, k=3, size=10, place_d=0.56)
    tx(s, 0.7, 5.1, 5.9, 0.35, "k=3 모델(mm13) — 오늘 42장 예측의 실측 상대",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 6.8, 2.2, 6.0, 3.6, [
        ("k 스윕", "k=1/2/3 세 모델 — 만원 0.4444 / 0.2623 / 0.1734의 실측 확인"),
        ("속도 vs 용량", "서비스 delay 1→0.5 : 만원 0.2623→0.1026 — 어느 쪽이 더 셀까"),
        ("오류 진단", "free=0으로 초기화한 망가진 모델 — 결과 전부 0의 해부"),
        ("도구", "Experiment 스윕(GUI), Token Game 추적, run_sample 자동 대조"),
    ], size=13.5, gap=11)
    note(s, "다음 회차 첫 30분은 오늘 42장 표로 시작. '예측해 둔 숫자를 실행으로 잠근다'가 16회차의 뼈대.")

# ---------- H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "15회차 마무리 — 오늘의 한 줄", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "48 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    tx(s, 0.9, 1.4, 11.6, 1.3,
       "“용량 k는 π 비율 (1 : ρ : … : ρᵏ)의 마지막 항으로\n차단을 만들고, 처리율은 λ(1−π_k)로 살아남는다.”",
       size=23, bold=True, color=WHITE, leading=1.35)
    items = [
        ("정의", "k = 시스템 내 최대 인원(서비스 포함)"),
        ("유도", "π = (1, ρ, ρ²)/2.44 — 만원 0.262295"),
        ("구조", "enter/loss 즉시 2개 + free⇢loss 억제 1개"),
        ("실행", "mm11 0.444444 · mm12 0.262295/0.852459/0.590164"),
        ("검산", "μ·busy = λ(1−π₂) = 0.590164 — 두 경로 일치"),
    ]
    for i, (t, d) in enumerate(items):
        x = 0.9 + (i % 3)*3.95; y = 3.3 + (i//3)*1.6
        rect(s, x, y, 3.65, 1.3, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.22, y+0.18, 3.2, 0.35, t, size=14, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.22, y+0.56, 3.25, 0.65, d, size=10.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.25)
    note(s, "한 줄 요약은 16·18회차에서 반복 재사용. '마지막 항=차단, 남은 흐름=처리율' 두 표현을 칠판에 남기기.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "15회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "ρ=0.8에서 M/M/1/3의 만원확률은?",
         "비율 (1 : 0.8 : 0.64 : 0.512), 분모 2.952\n→ 0.512/2.952 = 0.173442.\n16회차 mm13 실측으로 확인 예정."),
        ("Q2", "mm11의 실행값 세 칸이 전부 0.444444였다.\n어떤 구조 때문인가?",
         "상태가 {0,1}뿐 — E{#buffer} = P{#buffer=1}\n= P{#buffer>0} = π₁로 동일.\n(38장, k≥2에서 갈라짐)"),
        ("Q3", "처리율을 λ(1−π₀)로 계산한 학생의 값은\n0.8×0.590164=0.472. 왜 틀렸나?",
         "수용 비율은 1−π_k(1−0.262295)이지\n1−π₀가 아니다. 빈 가게 도착도\n서비스를 받습니다(36장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.15, q, size=13, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "과제 ①·②·③(46장) 제출 — 예측 메모와 stdout 원본을 함께.",
       size=12, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "Q1이 16회차 도입 문제. Q3은 실제 빈출 오답 — '1−π₀'의 유혹을 36장 검산 구조로 설명하게 하기.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 16회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 10.8, 1.0, "다음 주제 — 민감도와 오류 진단",
       size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.5, 0.9,
       "용량 k·서비스 μ를 한 번에 하나씩 바꿔 결과가 얼마나 움직이는지 재고,\n"
       "조용히 죽은 모델(free=0)을 증상→원인→교정의 순서로 해부합니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "다음 회차 준비물: 오늘 mm12.mry 열어보기 + 18장/42장 예측 메모 지참. 16회차는 예측 숫자로 즉시 시작.")
