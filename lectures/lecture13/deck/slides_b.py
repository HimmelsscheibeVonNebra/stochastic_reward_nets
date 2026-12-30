# -*- coding: utf-8 -*-
"""13회차 슬라이드 26–50번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

WSIM = [(0, 0.9065749618849296), (50, 0.9047238887031998), (5000, 0.9081481914714574)]
EXACT = 0.9090909140169128
EXACT6 = 0.909091
TOL = 0.005 * 10/11   # maxRelativeError × exact ≈ 0.004545

def _row(model, tag):
    for ln in open(f"{RUN}/results/{model}_stdout.txt"):
        if ln.startswith("RESULT,"):
            f = ln.strip().split(",")
            return float(f[3]), float(f[4])
    return None, None

def s26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 26, "D", "실행 방법", "세 모델 한 번에 — 그리고 재실행 옵션")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.3, 2.9, [
        [("$ cd lectures/lecture13", "8FA8BC")],
        [("$ python3 run_sample.py            # 보존 결과 재검증", "8FA8BC")],
        [("$ python3 run_sample.py --rerun    # 재실행 (sim 값이 달라짐!)", "7FD1A8")],
        [("", "E8EDF2")],
        [("13회차 — 정상상태 시뮬레이션과 워밍업 — 검증 결과", "7FD1A8")],
        [("  stsim_w0 — 정확해 0.909091 / 시뮬 0.906575", "E8EDF2")],
        [("  ...  (w50, w5000 — 30장)", "8FA8BC")],
    ], size=11, title="실행 명령과 출력 시작")
    tx(s, 8.15, 2.2, 4.7, 3.4,
       "실행기의 두 얼굴 —\n\n"
       "•  기본: results/ 스냅샷 재검증\n"
       "    (기록 보존 — 오늘 덱의 값)\n"
       "•  --rerun: Mercury 재실행\n"
       "    → sim이 달라집니다(36장)\n\n"
       "강의 중 --rerun 시연을 권장합니다 —\n'같은 파일, 다른 숫자'를\n직접 보여주는 장치.",
       size=13, color=TEXT, leading=1.45)
    tx(s, 0.55, 5.2, 7.3, 1.0,
       "Mercury 단독 실행 — java -jar Mercury6.2.jar -cli models/stsim_w0.mry\n"
       "출력 형식 RESULT,태그,0,exact,sim — 정상상태만 계산하므로 시각 자리는 0입니다.",
       size=12.5, color=MUTED, leading=1.3)
    note(s, "--rerun 시연 노트: 미리 한 번 돌려둔 값과 강의장 값이 다름을 스크린에 나란히 — 이 수업의 가장 강렬한 30초.")

def s27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 27, "D", "GUI 참고 — 정상상태 실험 화면", "매뉴얼의 결과 창 구조만 가져갑니다")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig92_stationary_experiment_results.png", 0.7, 2.05, 6.6, 4.5)
    tx(s, 0.7, 6.6, 6.6, 0.3, "Stationary Experiment 결과 (매뉴얼 Figure 92)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    bullets(s, 7.6, 2.15, 5.25, 3.6, [
        ("보이는 것", "지표값·오차 정보가 표로 정리되어 나오는 구조"),
        ("우리와 다른 점", "이 수업은 CLI(.mry) 기록으로 실행 — 결과는 RESULT 행"),
        ("개념 대응", "창의 오차 정보 ≈ maxRelativeError·confidenceLevel"),
        ("가져갈 것", "시뮬레이션 결과는 '값+오차+조건' 세트로 나온다는 관례"),
    ], size=13, gap=11)
    note(s, "GUI 창은 '결과의 모양' 예시용. Batches and Errors의 이론(배치 평균)은 개념 언급으로 충분 — 10장 각주 참조.")

def s28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 28, "D", "실행 전 점검", "변하지 않는 것과 변하는 것")
    rows = [
        ["항목", "재실행 시", "이유"],
        ["exact (direct)", "같은 값 0.909091", "방정식 풀이 — 결정론적"],
        ["sim", "매번 다른 값", "무작위 궤적 — random seed"],
        ["차이(sim−exact)", "매번 다름", "sim을 따라감"],
        ["덱의 표 값", "스냅샷(2026-11-08)", "results/ 보존본 기준"],
    ]
    tbl(s, 0.55, 2.0, 7.9, rows, col_w=[1.9,2.5,3.5], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 8.7, 2.0, 4.1, 3.6, fill=ATINT, round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "관찰 계획", size=13.5, bold=True, color=AMBER)
    tx(s, 8.95, 2.7, 3.65, 2.7,
       "①  exact·sim 세 쌍 읽기\n"
       "②  편향 방향(아래?) 확인\n"
       "③  허용 오차 ±0.0045와 비교\n"
       "④  '재실행하면?' 예측 후 시연\n\n"
       "17장 예측과 겨눕니다.",
       size=12.5, color=TEXT, leading=1.45)
    tx(s, 0.55, 5.3, 7.9, 0.8,
       "이 표 하나가 오늘 결과 읽기의 열쇠입니다 — 값의 성격을 먼저 정하고 숫자를 봅니다.",
       size=13.5, bold=True, color=INK)
    note(s, "'숫자를 읽기 전에 숫자의 성격부터' — 11·12회차 관례(기준/실측/통계량 구분)의 계속.")

def s29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 29, "D", "전환 — 준비 완료", "세 모델, 예측, 기록 양식")
    rows = [
        ["구성", "설정", "비고"],
        ["모델 3벌", "w0 / w50 / w5000", "diff 한 줄(23장)"],
        ["exact", "stationaryAnalysis direct", "10/11 = 0.909091"],
        ["sim", "stationarySimulation", "종료조건 고정"],
        ["기록", "16장 양식 + 스냅샷 표기", "실행 시각 포함"],
    ]
    tbl(s, 0.55, 1.95, 7.9, rows, col_w=[1.4,3.6,2.9], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.0, 7.9, 0.8,
       "실행합니다 — 그리고 읽기 전에 한 번 더: 이 숫자들은 '한 번의 실행'에서 왔습니다.",
       size=14, bold=True, color=INK)
    stat(s, 8.8, 2.3, 4.0, "0.909091", "exact — 모든 sim이 겨누야 할 값", color=PRIMARY, size=30, lsize=13)
    note(s, "약 100분 경과. 실행·관찰 40분 + 비교·마무리.")

# ---------- F. 실행과 결과 ----------
def s30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 30, "F", "실행 결과 표", "exact / sim / 차이 — 한 번의 실행 스냅샷")
    chip(s, 0.55, 1.62, "실행값")
    rows = [["모델", "warmup (h)", "exact (수치해석)", "sim (시뮬레이션)", "차이 sim−exact"]]
    for w, v in WSIM:
        rows.append([f"stsim_w{w}", f"{w:g}", f"{EXACT:.6f}", f"{v:.6f}", f"{v-EXACT:+.6f}"])
    tbl(s, 0.55, 1.95, 8.6, rows, col_w=[1.6,1.5,2.4,2.4,2.4], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 9.5, 1.95, 3.3, 3.1, fill=ATINT, round_=0.05)
    tx(s, 9.75, 2.18, 2.85, 0.7, "주의 — 스냅샷", size=13.5, bold=True, color=AMBER)
    tx(s, 9.75, 2.72, 2.85, 2.2,
       "sim 값은 2026-11-08\n한 번의 실행 결과.\n\n재실행(--rerun)하면\nsim 세 값은 달라집니다.\nexact는 불변(36장).",
       size=12, color=TEXT, leading=1.4)
    bullets(s, 0.62, 4.85, 8.5, 1.6, [
        ("관찰 ①", "exact는 세 행 모두 0.909091 — 방법이 같으면 값도 같습니다"),
        ("관찰 ②", "sim 세 값 모두 0.909091보다 아래 — 15장 가설의 방향과 일치"),
        ("관찰 ③", "차이의 크기는 0.0009~0.0044 — 순서는 다음 장에서 해부"),
    ], size=13, gap=8)
    footer(s, "원본: results/stsim_w{0,50,5000}_stdout.txt (RESULT 행 전문은 31장)")
    note(s, "17장 예측 회수 시작. '다 아래'가 방향 적중 — 크기 예측은 다음 장에서 w50이 흔들어 놓음.")

def s31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 31, "F", "stdout 원본 — 전문", "세 줄이 오늘 결과의 전부입니다")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.1, 8.0, 2.4, [
        [("EIC", "7FD1A8")],
        [("RESULT,w0,0,0.9090909140169128,0.9065749618849296", "E8EDF2")],
        [("RESULT,w50,0,0.9090909140169128,0.9047238887031998", "E8EDF2")],
        [("RESULT,w5000,0,0.9090909140169128,0.9081481914714574", "E8EDF2")],
    ], size=11, title="results/stsim_w*_stdout.txt — 3행 전문(스냅샷)")
    tx(s, 8.8, 2.25, 4.05, 3.9,
       "읽는 법 —\n\n"
       "•  넷째 칸 exact: 셋 다 소수 15자리까지\n"
       "    동일 = 결정론적\n"
       "•  다섯째 칸 sim: 셋 다 다름\n"
       "•  시각 자리 0: 정상상태는 시점 개념 없음\n\n"
       "자릿수 보존 원칙(1회차~) —\n표의 6자리는 여기서 반올림.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.9, 8.0, 1.4,
       "exact의 소수 15자리 일치(0.9090909140169128) — 10/11=0.9090909090…와 8째 자리에서 조금 다른 것은\n"
       "수치해석(direct)의 반복 계산 정밀도입니다. 6자리 반올림하면 0.909091로 동일합니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'왜 15자리가 같은가(결정론)'와 '왜 sim은 다른가(무작위)'의 대비를 코드 원문으로 보여주는 장.")

def s32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 32, "F", "해석 ① — w0 (warmup=0)", "편향의 방향이 예측과 같습니다")
    steps_calc(s, 0.55, 2.25, 6.1, [
        ("실측", "sim = 0.906575"),
        ("차이", "0.906575 − 0.909091\n= −0.002516"),
        ("방향 판정", "아래(−) — 15장 가설과 일치"),
        ("읽기", "초반 고장 체류가 비율에\n섞여 끌어내린 흔적"),
    ], gap=1.15)
    rect(s, 7.0, 2.15, 5.85, 2.2, fill=GTINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "크기의 감각", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.3, 2.85, 5.3, 1.4,
       "0.0025는 허용 오차 0.0045의 절반쯤 — 이 실행에서는\n"
       "종료조건이 허용하는 범위 안에 들어왔습니다.\n"
       "단, 편향+잡음이 섞인 한 번의 값이라 과단은 금물.",
       size=13, color=TEXT, leading=1.35)
    tx(s, 0.55, 6.75, 12.2, 0.9,
       "워밍업 0의 실무적 의미 — '시작 상태가 결과에 묻어난다'는 위험을 안고 갑니다.\n"
       "이 모델은 편향이 작지만(τ가 짧아) 느린 시스템이라면 같은 0이 훨씬 아픕니다(39장).",
       size=13, color=MUTED, leading=1.35)
    note(s, "방향 일치를 명확히 인정해 주기 — 예측 문화의 보상. 크기 해석은 보수적으로.")

def s33(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 33, "F", "해석 ② — w5000 (warmup=5000)", "편향이 사라진 자리의 잡음")
    steps_calc(s, 0.55, 2.25, 6.1, [
        ("실측", "sim = 0.908148"),
        ("차이", "−0.000943"),
        ("환산", "5000h ≈ 550τ — 시작 흔적\n사실상 0 (14장)"),
        ("읽기", "남은 차이는 표본 잡음\n— 편향은 소멸"),
    ], gap=1.15)
    rect(s, 7.0, 2.15, 5.85, 2.2, fill=GTINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "기대와 부합", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.3, 2.85, 5.3, 1.4,
       "0.0009는 세 실행 중 가장 작은 차이 — 이번 스냅샷에서\n"
       "w5000이 exact에 가장 가까웠습니다(17장 Q1 정답).\n"
       "워밍업의 목적(편향 제거)이 드러난 실행입니다.",
       size=13, color=TEXT, leading=1.35)
    tx(s, 0.55, 6.75, 12.2, 0.9,
       "주의 — 'w5000이 항상 가장 가깝다'가 아니라 '편향이 없는 것이 기대'입니다.\n"
       "잡음의 크기는 실행마다 달라지므로 순위는 바뀔 수 있습니다(34장 w50이 그 증거).",
       size=13, color=MUTED, leading=1.35)
    note(s, "17장 Q1 정답 공개 장. '기대=구조적 성질, 순위=우연' 구분이 시뮬레이션 읽기의 성숙도 포인트.")

def s34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 34, "F", "해석 ③ — w50 (warmup=50)", "예상보다 멀어도 이상은 아닙니다")
    steps_calc(s, 0.55, 2.25, 6.1, [
        ("실측", "sim = 0.904724"),
        ("차이", "−0.004367 — 세 실행 중\n가장 큰 차이"),
        ("이론 예상", "50h ≈ 5.5τ라 과도는 99.6%\n소멸 — '거의 괜찮아야' 함"),
        ("왜 멀까", "한 번의 실행 잡음 —\n관측 구간의 우연이 겹침"),
    ], gap=1.15)
    rect(s, 7.0, 2.15, 5.85, 2.5, fill=ATINT, round_=0.06)
    tx(s, 7.3, 2.38, 5.3, 0.4, "이 장의 교훈", size=14.5, bold=True, color=AMBER)
    tx(s, 7.3, 2.85, 5.3, 1.7,
       "①  이론(τ 배수)은 '기대'를 말할 뿐\n    한 실행의 값을 보증하지 않습니다.\n"
       "②  편향이 적어도 잡음이 클 수 있습니다.\n"
       "③  결론을 내리려면 반복 실행이 필요 —\n    정확한 도구는 12회차의 반복 관점(커버리지).",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 6.75, 12.2, 0.9,
       "이런 값이 나오면 할 일 — 의심(모델 버그?) → 점검(diff·종료조건) → 재실행(36장) → 그래도 크면 반복 실험.\n"
       "한 번의 값으로 'w50은 나쁘다'고 결론 내리지 않습니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'이론과 어긋난 한 점'을 어떻게 다루는지가 오늘의 태도 교육. w50 diff 0.004367은 허용 0.004545 바로 안쪽임도 언급.")

def s35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 35, "F", "허용 오차 관점", "종료조건 0.5%와 실제 차이의 비교")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["실행", "차이 |sim−exact|", "허용 0.005×exact ≈ 0.004545", "판정"],
        ["w0", "0.002516", "0.004545", "안(절반 수준)"],
        ["w50", "0.004367", "0.004545", "안(아슬아슬)"],
        ["w5000", "0.000943", "0.004545", "안(여유)"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.4,2.6,4.6,2.6], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.4, 12.2, 0.5,
       "세 실행 모두 목표 상대오차 0.5% 안에 들어왔습니다 — 종료조건이 한 약속은 지켜졌습니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.05, 12.2, 1.0,
       "읽을거리 — 허용 오차는 '이 정도까지 허용하고 멈춘다'의 설계값이지 '차이가 항상 그보다 작다'의 보장은 아닙니다.\n"
       "w50의 아슬아슬함(0.004367 vs 0.004545)이 그 경계의 실감입니다. 오차를 줄이려면 더 오래 돌려야 합니다(24장).",
       size=13, color=MUTED, leading=1.35)
    footer(s, "0.005×0.909091=0.004545 — exact에 상대오차를 곱한 허용 폭의 계산")
    note(s, "'약속(설계) vs 보장(통계)' 구분. 0.001 실험 과제로 연결 — 시간이 늘어나는 것을 체감하게 함.")

def s36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 36, "F", "재실행하면 달라진다", "같은 모델, 같은 파일, 다른 sim")
    chip(s, 0.55, 1.62, "실행값")
    code_block(s, 0.55, 2.05, 7.3, 2.4, [
        [("$ python3 run_sample.py --rerun", "8FA8BC")],
        [("", "E8EDF2")],
        [("  stsim_w0 — 정확해 0.909091 / 시뮬 0.9xxxxx   <- 달라짐", "7FD1A8")],
        [("  stsim_w50 — 정확해 0.909091 / 시뮬 0.9xxxxx   <- 달라짐", "7FD1A8")],
        [("  stsim_w5000 — 정확해 0.909091 / 시뮬 0.9xxxxx  <- 달라짐", "7FD1A8")],
    ], size=11, title="--rerun 시행(강사 시연 권장)")
    rows = [
        ["대상", "재실행 결과", "이유"],
        ["exact", "0.909091 그대로", "결정론적 수치해석"],
        ["sim", "다른 값(0.90 근처)", "random seed — 새 무작위 궤적"],
        ["diff", "±수천 번째 자리 흔들림", "정상 — 통계량의 본성"],
    ]
    tbl(s, 8.15, 2.15, 4.7, rows, col_w=[0.9,2.1,2.4], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.8, 7.3, 1.4,
       "강의 시연 제안 — 덱의 표(30장)와 재실행 값을 나란히 띄우고 물읍시다.\n"
       "'어느 쪽이 진짜 0.909091 근처인가?' → 둘 다 '한 번의 뽑기' → 그래서 기록(스냅샷·시각)이 필요합니다.",
       size=13.5, color=TEXT, leading=1.35)
    footer(s, "덱의 숫자는 2026-11-08 스냅샷 — 수업마다 --rerun으로 새 스냅샷을 만들어 비교하는 것을 권장합니다")
    note(s, "'값이 달라진다'가 버그가 아니라 방법의 성격 — 12회차 시드 논의(17장)의 정상상태 버전. 0.9xxxxx는 자릿수 가림 표기.")

def s37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 37, "F", "기준값 대조표", "오늘 결과 검증 — exact vs sim")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "해석 기준값", "실제 실행값(스냅샷)", "차이"],
        ["exact (direct)", "10/11 = 0.909091", "0.909091 (세 행 동일)", "— (결정론)"],
        ["sim w0", "0.909091 근처·아래 기대", "0.906575", "−0.002516"],
        ["sim w50", "0.909091 근처", "0.904724", "−0.004367"],
        ["sim w5000", "0.909091 ± 잡음", "0.908148", "−0.000943"],
        ["허용 오차", "±0.004545 (0.5%)", "셋 다 안", "통과"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.9,3.3,4.0,2.2], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 5.25, 12.2, 0.9,
       "검증의 구조 — exact(유도 13장)와 sim(실행)의 대차, 그리고 종료조건(허용 오차)과의 대조.\n"
       "sim은 기준값과 '같아야' 하는 것이 아니라 '기준값 근처의 통계량'이어야 한다는 점이 12회차와 다른 대조 방식입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'정확히 일치(11회차)'와 '근처+오차(13회차)'의 두 대조 방식 정리 — 보고서에도 이 구분을 요구.")

def s38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 38, "F", "exact는 왜 안 변하나", "두 계산의 성격 차이")
    rect(s, 0.55, 1.9, 6.0, 2.4, fill=TINT, round_=0.06)
    tx(s, 0.85, 2.12, 5.5, 0.4, "수치해석 (direct)", size=14.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.6, 5.5, 1.6,
       "πQ=0 방정식을 푼다 — 입력이 같으면\n출력도 같습니다. 오차의 출처는\n반복 계산의 수치 정밀도뿐.\n재실행 100번 → 0.909091 × 100.",
       size=13, color=TEXT, leading=1.4)
    rect(s, 6.85, 1.9, 5.95, 2.4, fill=GTINT, round_=0.06)
    tx(s, 7.15, 2.12, 5.4, 0.4, "시뮬레이션", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.15, 2.6, 5.4, 1.6,
       "무작위 궤적을 뽑아 시간 비율을 센다 —\n실행마다 다른 궤적, 다른 π̂.\n"
       "오차 관리가 필요(워밍업·종료조건).\n재실행 100번 → 0.909 근처 100개.",
       size=13, color=TEXT, leading=1.4)
    tx(s, 0.55, 4.6, 12.2, 0.5,
       "그래서 오늘 표가 성립합니다 — 변하지 않는 기둥(exact) 옆에 흔들리는 값(sim)을 놓고 읽습니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.25, 12.2, 0.9,
       "12회차 복습 — 참값(수치해석) 대 추정(몬테카를로) 구조가 정상상태에서도 그대로입니다.\n"
       "차이는 '시행 N번'이 '시간 길게+워밍업'으로 바뀐 것뿐(42장 대비표).",
       size=13, color=MUTED, leading=1.35)
    note(s, "12·13회차를 하나의 그림으로 묶는 장. 44장 확장 전의 개념 정리.")

def s39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 39, "F", "워밍업은 얼마나? — 실무 규칙", "과도 시정수의 배수로 정합니다")
    rows = [
        ["규칙", "기준", "오늘 예시"],
        ["짧게: τ의 몇 배", "과도가 e^(−k)로 줄길", "5τ≈45h — 99.3% 소멸"],
        ["넉넉히: 10τ", "여유 있는 기본값", "≈91h"],
        ["오늘 w5000", "550τ", "사실상 완전 소멸"],
        ["진단법", "이론(14장) + 실험(0 vs 긴 값 비교)", "오늘 실험 설계 그 자체"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.4,4.6,5.2], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.8, 12.2, 0.5,
       "τ(과도 시정수)를 아는 순간 워밍업은 추측이 아니라 계산이 됩니다 — 오늘 9.09h였습니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.4, 12.2, 0.9,
       "τ를 모르는 큰 모델은 — 워밍업을 늘려가며 값이 안정되는 지점을 찾는 시도적 방법을 씁니다(실무 관례).\n"
       "그래도 원칙은 같습니다: '버린 시간'과 '그 이유'를 기록에 남깁니다(16장 양식).",
       size=13, color=MUTED, leading=1.35)
    note(s, "10τ 규칙은 경험칙임을 밝히기. τ 계산(14장)이 시도적 탐색보다 싸다는 것이 오늘의 실무 교훈.")

def s40(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 40, "F", "관찰 기록 관례 — 실행 시각", "스냅샷이 곧 신분증입니다")
    rows = [
        ["기재", "예", "목적"],
        ["실행 시각", "2026-11-08 (이 덱의 값)", "값의 출처 식별"],
        ["실행 조건", "w0/w50/w5000 + 종료조건", "재현의 재료"],
        ["보존 위치", "results/ (재검증 모드)", "스냅샷 보존"],
        ["재실행 구분", "--rerun 표시", "새 스냅샷임을 명시"],
    ]
    tbl(s, 0.55, 2.0, 7.9, rows, col_w=[1.6,3.2,3.1], size=12.5, row_h=0.52, bold_col0=True)
    rect(s, 8.7, 2.0, 4.1, 3.5, fill=ATINT, round_=0.05)
    tx(s, 8.95, 2.25, 3.6, 0.4, "왜 시각까지?", size=13.5, bold=True, color=AMBER)
    tx(s, 8.95, 2.7, 3.65, 2.6,
       "sim은 실행마다 달라지므로\n'어떤 실행의 값인가'가\n값의 일부입니다.\n\n"
       "나중에 재실행한 값과\n섞이면 어떤 것이 근거였는지\n알 수 없게 됩니다.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.3, 7.9, 0.8,
       "오늘 남긴 기록 — ① 세 모델 diff ② RESULT 3행 원본 ③ 스냅샷 시점 ④ 대조표(37장).",
       size=13.5, bold=True, color=INK)
    note(s, "'실행 시각 기록' 관례의 이유를 설명하는 장 — 계획서의 스냅샷 관행과 일치.")

def s41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 41, "F", "전환 — 두 시뮬레이션의 비교로", "12회차(과도 MC) vs 13회차(정상상태 sim)")
    tx(s, 0.55, 1.9, 12.2, 0.8,
       "12회차와 13회차, 같은 '시뮬레이션'이라는 말 뒤에 다른 두 문법이 있습니다.\n"
       "무엇을 버리고 무엇을 얻는지 나란히 놓고 정리합니다.",
       size=15, bold=True, color=INK, leading=1.35)
    # 큰 제목과 캡션 분리 배치 — 캡션을 제목 하단 + 0.2in 아래로(겹침 방지)
    tx(s, 1.0, 3.3, 5.2, 0.55, "시행 N번", size=30, bold=True, color=PRIMARY)
    tx(s, 1.0, 4.0, 5.2, 0.3, "12회차 — 과도 확률 MC", size=13, color=MUTED, leading=1.05)
    tx(s, 7.2, 3.3, 5.2, 0.55, "시간 길게 + 워밍업", size=28, bold=True, color=ACCENT)
    tx(s, 7.2, 4.0, 5.2, 0.3, "13회차 — 정상상태 시간 비율", size=13, color=MUTED, leading=1.05)
    tx(s, 0.55, 5.5, 12.2, 0.8,
       "다음 장부터 대비표 하나로 정리합니다 — 버리는 것, 얻는 것, 오류의 주인.",
       size=13.5, color=MUTED)
    note(s, "전환 다리 장. '버린다'는 행위(12: 없음/13: 워밍업)가 비교의 축.")

# ---------- G. 비교·확장 ----------
def s42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 42, "G", "12회차 vs 13회차 — 대비표", "무엇을 버리고 무엇을 얻었나")
    rows = [
        ["항목", "12회차 — 과도 MC", "13회차 — 정상상태 sim"],
        ["질문", "P(생존 > 100h) — 시점 확률", "π(Up) — 장기 시간 비율"],
        ["시행 단위", "장비 1대의 일생(0/1 판정)", "시간 1h의 체류 (시간을 흘려보냄)"],
        ["버리는 것", "없음 — 전부 독립 시행", "워밍업 — 초반 과도 구간"],
        ["얻는 것", "지정 시점의 확률 추정", "시점 개념 없는 장기 평균"],
        ["오차 관리", "N과 Wilson CI", "종료조건(신뢰수준·상대오차)"],
        ["결과 성격", "실행마다 흔들림(시드)", "실행마다 흔들림(궤적)"],
    ]
    tbl(s, 0.55, 2.0, 12.25, rows, col_w=[1.7,4.7,5.85], size=12, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.75, 12.25, 0.5,
       "공통 골격 — 질문 → (버릴 것 정의) → 비율 → 불확실성. 버린 만큼 기록에 적습니다.",
       size=14, bold=True, color=INK)
    note(s, "과제 시험 단골: 두 시뮬레이션의 '버리는 것' 구분. 45장 트레이드오프로 이어짐.")

def s43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 43, "G", "공통 문법 — 버린 것은 기록한다", "시뮬레이션 보고의 세 칸")
    steps = [("질문", "무엇의 비율인가\n(π, F(S), …)"),
             ("버림", "무엇을 제외했나\n(워밍업/초기 구간)"),
             ("불확실성", "얼마나 흔들리나\n(CI, 종료조건)"),
             ("조건", "N·시드·시각·길이\n재현의 재료")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.75, 12.2, 0.5, "이 네 칸이 다 채워진 보고만이 '재현 가능한 시뮬레이션 기록'입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "12회차 기록(N·시드·신뢰수준)과 13회차 기록(시작상태·warmup·종료조건·시각)이\n"
       "같은 양식의 다른 채움이라는 것 — 과제 보고서도 이 네 칸으로 검사합니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "두 회차의 관례를 하나의 체크리스트로 합침. 채점 기준 공개 효과.")

def s44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 44, "G", "언제 시뮬레이션인가 — 확장", "수치해석이 어려워지는 두 경우")
    cards = [
        ("상태폭발", "서로 다른 장비 20대 → 2²⁰≈100만 개\n(같은 장비면 묶어서 21개)\n→ 묶을 수 없으면 시뮬레이션이 현실적", PRIMARY, TINT),
        ("비마르코프", "수리시간이 지수가 아님(실측 분포)\nUp/Down 2상태 CTMC로는 못 씀\n→ 위상형으로 나누면 CTMC(14회차)", ACCENT, GTINT),
    ]
    for i, (t, d, c, tint) in enumerate(cards):
        x = 0.55 + i*6.35
        rect(s, x, 2.0, 5.9, 2.3, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.25, 5.4, 0.4, t, size=15.5, bold=True, color=c)
        tx(s, x+0.25, 2.75, 5.45, 1.4, d, size=13, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.6, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.8, 11.7, 1.15,
       "오늘 모델은 2상태라 수치해석(exact)이 즉시 나왔습니다 — 그래서 대조가 가능했고요.\n"
       "실무의 큰 모델에서는 exact가 없는 경우가 많고, 그때는 시뮬레이션끼리(N·시드·warmup 변경) 자기 검증합니다.\n"
       "'기준 없는 시뮬레이션'이 되지 않게 하는 관습이 오늘의 기록 양식입니다(43장).",
       size=13, color=TEXT, leading=1.4)
    note(s, "14회차 예고 — 지수 단계 조합(Erlang)은 여전히 CTMC 안에서 풀 수 있다는 반전도 함께 예고.")

def s45(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 45, "G", "워밍업의 트레이드오프", "버리는 시간도 비용입니다")
    rows = [
        ["warmup", "편향", "관측 예산(60초 안)", "판정"],
        ["너무 짧음", "남음 (w0 관찰)", "관측 많음", "값이 쏠림"],
        ["적절", "사라짐", "충분", "목표 지점"],
        ["너무 김", "없음", "관측이 짧아짐 — 잡음↑", "값이 흔들림"],
    ]
    tbl(s, 0.55, 2.1, 12.2, rows, col_w=[1.8,2.4,4.4,2.6], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.6, 12.2, 0.5,
       "워밍업이 답이 아닙니다 — '편향 줄이기'와 '잡음 줄이기'는 같은 예산(시간)을 두고 경쟁합니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.25, 12.2, 0.9,
       "같은 60초라면 — 버리는 5000h도 실제로는 시뮬레이터가 돌아간 시간입니다.\n"
       "극단적으로 warmup > 전체 예산이면 관측이 거의 없어 결과가 무의미해집니다(14장의 τ 계산이 이 낭비를 막는 도구).",
       size=13, color=MUTED, leading=1.35)
    note(s, "'편향-분산 트레이드오프'를 시간 예산 언어로. 통계 용어는 구두로만 소개.")

def s46(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 46, "G", "결과 보고 형식 — 완성본", "이런 한 줄이 오늘의 결론입니다")
    rect(s, 0.55, 2.0, 12.25, 1.5, fill=GTINT, round_=0.06)
    tx(s, 0.85, 2.25, 11.7, 1.1,
       "“π(Up) = 0.908148 (sim, warmup 5000h, CL 0.95, 상대오차 0.005, 스냅샷 2026-11-08;\n"
       "  exact 0.909091과 차이 −0.000943)”",
       size=15.5, bold=True, color=INK, font=FM, leading=1.4)
    rows = [
        ["구성", "역할", "빠지면?"],
        ["값 0.908148", "결론", "보고 없음"],
        ["조건 (warmup·CL·오차)", "재현·해석", "재현 불가"],
        ["스냅샷 시각", "출처 식별", "값 혼동"],
        ["exact 대비 차이", "검증", "근거 없는 숫자"],
    ]
    tbl(s, 0.55, 3.85, 12.25, rows, col_w=[3.2,3.2,5.8], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 6.65, 12.25, 0.5,
       "이 한 줄을 완성하는 것이 오늘 과제 보고서의 핵심 형식입니다.",
       size=13.5, bold=True, color=PRIMARY)
    note(s, "한 줄 예시를 그대로 베껴 쓰게 하는 것이 효과적. 값만 쓴 보고 반려 기준으로 공지.")

def s47(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 47, "G", "정리 — 오늘의 골격", "길게 돌리고, 버리고, 조건을 적는다")
    steps = [("원리", "시간 비율 = 장기 평균\nπ(Up) ≈ T(Up)/T"),
             ("기준", "exact 10/11\n시정수 9.09h"),
             ("실험", "warmup 0/50/5000\n한 줄 diff"),
             ("관찰", "편향↓ · 잡음 흔들림\n스냅샷 기록")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.1, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.9, d, size=11.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.75, 12.2, 0.5, "sim은 매번 달라지고 exact는 그렇지 않다 — 이 한 문장이 13회차입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.35, 12.2, 0.9,
       "기록 관례 — 시작 상태·warmup·종료조건·실행 시각을 값과 함께. 다음 14회차는 분포 자체를 바꿔봅니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "골격 카드=48장 요약표와 대응. 14회차 예고: '같은 평균, 다른 분포' — 시뮬레이션 아닌 수치해석 이야기.")

# ---------- H. 마무리 ----------
def s48(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 48, "H", "완성 모델·기록 요약", "다음 회차에 이어질 개념들")
    rows = [
        ["구성", "이름", "설정", "비고"],
        ["모델 3벌", "stsim_w0/w50/w5000", "Up 0, Down 1 시작", "diff = warmup 한 줄"],
        ["지표", "exact / sim", "stationaryAnalysis / Simulation", "P{#Up=1}로 동일"],
        ["핵심 결과", "exact 0.909091", "sim 0.906575/0.904724/0.908148", "스냅샷 2026-11-08"],
        ["법칙", "허용 오차 ±0.0045", "세 실행 모두 안", "35장"],
        ["관찰", "재실행 → sim 변동", "random seed", "36장 --rerun"],
    ]
    tbl(s, 0.55, 1.9, 8.15, rows, col_w=[1.6,2.6,3.2,2.2], size=11.5, row_h=0.56, bold_col0=True)
    pn_model(s, 8.95, 2.0, 3.9, 2.4,
             places=[("Up", 0.12, 0.28, 0), ("Down", 0.12, 0.72, 1)],
             transitions=[("Fail", 0.85, 0.28, "timed", None), ("Repair", 0.85, 0.72, "timed", None)],
             arcs=[("Up", "Fail", "io", None), ("Fail", "Down", "io", None),
                   ("Down", "Repair", "io", None), ("Repair", "Up", "io", None)],
             place_d=0.46, size=9)
    rect(s, 8.9, 4.6, 3.95, 1.9, fill=TINT, round_=0.05)
    tx(s, 9.15, 4.8, 3.5, 0.4, "파일 위치", size=13, bold=True, color=PRIMARY)
    tx(s, 9.15, 5.22, 3.5, 1.2,
       "models/ stsim_w0·w50·w5000.mry\nresults/ *_stdout.txt · execution.json",
       size=10.5, color=TEXT, font=F, leading=1.35)
    tx(s, 0.55, 5.85, 8.15, 0.8,
       "다음 14회차 예고 — 평균이 같은 두 수리(지수 10h vs 5h+5h)를 겨눕니다. 평균만 보면 답이 같은데,\n"
       "기한(SLA)을 정하는 순간 순서가 뒤집힙니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "요약 표=과제 '실행 기록' 양식. 14회차 예고의 '역전' 티저로 마무리.")

def s49(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 0.55, 8.0, 0.35, "13회차 마무리 — 확인 문제", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 11.3, 0.55, 1.5, 0.3, "49 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    qs = [
        ("Q1", "워밍업이 없으면(warmup=0)\n무슨 일이 생기는가?",
         "초기 과도가 시간 비율에 섞여 편향 — Down 시작이면\n가용도 추정을 아래로 끌어당김 (15·32장)."),
        ("Q2", "같은 파일을 재실행하면\nexact와 sim 중 무엇이 변하는가?",
         "sim만 변함 — 무작위 궤적(random seed). exact는\n방정식 풀이라 0.909091 불변 (36·38장)."),
        ("Q3", "warmup 5000h는 과도 시정수의\n몇 배인가?",
         "τ=1/(0.01+0.1)=9.09h → 5000/9.09 ≈ 550τ.\n시작 흔적은 사실상 0 (14장)."),
    ]
    for i, (no, q, a) in enumerate(qs):
        x = 0.9 + (i % 3)*3.95
        y = 1.45 + (i//3)*2.75
        rect(s, x, y, 3.65, 3.55, fill=RGBColor(0x1A, 0x2C, 0x40), round_=0.06)
        tx(s, x+0.25, y+0.3, 1.0, 0.4, no, size=18, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
        tx(s, x+0.25, y+0.85, 3.15, 1.1, q, size=13.5, bold=True, color=WHITE, leading=1.3)
        tx(s, x+0.25, y+2.1, 3.2, 1.35, "해설 — " + a, size=11.5, color=RGBColor(0xC7,0xD3,0xDE), leading=1.3)
    tx(s, 0.9, 6.35, 11.6, 0.5,
       "과제 — ① --rerun로 세 모델 재실행, sim 변화를 표로 기록(실행 시각 포함)  ② Up=1 시작 모델을 만들어 w0 결과 비교  ③ 오차 0.001 실험과 시간 변화 관찰",
       size=11.5, color=RGBColor(0x9F,0xB4,0xC6))
    note(s, "과제 ②가 '시작 상태 효과'를 학생 손으로 확인시키는 핵심 — Up 시작이면 w0 편향도 작아짐. Q3 답 550τ.")

def s50(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    tx(s, 0.9, 2.6, 8.0, 0.4, "SRN · MERCURY 실습 — 14회차에서 계속", size=15, bold=True, color=RGBColor(0x7F,0xD1,0xA8))
    tx(s, 0.9, 3.15, 11.4, 1.0, "다음 주제 — 평균이 같은 지수·Erlang 수리",
       size=30, bold=True, color=WHITE)
    tx(s, 0.9, 4.35, 10.8, 0.9,
       "둘 다 평균 10h인 두 수리를 같은 시점에서 겨눕니다 — 짧은 기한엔 지수가, 넉넉한 기한엔 Erlang이 이깁니다.\n"
       "평균만으로 시스템을 요약할 수 없다는 첫 사례입니다.",
       size=14, color=RGBColor(0xC7,0xD3,0xDE), leading=1.35)
    tx(s, 11.3, 0.55, 1.5, 0.3, "50 / 50", size=11, bold=True, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.RIGHT)
    note(s, "준비물: 오늘 stsim_w0.mry 열어보기 + 7회차 노트(10/11). 14회차는 수치해석으로 돌아가는 회차임을 예고.")
