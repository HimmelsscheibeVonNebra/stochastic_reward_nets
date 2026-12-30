# -*- coding: utf-8 -*-
"""16회차 슬라이드 1–25번 — 민감도와 오류 진단."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GREEN_D = RGBColor(0x14, 0x6A, 0x3A)
RED = RGBColor(0xA6, 0x33, 0x2B)

# 실측값 (results/*_stdout.txt 원본) — (만원 full, 평균 nq, 가동 busy)
MM11 = (0.4444444444444444, 0.4444444444444444, 0.4444444444444444)
MM12 = (0.26229506351396237, 0.8524589876883859, 0.5901639241744235)
MM13 = (0.17344169698786943, 1.2249321452147592, 0.6612465886524607)
S05 = (0.10256409378603597, 0.46153844649034736, 0.35897435270431144)
BROKEN = (0.0, 0.0, 0.0)   # RESULT,mm0,0,0,0,0


def _qnet(s, x, y, w=8.8, h=2.6, k=2, buf=0, gen=0, size=10.5, place_d=0.62,
          tok=12, c_txt=None, svc="service\n1h"):
    """M/M/1/K 표준 배치(15회차와 동일). svc 라벨로 서비스 지연 변경을 표시."""
    c_txt = c_txt or INK
    pos = pn_model(s, x, y, w, h,
        places=[("generated", 0.24, 0.25, gen), ("buffer", 0.78, 0.25, buf),
                ("free", 0.63, 0.75, k)],
        transitions=[("generate", 0.05, 0.25, "timed", None),
                     ("enter", 0.50, 0.25, "imm", None),
                     ("loss", 0.47, 0.75, "imm", None),
                     ("service", 0.86, 0.45, "timed", None)],
        arcs=[("generate", "generated", "io", None), ("generated", "enter", "io", None),
              ("enter", "buffer", "io", None), ("free", "enter", "io", None),
              ("generated", "loss", "io", None), ("free", "loss", "inh", None),
              ("buffer", "service", "io", None), ("service", "free", "io", None)],
        place_d=place_d, size=size, tok_size=tok,
        c_txt=c_txt, c_place=(c_txt if c_txt else None),
        c_bar=(c_txt if c_txt else None), c_tok=c_txt, c_imm=(c_txt if c_txt else None))
    tx(s, x + 0.05*w - 0.62, y + 0.25*h + 0.40, 1.45, 0.55, "generate\n1.25h",
       size=size, bold=True, color=c_txt, align=PP_ALIGN.CENTER, leading=1.05)
    tx(s, x + 0.50*w - 0.50, y + 0.25*h - 0.58, 1.0, 0.3, "enter",
       size=size + 1, bold=True, color=c_txt, align=PP_ALIGN.CENTER)
    tx(s, x + 0.47*w - 0.50, y + 0.75*h + 0.44, 1.0, 0.3, "loss",
       size=size + 1, bold=True, color=c_txt, align=PP_ALIGN.CENTER)
    tx(s, x + 0.86*w + 0.18, y + 0.45*h - 0.30, 0.78, 0.6, svc,
       size=size, bold=True, color=c_txt, leading=1.05)
    return pos

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    rect(s, 6.7, 1.45, 6.1, 4.6, fill=RGBColor(0x16, 0x28, 0x3C), round_=0.04)
    _qnet(s, 6.95, 2.55, w=5.6, h=2.4, k=3, size=10, place_d=0.56, svc="service\n1h",
          c_txt=RGBColor(0xE4, 0xEC, 0xF2))
    tx(s, 6.95, 5.3, 5.6, 0.3, "같은 net — 바꾸는 것은 토큰 하나, 숫자 하나",
       size=11.5, color=RGBColor(0x9F, 0xB4, 0xC6), align=PP_ALIGN.CENTER)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 16회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "민감도와\n오류 진단", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.8,
       "결론이 어느 파라미터에 얼마나 민감한지를 실험으로 재고,\n"
       "조용히 죽은 모델을 증상부터 원인까지 해부합니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "두 번째 종합 구간의 시작 — 15회차 모델을 '재료'로 파라미터 실험 3종+오류 1종. 표지 그림=k=3 모델(mm13).")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "두 개의 질문에 50장 전부를 씁니다")
    tx(s, 0.55, 1.7, 12.2, 1.5,
       "“차단 확률을 줄이려면 용량 k를 늘리는 것과\n서비스 μ를 빠르게 하는 것 중 무엇이 더 크게 작동하나?\n그리고 결과가 전부 0으로 나온 모델은 어디가 고장인가?”",
       size=22, bold=True, color=INK, leading=1.3)
    bullets(s, 0.62, 3.9, 6.9, 2.4, [
        ("오늘의 산출물 ①", "k 스윕 실측 — 만원 0.4444 / 0.2623 / 0.1734 (15회차 예측 회수)"),
        ("오늘의 산출물 ②", "μ 변경 실측 — 만원 0.2623 → 0.1026, 감도 비교"),
        ("오늘의 산출물 ③", "오류 진단 실연 — free=0 모델의 증상→원인→교정 보고서"),
    ], size=15, gap=12)
    rect(s, 7.9, 3.95, 4.9, 2.3, fill=ATINT, round_=0.06)
    tx(s, 8.15, 4.18, 4.4, 0.4, "재료는 이미 있습니다", size=14.5, bold=True, color=AMBER)
    tx(s, 8.15, 4.65, 4.45, 1.5,
       "15회차 mm12가 기준 모델.\n오늘은 이 파일에서 한 줄씩만 바꾼\n변형 4개(k=1·k=3·s05·broken)를\n만들고, 전부 예측부터 적습니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "질문 1(감도)이 전반부 40장, 질문 2(진단)가 후반부. '한 줄 diff'가 오늘의 실험 설계 문법.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("민감도 분석의 정의", "결론(지표)이 어느 파라미터에 얼마나 민감한지 정량화해 말한다"),
        ("통제 변수 실험", "한 번에 하나만 바꾸고 나머지는 고정해 기록으로 남긴다"),
        ("π 공식 스윕", "(1:ρ:…:ρᵏ) 식 하나로 k·μ 변경 결과를 먼저 계산한다"),
        ("오류 진단 절차", "증상→가설→확인(Token Game·속성)→교정의 4단을 순서대로 밟는다"),
        ("자동 대조 해석", "run_sample.py의 통과/실패가 무엇을 말하는지 읽는다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — '오류 원인 2개 서술'과 '변경 실험 기록'이 오늘 산출물로 완성됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 4가 검증 목표(연구 트랙 6회차)의 대표 연습. 진단 순서를 습관으로 만드는 것이 실무 효과의 핵심.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "15·5·4회차에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("가져올 것", PRIMARY, TINT, [
            ("15회차 모델", "mm12(k=2)와 π 비율 (1:ρ:…:ρᵏ) 유도 전체"),
            ("불변량 (5회차)", "구조 검사의 도구 — 오늘은 '못 잡는 오류'도 봅니다"),
            ("자원 반환 (4회차)", "47장 발화 순서 디버깅 — 흔한 실수의 원조"),
            ("run_sample", "실행+기준값 대조 자동화(1회차부터 사용)"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("민감도 분석", "Δ지표/Δ파라미터 — 어느 손잡이가 크게 움직이나"),
            ("파라미터 스윕", "k=1..3을 한 흐름에서 돌리고 표·차트로"),
            ("오류 진단 절차", "증상→가설→확인→교정의 4단 프레임"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("새 문법", "새 키워드는 없습니다 — 15회차 .mry의 숫자만 바꿉니다"),
            ("시뮬레이션", "여전히 정상상태 direct 해석만 사용합니다"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=12.5, gap=9, dot=c)
    note(s, "'새 문법 없음'이 이 회차의 선물 — 시간을 실험 설계와 해석에 전부 쓴다. 4회차 47장은 F섹션에서 직접 회수.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "오늘의 실험 지도", "기준 모델 하나, 변형 넷 — 총 다섯 파일")
    rows = [
        ["모델(태그)", "바꾸는 것", "고정", "질문"],
        ["mm11", "— (15회차 실행값 재인용)", "전부", "k=1 기준점"],
        ["mm12 — 기준", "—", "전부", "k=2 기준점"],
        ["mm13", "free 토큰 2→3", "λ·μ·구조", "용량 +1의 효과"],
        ["mm12_s05 (mm12s05)", "service delay 1→0.5", "k=2·λ·구조", "서비스 2배의 효과"],
        ["mm12_broken (mm0)", "free 토큰 2→0", "λ·μ·구조", "오류 주입 — 진단 연습"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[2.4,2.7,1.7,2.6], size=12, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 5.35, 12.0, 1.4, [
        ("공통 규칙", "각 실험에서 바꾸는 것은 정확히 하나 — 두 개를 함께 바꾸면 원인을 특정할 수 없습니다"),
        ("기록 순서", "실험마다 '예측 먼저 → 실행 → 대조' — 15회차에서 완성한 사이클 그대로"),
    ], size=13, gap=8)
    note(s, "5개 파일이 run_sample.py MODELS 순서와 1:1. broken의 태그가 mm0인 이유(모델 안 println 태그)는 24장에서.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "민감도 분석이란", "결론이 어느 손잡이에 얼마나 반응하는가")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "민감도 (sensitivity)",
        "파라미터를 단위 크기만큼 바꿀 때 지표가 얼마나 움직이는지의 척도입니다.\n"
        "민감도가 큰 파라미터가 설계·투자 우선순위이고, 작은 파라미터는 신경 쓸 필요가 없다는 뜻이기도 합니다.",
        formula="감도 ≈ Δ지표 / Δ파라미터")
    rows = [
        ["파라미터", "단위", "만원 π_k에 작용하는 경로"],
        ["용량 k", "자리 1개", "분모(등비합)와 분자 ρᵏ 동시 변화"],
        ["서비스 μ", "×2 (1/h→2/h)", "ρ = λ/μ 자체가 0.8→0.4로 변화"],
        ["도착 λ", "×2 (0.8→1.6/h)", "ρ 증가 — 오늘은 고정(18회차 예측)"],
    ]
    tbl(s, 7.15, 1.95, 5.75, rows, col_w=[1.5,1.5,2.9], size=11.5, row_h=0.62, bold_col0=True)
    rect(s, 0.55, 4.3, 12.25, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.5, 11.7, 1.0,
       "왜 필요한가 — '차단을 줄이고 싶다'는 소망은 실행 문장이 아닙니다. k를 늘릴지 μ를 높일지(점원 추가? 장비 교체?)\n"
       "선택해야 하는데, 근거는 감도와 비용입니다. 오늘은 감도를 π 공식과 실측으로 계산하고, 비용은 정성적으로 논합니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "Mercury의 Sensitivity Analysis(매뉴얼 2.5절) — SPN 파라미터의 편미분 감도 지수도 지원합니다(26장 Experiment와 별개)")
    note(s, "감도 정의는 느슨한 유한차분 버전 사용 — 매뉴얼의 편미분 지수는 심화. 실무 감은 '한 단위에 몇 %p'로 충분.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "한 번에 하나만", "통제 변수 — 실험 설계의 첫 규칙")
    def_card(s, 0.55, 1.75, 6.3, 1.95, "통제된 비교 (controlled experiment)",
        "결과가 달라졌을 때 그 원인을 단 하나의 변경으로 돌리려면, 바꾸는 것도 기록하는 것도 하나여야 합니다.\n"
        "k와 μ를 동시에 바꾸면 개선이 어느 쪽 몫인지 영원히 알 수 없습니다.",
        formula="바꾸는 것 1개 · 기록(예측·실행) 2개 · 나머지 전부 고정")
    rows = [
        ["실험", "변경", "고정", "비교 대상"],
        ["A — 용량", "k: 2→3", "λ=0.8, μ=1", "mm12 vs mm13"],
        ["B — 속도", "μ: 1→2", "k=2, λ=0.8", "mm12 vs mm12_s05"],
        ["A vs B", "—", "출발점 mm12 동일", "Δ만원끼리 크기 비교"],
    ]
    tbl(s, 7.15, 1.95, 5.75, rows, col_w=[1.15,1.4,1.7,1.9], size=11.5, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.15, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.35, 11.7, 1.15,
       "기록 양식 — 각 실험에 '기준 모델 · 바꾼 값 · 고정한 값 · 결과 방향' 네 칸이 반드시 따라옵니다(계획서 16회차 완료 기준).\n"
       "오늘 덱의 결과 표(33·36장)가 이 양식의 예시입니다. 과제 보고서도 같은 칸으로 씁니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "9회차에서 이미 같은 규칙을 썼음을 상기시키기 — 인력 수 하나만 바꿨던 실험. 오늘은 그 규칙에 이름을 붙임.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "오류 진단의 관점", "증상 → 가설 → 확인 → 교정")
    def_card(s, 0.55, 1.75, 6.3, 2.1, "오류 진단 (debugging)",
        "모델이 '틀린 값'을 낼 때와 '죽은 값'을 낼 때가 다릅니다. 죽은 값(전부 0, 전부 동일)은\n"
        "구조나 초기화의 문제일 가능성이 큽니다. 진단은 순서가 있습니다 — 찍기 전에 가설을 먼저 적습니다.",
        formula="증상 → 가설(원인 후보) → 확인(Token Game·속성) → 교정·재실행")
    rows = [
        ["관찰 도구", "보는 것", "못 보는 것"],
        ["Token Game (1회차)", "활성 전이·발화 순서", "확률·rate"],
        ["Place 속성", "초기 marking 실제값", "동작 중 변화"],
        ["보존 검사 (5회차)", "구조 법칙 위반", "초기값·파라미터 오류"],
        ["기준값 대조", "값 자체의 정확도", "왜 틀렸는가"],
    ]
    tbl(s, 7.15, 1.95, 5.75, rows, col_w=[1.9,2.0,2.1], size=11.5, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.35, 6.3, 1.4, fill=GTINT, round_=0.05)
    tx(s, 0.8, 4.55, 5.8, 1.05,
       "핵심 태도 — Mercury는 오류를 경고하지 않습니다. free=0도 '문법적으로 완벽한 모델'입니다.\n"
       "그래서 결과를 읽는 사람이 증상을 알아봐야 합니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "'컴파일은 되는데 틀린 모델'이 실무의 진짜 적. 오늘 broken 사례가 그 화신 — 경고 없이 0,0,0만 출력.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "오류의 세 가지 출처", "이 수업에서 실제로 겪은 것들")
    cards = [
        ("파라미터 착오", "delay에 rate를 넣음(2회차),\n단위 혼동(1회차)\n증상 — 값이 크게 틀림", AMBER, ATINT),
        ("구조 오류", "자원 반환 arc 누락(4회차 47장),\n억제 조건 반대\n증상 — 특정 marking에서 정지", PRIMARY, TINT),
        ("초기값 오류", "free=0으로 초기화(오늘)\n— 토큰 누락·과다\n증상 — 지표가 0·정체", RED, RGBColor(0xF9,0xE9,0xE7)),
    ]
    for i, (t, d, c, tint) in enumerate(cards):
        x = 0.55 + i*4.2
        rect(s, x, 1.85, 3.9, 2.6, fill=tint, round_=0.06)
        tx(s, x+0.25, 2.1, 3.4, 0.4, t, size=15, bold=True, color=c)
        tx(s, x+0.25, 2.62, 3.45, 1.6, d, size=12.5, color=TEXT, leading=1.35)
    rect(s, 0.55, 4.85, 12.25, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 5.05, 11.7, 1.0,
       "출처마다 잡는 도구가 다릅니다 — 파라미터는 기준값 대조, 구조는 불변량·Token Game, 초기값은 속성 화면 확인.\n"
       "'어떤 종류인지 먼저 고르기'가 진단의 절반입니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "3분류는 강의용 정리 — 실제는 섞입니다. 오늘 broken은 '초기값'이지만 증상은 '구조처럼' 보이는 점이 포인트.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "π 공식이 곧 스윕 도구", "모든 실험을 실행 전에 계산해 둡니다")
    chip(s, 0.55, 1.62, "기준값")
    rect(s, 0.55, 2.0, 6.3, 1.5, fill=TINT, round_=0.06)
    tx(s, 0.85, 2.22, 5.8, 0.4, "만원확률 — 닫힌 공식", size=14.5, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.7, 5.8, 0.65, "π_k = ρᵏ / (1 + ρ + … + ρᵏ),   ρ = λ/μ",
       size=17, bold=True, color=INK, font=FM)
    rows = [
        ["실험", "ρ", "k", "π_k 예측"],
        ["A — mm13", "0.8", "3", "0.173442"],
        ["B — mm12_s05", "0.4", "2", "0.102564"],
        ["오류 — broken", "0.8", "(2)", "(0이어야 정상 — 0.2623 예상)"],
    ]
    tbl(s, 7.15, 2.0, 5.75, rows, col_w=[1.9,0.8,0.8,2.6], size=12, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.05, 6.3, 2.2, [
        ("k 실험", "ρ 고정 — 분모 항 하나 추가와 분자 ρᵏ의 경쟁"),
        ("μ 실험", "ρ 자체가 바뀜 — 모든 항이 함께 움직입니다(12–14장)"),
        ("broken", "공식 적용 자체가 불가 — marking이 0만 도달(17장)"),
    ], size=13, gap=10)
    tx(s, 7.15, 4.05, 5.75, 1.6,
       "공식이 있으면 스윕의 결과를 전부 '예측'으로\n가질 수 있습니다. 실행은 예측 확인일 뿐 —\n"
       "이 관점이 18회차 설계 보고서의 뼈대입니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "broken 행의 '예상 0.2623'이 중요 — 정상 모델이라면 나와야 할 값. '예측과 다른 결과'가 진단의 출발 신호.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실험 설계 — 두 축을 분리", "k를 움직이는 실험과 μ를 움직이는 실험")
    steps = [("공통 출발", "mm12 — k=2, λ=0.8/h,\nμ=1/h, 만원 0.262295"),
             ("실험 A — 용량", "k 2→3, μ 고정\nπ₃ = 0.512/2.952"),
             ("실험 B — 속도", "μ 1→2 (delay 1→0.5),\nk=2 고정, ρ'=0.4"),
             ("비교", "Δ만원 · Δ처리율 —\n감도와 비용으로 읽기")]
    for i, (t, d) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.2, 2.9, 2.0, fill=TINT if i % 2 == 0 else GTINT, round_=0.08)
        badge(s, x+1.17, 2.4, i+1, fill=PRIMARY, size=15)
        tx(s, x+0.1, 2.95, 2.7, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.12, 3.32, 2.66, 0.8, d, size=11, color=MUTED, align=PP_ALIGN.CENTER, leading=1.25)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.6, 12.2, 0.5,
       "두 실험 모두 출발점은 mm12 — 그래서 결과를 같은 표·같은 축에 놓고 비교할 수 있습니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.2, 12.2, 0.9,
       "무엇을 예약하나 — A: 만원 0.2623→0.1734(Δ −0.0889) / B: 0.2623→0.1026(Δ −0.1597).\n"
       "B의 감소량이 더 큽니다. 이 '감도 차이'가 오늘의 첫 번째 결론 후보입니다(38장).",
       size=13, color=MUTED, leading=1.35)
    note(s, "예약을 먼저 적게 하는 습관(2회차 14장)의 스윕 버전. 감도 비교의 결론은 37–38장에서 실측으로 확정.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "k별 π 비율표", "하나의 ρ로 세 개의 분포를 씁니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["k", "비율 (1 : ρ : … : ρᵏ)", "분모 Σ", "π₀", "π_k 만원"],
        ["1", "1 : 0.8", "1.8", "0.555556", "0.444444"],
        ["2", "1 : 0.8 : 0.64", "2.44", "0.409836", "0.262295"],
        ["3", "1 : 0.8 : 0.64 : 0.512", "2.952", "0.338753", "0.173442"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[0.6,3.6,1.1,1.4,1.9], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.55, 12.0, 1.6, [
        ("등비의 구조", "각 상태 비율은 앞 상태의 ρ배 — k가 늘면 분모만 늘고 기존 비율은 그대로 재사용됩니다"),
        ("만원의 감소", "0.444444 → 0.262295 → 0.173442 : 감소량 자체가 감쇠합니다(−0.182, −0.089)"),
        ("15회차 예측 회수", "k=3의 0.173442는 15회차 18·42장에서 미리 계산해 둔 값 — 오늘 실행으로 잠급니다"),
    ], size=13, gap=8)
    footer(s, "π₀ = 1/2.952 = 0.338753 — k가 커질수록 빈 가게 확률도 내려갑니다(사람이 더 많이 있음)")
    note(s, "분모만 바꿔 끼우는 계산임을 체감시키기 — 칠판에 2.44→2.952 한 줄. π₀ 감소는 busy 증가의 직접 원인.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "실험 B — ρ' = λ/μ'", "서비스를 2배 빠르게 하면 ρ가 절반이 됩니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("delay → rate", "service delay 1 → 0.5 h\nμ' = 1/0.5 = 2 h⁻¹"),
        ("ρ 갱신", "ρ' = λ/μ' = 0.8/2 = 0.4\n(원래 0.8)"),
        ("비율 재작성", "(1 : 0.4 : 0.16), 분모 1.56\n— k=2 그대로"),
        ("만원", "π₂' = 0.16/1.56\n= 0.102564"),
    ], gap=1.02)
    rect(s, 6.9, 2.15, 5.95, 1.9, fill=ATINT, round_=0.06)
    tx(s, 7.15, 2.38, 5.45, 0.4, "관계식 — μ 실험은 ρ 실험입니다", size=14.5, bold=True, color=AMBER)
    tx(s, 7.15, 2.85, 5.45, 1.1,
       "ρ = λ/μ 이므로 μ를 2배 하면 ρ가 1/2이 됩니다. delay 입력은 0.5지만\n"
       "계산은 ρ' = 0.4 하나로 끝납니다 — 환산 실수를 막는 표준 경로.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 6.9, 4.3, 5.95, 1.55, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.15, 4.5, 5.45, 1.2,
       "나머지 지표 예약 — 평균 (0.4+2×0.16)/1.56 = 0.461538명,\n"
       "가동률 (0.4+0.16)/1.56 = 0.358974, 처리율 2×0.358974 = 0.717949명/h\n(파생 계산 — stdout에는 busy까지).",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "'delay 0.5를 π 공식에 그대로 넣는' 사고 사고를 차단 — 반드시 rate→ρ 경유. 처리율은 μ'×busy로 2배 효과까지 반영.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "손계산 총표 — 예약값", "실행 전에 전부 계산해 둡니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["모델", "만원 π_k", "평균 E{#buffer}", "가동률", "처리율(명/h)"],
        ["mm11 (k=1)", "0.444444", "0.444444", "0.444444", "0.444444"],
        ["mm12 (k=2)", "0.262295", "0.852459", "0.590164", "0.590164"],
        ["mm13 (k=3)", "0.173442", "1.224932", "0.661247", "0.661247"],
        ["mm12_s05 (μ'=2)", "0.102564", "0.461538", "0.358974", "0.717949"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.3,1.9,2.2,1.8,2.0], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 5.05, 12.0, 1.6, [
        ("k=3 계산", "E = (0.8+2·0.64+3·0.512)/2.952 = 3.616/2.952 = 1.224932 · 가동 = 1.952/2.952 = 0.661247"),
        ("s05 계산", "E = 0.72/1.56 = 0.461538 · 가동 = 0.56/1.56 = 0.358974 · 처리율 = μ'×busy = 2×0.358974"),
        ("주목", "s05는 평균 고객이 오히려 줄고(0.852→0.462) 처리율은 오릅니다 — 빨리 끝내니 쌓이지 않습니다"),
    ], size=12.5, gap=8)
    note(s, "s05의 '평균 감소 + 처리율 증가'가 직관 반전 포인트 — 빠른 서버는 재고도 줄입니다. 36장 실측으로 확인.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "예측 문제 — 무엇이 더 셀까", "감도 대결, 먼저 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. 만원확률 0.262295를 줄이는 두 선택지 — 대기석 하나 추가(k=3)와\n서비스 2배 가속(μ'=2). 어느 쪽이 만원을 더 많이 줄일까요?",
       size=20, bold=True, color=INK, leading=1.3)
    rows = [
        ["선택지", "비용의 성격", "예측 π_k", "감점 후보"],
        ["A — k 2→3", "공간·좌석(구조 투자)", "0.173442 (Δ −0.0889)", "□"],
        ["B — μ 1→2", "인력·장비(운영 투자)", "0.102564 (Δ −0.1597)", "□"],
    ]
    tbl(s, 0.55, 3.85, 12.2, rows, col_w=[2.0,3.2,3.2,1.2], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.6, 12.2, 0.8,
       "정답은 이미 14장 표에 있습니다 — 실측 확인은 36–38장. 중요한 것은 '더 쎈 쪽이 곧 더 나은 선택'이 아니라는 점,\n"
       "비용의 종류가 다르므로 감도는 우선순위의 재료일 뿐이라는 점입니다.",
       size=13.5, color=MUTED, leading=1.35)
    note(s, "B가 약 1.8배 더 셈(Δ비 0.1597/0.0889). '감도≠정답' 프레임을 미리 깔아 17–18회차 비용 논의와 연결.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "예측 문제 ② — 망가뜨리기", "free=0이면 무슨 일이 생길까")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 7.4, 1.6,
       "Q. 실수로 free의 초기 토큰을 0으로 둔 mm12를 실행하면\n세 지표(만원·평균·가동)는 각각 무엇으로 나올까요?\n'만원확률 0'은 좋은 소식인가요?",
       size=19, bold=True, color=INK, leading=1.32)
    rows = [
        ["전이", "활성 조건", "free=0이면"],
        ["enter", "generated≥1, free≥1", "영구 비활성"],
        ["loss", "generated≥1, free=0", "항상 활성"],
        ["service", "buffer≥1", "buffer가 못 쌓임 → 사실상 죽음"],
    ]
    tbl(s, 8.2, 2.2, 4.6, rows, col_w=[1.0,1.9,1.7], size=11.5, row_h=0.6, bold_col0=True)
    tx(s, 8.2, 4.85, 4.6, 0.9, "예측 — buffer는 영원히 0. 세 지표 전부 0.\n그리고 도착은 100% 버려집니다.",
       size=12.5, bold=True, color=RED, leading=1.35)
    tx(s, 0.55, 4.6, 7.4, 1.3,
       "이것이 오늘의 오류 주입 실험(mm12_broken)입니다 — 문법 오류가 아니라\n초기화 누락. Mercury는 아무 경고 없이 0,0,0을 출력합니다.\n"
       "'만원확률 0'이 목표 달성이 아니라 시스템 사망일 수 있다는 것이 핵심입니다.",
       size=13.5, color=TEXT, leading=1.4)
    note(s, "15회차 38장 경계 사례(k=0 논의)·과제 ①과 정확히 연결. 학생이 이미 답을 본 상태라면 진단 '절차'에 집중하게 하기.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "왜 전부 0인가 — 손계산", "도달 marking이 하나뿐인 모델")
    chip(s, 0.55, 1.62, "모식도")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("초기 marking", "(#buffer,#free,#generated) = (0,0,0)\nenter는 free≥1이 필요 — 불가"),
        ("generate 발화 후", "(0,0,1): loss만 활성\n(억제 조건 free=0 성립)"),
        ("loss 발화 후", "(0,0,0) — 제자리\n이 순환만 영원히 반복"),
        ("정상상태", "π{(0,0,0)·(0,0,1)} = 1\nbuffer 관련 지표 전부 0"),
    ], gap=1.02)
    ctmc_chain(s, 6.9, 2.35, 5.9, 1.6,
               states=[("대기 (0,0,0)", 0.16, 0.5, False, True),
                       ("도착 (0,0,1)", 0.84, 0.5, False, False)],
               arcs=[("대기 (0,0,0)", "도착 (0,0,1)", "λ=0.8", 0.24),
                     ("도착 (0,0,1)", "대기 (0,0,0)", "즉시 loss", 0.24)], d=0.62, size=11)
    tx(s, 6.9, 4.15, 5.9, 0.3, "살아남은 CTMC — buffer 상태는 존재하지 않습니다",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    rect(s, 6.9, 4.7, 5.95, 1.2, fill=RGBColor(0xF9,0xE9,0xE7), round_=0.05)
    tx(s, 7.15, 4.9, 5.45, 0.85,
       "진짜 손실 — 처리율 0(아무도 서비스 못 받음)·도착 100% 차단.\n"
       "만원확률 0은 '버리는 일이 없다'가 아니라 '전부 버린다'였습니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "즉시 전이가 있는 marking은 시간 0에 지나가므로 CTMC엔 안 남는다는 6회차 지식이 자동 사용됨 — (0,0,1)은 소멸 상태.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "진단 순서 리허설", "실행 전에 무엇을 볼지 정해 둡니다")
    rows = [
        ["단계", "행동", "기대 관찰"],
        ["1. 증상 확인", "stdout 읽기", "0, 0, 0 — 세 지표 동시 0"],
        ["2. 가설", "어디가 고장? 후보 3종 중 선택", "초기값 오류(free) 후보"],
        ["3. 확인 — Token Game", "generate→loss 반복 재현", "enter가 절대 초록이 안 됨"],
        ["4. 확인 — 속성", "Place Properties 열기", "free Marking = 0 발견"],
        ["5. 교정·재실행", "free=2 복구 후 실행", "mm12 값(0.262295…) 회복"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.5,4.3,5.4], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 5.5, 12.2, 0.9,
       "이 표가 곧 오늘 F섹션의 진단 실연 대본입니다(42장 이후). 실제로는 2→3 사이에서 '가설을 문장으로 적는' 것이\n"
       "가장 중요합니다 — 도구를 무작정 만지는 것과 진단의 차이가 여기 있습니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "5단계 프레임을 먼저 주고 F섹션에서 그대로 연기 — '이미 답을 아는 진단'도 절차 연습으로서 가치 있음.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "실행 준비 표", "다섯 모델의 파라미터 최종 확인")
    rows = [
        ["모델", "free 토큰(k)", "service delay", "ρ", "metric full 식", "태그"],
        ["mm11", "1", "1", "0.8", "P{#buffer=1}", "mm11"],
        ["mm12", "2", "1", "0.8", "P{#buffer=2}", "mm12"],
        ["mm13", "3", "1", "0.8", "P{#buffer=3}", "mm13"],
        ["mm12_s05", "2", "0.5", "0.4", "P{#buffer=2}", "mm12s05"],
        ["mm12_broken", "0", "1", "0.8", "P{#buffer=2}", "mm0"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[2.0,1.6,1.6,0.8,2.4,1.4], size=12, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 5.35, 12.0, 1.3, [
        ("차이는 숫자뿐", "다섯 파일의 구조(arc·전이 종류)는 완전히 동일합니다 — diff는 각기 한 줄"),
        ("태그의 정체", "println의 RESULT 첫 칸 — mm12_s05는 mm12s05, broken은 mm0로 찍힙니다"),
    ], size=13, gap=8)
    note(s, "이 표가 run_sample MODELS 순서와 일치. 태그 mm0는 모델 파일 안 main의 태그를 그대로 쓴 것임을 24장에서 재확인.")

# ---------- D. 설계·모델 만들기 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "변형 모델 만들기 로드맵", "세 가지 변경, 각각 한 줄")
    steps = [("k 변경", "mm12 → mm13\nfree 토큰 2→3 — 21장", None),
             ("μ 변경", "mm12 → mm12_s05\ndelay 1→0.5 — 23장", None),
             ("오류 주입", "mm12 → mm12_broken\nfree 토큰 2→0 — 24장", None)]
    for i, (t, d, _) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.75, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.08, 2.7, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.6, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.15)
        if i < 2:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    rect(s, 10.0, 2.3, 2.8, 1.75, fill=ATINT, round_=0.08)
    tx(s, 10.2, 2.5, 2.4, 0.4, "공통 절차", size=13, bold=True, color=AMBER)
    tx(s, 10.2, 2.95, 2.45, 1.0, "mm12.mry 복사 →\n한 줄(또는 두 줄) 수정 →\n태그 바꿔 저장", size=10.5,
       color=MUTED, leading=1.25)
    tx(s, 0.55, 4.5, 12.2, 0.5,
       "k=1(mm11)은 15회차 실행값을 그대로 재인용합니다 — 새로 실행하지 않습니다(기록 재사용 관례).",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 0.9,
       "각 변경에서 '무엇이 고정되었는가'를 파일에서 눈으로 확인하는 것이 오늘 D섹션의 목적입니다.\n"
       "diff 한 줄 = 실험 설계 한 건 — 이 리듬이 17·18회차 종합 예제의 작업 단위가 됩니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "GUI 사용자는 복사 후 Place/Timed 속성만 고침. CLI 사용자는 파일 복사+한 줄. 둘 다 같은 diff를 만든다.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "k=3 모델 — mm13", "토큰 하나와 metric 식 한 군데")
    img_h(s, f"{FIG}/fig49_place_props.png", 8.4, 2.1, 4.3, 2.9)
    tx(s, 8.4, 5.15, 4.3, 0.5, "Place Properties — free의 Marking 3 입력 (매뉴얼 Figure 49)\nGUI에서 바꾸는 곳은 이 창 하나",
       size=11, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    code_block(s, 0.55, 2.05, 7.6, 2.2, [
        [("SPN MM13 {", "E8EDF2")],
        [(" place buffer;", "E8EDF2")],
        [(" place free(tokens=3);", "7FD1A8")],
        [(" place generated;", "E8EDF2")],
        [(" ... enter·loss·generate·service — mm12와 동일 ...", "8FA8BC")],
        [(" metric full = ... expression=\"P{#buffer=3}\");", "7FD1A8")],
        [(" ... nq·busy 동일 ... (RESULT 태그 mm13)", "8FA8BC")],
    ], size=10.5, title="mm13.mry — mm12와의 차이(초록 두 줄)")
    rows = [
        ["변경 지점", "mm12", "mm13"],
        ["free 초기 토큰", "2", "3"],
        ["metric full 식", "P{#buffer=2}", "P{#buffer=3}"],
        ["나머지 전부", "—", "동일(고정)"],
    ]
    tbl(s, 0.55, 4.35, 7.6, rows, col_w=[2.4,1.9,2.3], size=11.5, row_h=0.44, bold_col0=True)
    tx(s, 0.55, 6.7, 7.6, 0.35, "15회차 27장 diff와 정확히 같은 패턴 — k 실험의 표준 절차입니다.",
       size=12, color=MUTED)
    note(s, "'두 군데를 같이 바꿔야 함'(토큰+식)을 다시 각인 — 한쪽만 바꾸면 P{#buffer=2}가 k=3 모델에서 만원이 아니게 됨(함정 질문거리).")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "mm13.mry 전문", "실제 파일 그대로 — 15회차 문법의 재활용")
    chip(s, 0.55, 1.62, "모식도")
    code_block(s, 0.55, 2.05, 7.6, 4.55, [
        [("SPN MM13 {", "E8EDF2")],
        [(" place buffer;", "E8EDF2")],
        [(" place free(tokens=3);", "7FD1A8")],
        [(" place generated;", "E8EDF2")],
        [(" immediateTransition enter(inputs=[generated,free],", "E8EDF2")],
        [("   outputs=[buffer]);", "E8EDF2")],
        [(" immediateTransition loss(inputs=[generated],", "E8EDF2")],
        [("   inhibitors=[free]);", "E8EDF2")],
        [(" timedTransition generate(outputs=[generated], delay=1.25);", "E8EDF2")],
        [(" timedTransition service(inputs=[buffer], outputs=[free], delay=1);", "E8EDF2")],
        [(" metric full = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#buffer=3}\");", "7FD1A8")],
        [(" metric nq = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"E{#buffer}\");", "E8EDF2")],
        [(" metric busy = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#buffer>0}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("main { f=...; n=...; b=...; println(\"RESULT,mm13,0,\"..f..\",\"..n..\",\"..b); }", "8FA8BC")],
    ], size=10, title="models/mm13.mry (main 요약 표기)")
    tx(s, 8.5, 2.2, 4.35, 4.2,
       "15회차 mm11 전문(26장)과\n나란히 놓아 보세요 —\n\n"
       "•  다른 줄: free(tokens=3),\n    P{#buffer=3}, 태그 mm13\n"
       "•  같은 줄: 나머지 전부\n\n"
       "새 문법이 하나도 없습니다.\n파일 3통(k=1·2·3)이 곧\n'용량 스윕'의 실험 기록입니다.",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "전문 표기로 '실험 재현 가능성' 강조 — 파일·stdout만 있으면 누구나 표(33장)를 다시 만들 수 있음.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "μ 변경 — mm12_s05", "delay 1 → 0.5, 이번엔 한 곳만")
    code_block(s, 0.55, 2.05, 7.6, 2.05, [
        [("SPN MM12 {", "E8EDF2")],
        [(" place buffer;  place free(tokens=2);  place generated;", "E8EDF2")],
        [(" ... enter·loss·generate(delay=1.25) 동일 ...", "8FA8BC")],
        [(" timedTransition service(inputs=[buffer], outputs=[free], delay=0.5);", "7FD1A8")],
        [(" ... metric 3개 동일 ... (RESULT 태그 mm12s05)", "8FA8BC")],
    ], size=10.5, title="mm12_s05.mry — 차이는 service delay 한 줄")
    rows = [
        ["항목", "mm12", "mm12_s05", "고정 여부"],
        ["service delay", "1 h (μ=1)", "0.5 h (μ'=2)", "변경"],
        ["free 토큰(k)", "2", "2", "고정"],
        ["metric 식", "P{#buffer=2} 등", "동일", "고정"],
    ]
    tbl(s, 0.55, 4.45, 7.6, rows, col_w=[2.0,1.9,1.9,1.6], size=11.5, row_h=0.5, bold_col0=True)
    rect(s, 8.5, 2.05, 4.35, 3.1, fill=GTINT, round_=0.05)
    tx(s, 8.75, 2.28, 3.85, 0.4, "실험 B의 통제 상태", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.75, 2.75, 3.9, 2.2,
       "k=2와 λ=0.8을 고정했으므로\n결과 차이는 전부 μ'의 몫.\n\n"
       "delay 0.5 = 평균 30분 —\n'rate 0.5를 넣었다'가 아니라\n'평균이 절반'임을 표로 확인\n(2회차 실수 방지).",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 8.5, 5.35, 4.35, 0.5, "metric 식은 k 실험과 달리 안 바꿉니다 — k가 그대로여서.",
       size=12, color=MUTED, leading=1.3)
    note(s, "'μ 실험에선 식 고정' — 21장과 대비되는 지점. ρ'=0.4 환산은 이미 13장에서 완료.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "오류 주입 — mm12_broken", "일부러 망가뜨린 모델 (태그 mm0)")
    code_block(s, 0.55, 2.05, 7.6, 2.05, [
        [("SPN MM12 {", "E8EDF2")],
        [(" place buffer;", "E8EDF2")],
        [(" place free(tokens=0);", "F2A69B")],
        [(" place generated;", "E8EDF2")],
        [(" ... 나머지는 mm12와 완전히 동일 ...", "8FA8BC")],
        [("main { ... println(\"RESULT,mm0,0,\"..f..\",\"..n..\",\"..b); }", "F2A69B")],
    ], size=10.5, title="mm12_broken.mry — 빨간 두 줄이 오류")
    rows = [
        ["항목", "mm12", "mm12_broken"],
        ["free 초기 토큰", "2", "0 — 용량이 사라짐"],
        ["문법 오류?", "—", "없음 — 정상적으로 실행됨"],
        ["RESULT 태그", "mm12", "mm0"],
    ]
    tbl(s, 0.55, 4.45, 7.6, rows, col_w=[2.1,1.9,3.0], size=11.5, row_h=0.52, bold_col0=True)
    rect(s, 8.5, 2.05, 4.35, 3.35, fill=RGBColor(0xF9,0xE9,0xE7), round_=0.05)
    tx(s, 8.75, 2.28, 3.85, 0.4, "이런 실수의 실제 모습", size=13.5, bold=True, color=RED)
    tx(s, 8.75, 2.75, 3.9, 2.45,
       "•  place 새로 만들고 marking을\n    깜빡함(기본 0)\n"
       "•  복사본에서 토큰을 지우고\n    저장\n"
       "•  Definitions K의 기본값을\n    0으로 둠\n\n"
       "오류 메시지는 없습니다 —\n결과(0,0,0)가 유일한 단서입니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "태그 mm0는 파일 그대로 — run_sample 출력에서 mm12s05·mm0 태그가 나오는 이유를 학생이 연결하도록.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "Definitions — 스윕의 재료", "K와 mu를 변수로 만들면 실험이 한결 수월해집니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig56_definition_props.png", 0.7, 2.0, 4.7, 3.1)
    tx(s, 0.7, 5.2, 4.7, 0.3, "Definition Properties (매뉴얼 Figure 56)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["정의", "기본값", "바꿔 보는 값", "실험"],
        ["K (용량)", "2", "1, 2, 3", "A — k 스윕"],
        ["MU (서비스율)", "1", "0.5(delay)", "B — 속도"],
        ["LAMBDA (도착률)", "0.8", "고정", "— (18회차)"],
    ]
    tbl(s, 5.85, 2.0, 7.0, rows, col_w=[1.6,1.2,1.9,1.9], size=12, row_h=0.6, bold_col0=True)
    tx(s, 5.85, 4.65, 7.0, 1.4,
       "free의 marking=K, service의 delay=1/MU로 참조하게 두면 파일을 고치지 않고 값을 돌릴 수 있습니다 —\n"
       "15회차 25장의 약속대로, 오늘 우리 CLI 기록은 여전히 '값을 직접 적은 다섯 파일'입니다.\n"
       "(기록용 파일 vs 실험용 정의의 역할 분담 — 다음 장 Experiment와 이어짐)",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "정의 이름은 대문자 관례. 'MU=서비스율'이면 delay=1/MU — 정의에 rate를 두고 delay에서 역수를 취하는 흐름이 안전.")
