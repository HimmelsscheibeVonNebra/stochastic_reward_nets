# -*- coding: utf-8 -*-
"""9회차 슬라이드 1–24번."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # lecture09 루트

# 실측값 (results/*_stdout.txt 원본)
R1 = dict(up1=0.9836065496881906, eup=1.8032786744283493,
          p2=0.8196721247401588, p1=0.16393442494803176, p0=0.016393450311809436)
R2 = dict(up1=0.9917355332818464, eup=1.8181818110167185,
          p2=0.826446277734872, p1=0.1652892555469744, p0=0.008264466718153545)


def _shared_net(s, x, y, sc=1.0, up=2, repairmen=1,
                c_place=None, c_bar=None, c_txt=None, c_tok=None, size=None):
    """공유 수리 net(장비 up대·인력 repairmen명) 전용 그리기 헬퍼.
    Repairman↔Repair 왕복 arc는 좌우로 살짝 갈라 겹침을 피한다."""
    c_place = c_place or PRIMARY; c_bar = c_bar or PRIM_D
    c_txt = c_txt or INK; c_tok = c_tok or INK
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
            circle(s, cx, cy, 0.17 * sc, fill=c_tok, line=None)
        elif k == 2:
            circle(s, cx - 0.12 * sc, cy, 0.15 * sc, fill=c_tok, line=None)
            circle(s, cx + 0.12 * sc, cy, 0.15 * sc, fill=c_tok, line=None)
        elif k >= 3:
            tx(s, cx - 0.35 * sc, cy - 0.17 * sc, 0.7 * sc, 0.34 * sc, str(k),
               size=11 * sc + 2, bold=True, color=c_txt, align=PP_ALIGN.CENTER)

    # arcs
    for (x1, y1, x2, y2) in [
        (x + 1.26 * sc, y + 0.84 * sc, x + 2.76 * sc, y + 0.62 * sc),   # Up→Fail
        (x + 3.04 * sc, y + 0.62 * sc, x + 4.54 * sc, y + 0.84 * sc),   # Fail→Down
        (x + 4.54 * sc, y + 1.46 * sc, x + 3.04 * sc, y + 2.22 * sc),   # Down→Repair
        (x + 2.76 * sc, y + 2.22 * sc, x + 1.26 * sc, y + 1.46 * sc),   # Repair→Up
        (x + 2.62 * sc, y + 3.20 * sc, x + 2.76 * sc, y + 2.86 * sc),   # Repairman→Repair
        (x + 3.04 * sc, y + 2.86 * sc, x + 3.18 * sc, y + 3.20 * sc),   # Repair→Repairman
    ]:
        arrow(s, x1, y1, x2, y2, color=c_place, w=max(1.4, 1.7 * sc))
    # transitions
    for (cx, cy, nm) in [(failC[0], failC[1], "Fail"), (repC[0], repC[1], "Repair")]:
        rect(s, cx - bw / 2, cy - bh / 2, bw, bh, fill=WHITE, line=c_bar, lw=1.6)
        tx(s, cx + bw / 2 + 0.06 * sc, cy - 0.16 * sc, 1.3 * sc, 0.32 * sc, nm,
           size=size, bold=True, color=c_txt)
    # places
    for (c, nm, k) in [(upC, "Up", up), (dnC, "Down", 0), (rmC, "Repairman", repairmen)]:
        d = pd if nm != "Repairman" else 0.80 * sc
        circle(s, c[0], c[1], d, fill=WHITE, line=c_place, lw=max(1.6, 1.9 * sc))
        _tok(c[0], c[1], k)
        tx(s, c[0] - 0.85 * sc, c[1] + d / 2 + 0.05 * sc, 1.7 * sc, 0.3 * sc, nm,
           size=size, bold=True, color=c_txt, align=PP_ALIGN.CENTER)
    return {"up": upC, "down": dnC, "fail": failC, "repair": repC, "rman": rmC,
            "w": 5.85 * sc, "h": 4.25 * sc}


# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    _shared_net(s, 7.6, 1.75, sc=0.82, up=2, repairmen=2,
                c_place=LIGHT, c_bar=RGBColor(0x3E, 0x5A, 0x72), c_txt=WHITE, c_tok=LGREEN)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 9회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "정상상태 보상으로\n설계 비교", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.8,
       "수리 인력을 한 명에서 두 명으로 늘리면 가용도는 얼마나 좋아질까?\n같은 모델에서 토큰 하나만 바꿔 두 설계를 비교합니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "9회차. 8회차까지 '모델이 무엇을 말하는가'를 읽었다면, 오늘은 '어떤 설계가 나은가'를 고릅니다. 표지 그림=오늘 비교 모델(인력 2).")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 48장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“수리 인력을 한 명 더 두면,\n가용도는 얼마나 좋아질까?\n그 돈을 들일 만한가?”",
       size=26, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 3.9, 6.9, 2.4, [
        ("오늘의 산출물 ①", "비교 모델 두 벌 — 인력 1명(shared2_r1) vs 2명(shared2_r2), 차이는 토큰 하나"),
        ("오늘의 산출물 ②", "손계산 — M/M/2//2 정상분포 π = (0.826446, 0.165289, 0.008264)"),
        ("오늘의 산출물 ③", "실행 대조와 개선량 표 — 가용도·평균 작동 대수·전원고장 확률"),
    ], size=15.5, gap=12)
    _shared_net(s, 8.15, 2.05, sc=0.68, up=2, repairmen=2)
    tx(s, 8.15, 5.65, 4.55, 0.3, "오늘 완성할 비교 모델(인력 2명)", size=12, color=MUTED,
       align=PP_ALIGN.CENTER)
    note(s, "'얼마나'가 핵심. 방향(좋아진다)이 아니라 크기(+0.008)를 숫자로 답하는 것이 오늘의 목표.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("설계 질문 정식화", "'X를 바꾸면 Y는 얼마나' 형태의 질문을 모델 실험으로 바꾼다"),
        ("통제된 비교 설계", "바꾸는 것 하나(인력 토큰), 고정하는 것 나머지 전부를 명시한다"),
        ("M/M/r//N 손계산", "상세평형으로 π 비율을 구해 인력 1·2의 지표를 미리 계산한다"),
        ("Mercury 실행·대조", "Place Properties의 토큰 하나를 고쳐 재실행하고 기준값과 대조한다"),
        ("개선량 해석", "가용도 +0.008129의 크기를 단위·목표 기준으로 판정한다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 '비교 실험 보고서'(변경 항목·고정 항목·개선량·판정)는 오늘 산출물이 그대로 기초가 됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 5의 '판정'이 새로움 — 숫자를 내는 것에서 그 숫자로 결정을 내리는 것으로. 17·18회차 종합의 기초.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "4·7·8회차에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("앞 회차에서 가져온 것", PRIMARY, TINT, [
            ("공유 수리 모델", "4회차 — Up·Down·Repairman, InfiniteServer"),
            ("정상상태 해석", "7회차 — πQ=0, Stationary Analysis"),
            ("보상 지표", "8회차 — P{#Up>0}, E{#Up}을 metric으로 정의"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("설계 질문", "파라미터 변경의 효과를 묻는 질문 형식 — 6장"),
            ("비교 실험 설계", "한 항목만 바꾸는 통제된 비교 — 7장"),
            ("M/M/r//N 읽는 법", "큐잉 표기로 오늘 모델의 이름 붙이기 — 13장"),
            ("Experiment 기능", "파라미터 스윕을 한 번에 — 37–39장 시연"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("시뮬레이션·신뢰구간", "12–13회차"),
            ("과도해석", "10회차 — 오늘은 정상상태만"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=13, gap=10, dot=c)
    note(s, "모델·해석·지표가 전부 앞 회차 자산. 오늘의 새움은 '비교'라는 방법론뿐이라는 점을 먼저 안심시키기.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델 미리 보기", "4회차 모델에 토큰 하나를 더 얹은 모습")
    chip(s, 0.55, 1.62, "모식도")
    _shared_net(s, 0.8, 2.15, sc=0.78, up=2, repairmen=2)
    tx(s, 0.8, 5.6, 4.6, 0.55,
       "Repairman에 점 2개 — 두 건을 동시에 수리할 수 있는 설계입니다.",
       size=13, color=MUTED, leading=1.25)
    rows = [
        ["구성요소", "이름", "값/의미", "개수"],
        ["place", "Up / Down / Repairman", "작동 / 고장·수리 중 / 대기 인력", "3"],
        ["timed transition", "Fail / Repair", "평균 100h / 10h (InfiniteServer)", "2"],
        ["arc", "place↔전이 연결", "왕복 포함 6개, multiplicity 1", "6"],
        ["초기 marking", "(2, 0, 2)", "장비 2대 작동, 인력 2명 대기", "토큰 4"],
    ]
    tbl(s, 5.85, 1.95, 7.0, rows, col_w=[1.9,2.8,3.3,0.8], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 5.85, 5.0, 6.9, 0.85,
       "구조는 4회차와 완전히 같습니다. 바뀌는 것은 Repairman의 초기 토큰뿐 —\n인력 1명 모델과 나란히 비교하는 모습은 21장에서 봅니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "'완성'이란 새 그림이 아니라 기존 그림의 한 숫자. 설계 비교의 재료는 이미 갖춰져 있음을 보여주는 장.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "설계 질문의 형태", "오늘부터 모델을 '읽는' 것이 아니라 '고르는' 것을 합니다")
    def_card(s, 0.55, 1.75, 6.3, 2.6, "설계 질문 (design question)",
             "모델의 파라미터 하나를 바꾸면 지표가 얼마나 움직이는지 묻는 질문입니다.\n"
             "“인력을 한 명 더 두면(X+1) 가용도는(Y) 얼마나(ΔY)?” — 답은 반드시 숫자 차이로 줍니다.",
             formula="X를 ΔX만큼 바꾸면 → Y는 얼마나?")
    rows = [
        ["구분", "상태 질문 (1–8회차)", "설계 질문 (오늘부터)"],
        ["묻는 것", "이 모델은 무엇을 말하는가", "무엇을 바꾸면 얼마나 좋아지는가"],
        ["필요한 것", "모델 한 벌 + 해석", "모델 두 벌 + 같은 지표 + 비교"],
        ["답의 형태", "확률·기대값 하나", "개선량 Δ (단위와 함께)"],
        ["예", "P{#Up>0} = 0.983607", "+0.008129 (98.36% → 99.17%)"],
    ]
    tbl(s, 7.15, 1.95, 5.75, rows, col_w=[1.15,2.3,2.4], size=11.5, row_h=0.6, bold_col0=True)
    rect(s, 0.55, 5.1, 12.25, 1.25, fill=ATINT, round_=0.05)
    tx(s, 0.85, 5.3, 11.7, 0.9,
       "왜 중요한가 — 실무의 질문은 대부분 설계 질문입니다. “인력을 더 고용할까?”, “예비 부품을 몇 개 둘까?”\n"
       "이런 질문에 답하려면 모델 두 벌을 같은 조건에서 돌리고 차이를 읽어야 합니다. 그 절차를 오늘 통째로 배웁니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "17·18회차 종합 예제는 오늘의 비교 절차를 처음부터 스스로 반복하는 것으로 구성됩니다")
    note(s, "개선량 Δ에 단위·기준(무엇 대비)이 붙어야 답이 되다는 점 강조. '좋아진다'는 답이 아님.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "비교 실험 설계", "바꾸는 것 하나, 고정하는 것 나머지 전부")
    rect(s, 0.55, 1.8, 3.6, 2.9, fill=GTINT, round_=0.06)
    tx(s, 0.8, 2.02, 3.1, 0.4, "바꾸는 것 (1개)", size=15, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 0.8, 2.5, 3.15, 2.0,
       "Repairman 초기 토큰\n\n1 → 2\n\n(수리 인력 1명 → 2명)",
       size=14.5, color=TEXT, leading=1.4)
    rows = [
        ["고정하는 것", "값"],
        ["장비 수 (Up 초기 토큰)", "2"],
        ["고장 지연 Fail delay", "100 h  (λ = 0.01/h)"],
        ["수리 지연 Repair delay", "10 h  (μ = 0.1/h)"],
        ["Server Type (양쪽 전이)", "InfiniteServer (4회차와 동일)"],
        ["지표 5종", "P{#Up>0}, E{#Up}, π₂, π₁, π₀"],
        ["해석 방법", "stationary, direct (7–8회차와 동일)"],
    ]
    tbl(s, 4.5, 1.95, 8.3, rows, col_w=[3.3,3.5], size=12, row_h=0.44, bold_col0=True)
    tx(s, 0.55, 5.3, 12.2, 0.5,
       "이것이 '통제된 비교' — 차이가 나면 그 원인은 반드시 바꾼 그 하나입니다.",
       size=14.5, bold=True, color=INK)
    tx(s, 0.55, 5.8, 12.2, 0.75,
       "두 모델은 파일 두 벌로 준비합니다 — GUI에서는 Repairman의 Marking만 고쳐 다른 이름으로 저장(22장),\n"
       "CLI에서는 .mry의 한 줄만 다른 두 파일(26–27장). 결과는 같은 표 형식으로 나란히 놓습니다(31–32장).",
       size=13, color=MUTED, leading=1.3)
    note(s, "고정 목록을 명시하지 않은 비교는 '무엇 때문에 좋아졌는지'를 말할 수 없음. 과제 보고서 양식의 뼈대.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "두 건 동시 수리 — μ 에서 2μ 로", "인력 2명이 의미를 갖는 순간은 단 하나입니다")
    chip(s, 0.55, 1.62, "모식도")
    tx(s, 0.55, 2.1, 6.2, 0.8,
       "Repair의 총 완료율은 고장 건수와 인력 수 중 작은 쪽으로 정해집니다.\n"
       "두 대가 동시에 고장 난 상태(#Up=0)에서만 인력 수가 수리 속도를 올립니다.",
       size=13.5, color=TEXT, leading=1.35)
    rows = [
        ["상태 (#Up, #Down)", "총 수리율 = min(#Down, r)·μ", "인력 1 (r=1)", "인력 2 (r=2)"],
        ["(2, 0) — 고장 없음", "0", "0", "0"],
        ["(1, 1) — 고장 1건", "min(1, r)·0.1", "0.1 /h", "0.1 /h  (동일)"],
        ["(0, 2) — 고장 2건", "min(2, r)·0.1", "0.1 /h  (한 건씩)", "0.2 /h  (동시 수리)"],
    ]
    tbl(s, 0.55, 3.2, 7.6, rows, col_w=[2.3,2.3,1.5,1.7], size=11.5, row_h=0.52, bold_col0=True)
    rect(s, 8.5, 2.1, 4.3, 2.9, fill=ATINT, round_=0.06)
    tx(s, 8.75, 2.32, 3.8, 0.4, "InfiniteServer의 역할 (4회차 회수)", size=13, bold=True, color=AMBER)
    tx(s, 8.75, 2.78, 3.85, 2.1,
       "Repair는 inputs=[Down, Repairman]에\nInfiniteServer — 활성도\nmin(#Down, #Repairman)만큼\n동시에 진행됩니다.\n\n인력 토큰이 2개면 두 건이\n정말 동시에 수리됩니다.",
       size=12, color=TEXT, leading=1.35)
    footer(s, "“두 대가 모두 고장 났을 때 총 수리 완료율이 μ에서 2μ로 바뀐다” — 계획서 9회차 검산 문장 그대로입니다")
    note(s, "min(#Down, r)이 오늘 손계산·예측(41장) 전체의 열쇠. 상태 (1,1)에선 차이가 없음을 먼저 못박아 두기.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "한계 효과 — 개선은 있지만 작습니다", "숫자의 크기를 먼저 감으로 잡아 둡니다")
    stats = [
        ("가용도", "0.983607 → 0.991736", "+0.008129 (+0.81%p)", PRIMARY),
        ("평균 작동 대수", "1.803279 → 1.818182", "+0.014903대", ACCENT),
        ("전원고장 확률", "0.016393 → 0.008264", "반감 (0.504배)", AMBER),
    ]
    for i, (t, v, d, c) in enumerate(stats):
        y = 1.8 + i*1.28
        rect(s, 0.55, y, 7.9, 1.12, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        tx(s, 0.85, y+0.14, 2.4, 0.35, t, size=13.5, bold=True, color=MUTED)
        tx(s, 0.85, y+0.5, 3.6, 0.45, v, size=16, bold=True, color=c, font=F)
        tx(s, 4.6, y+0.38, 3.6, 0.55, d, size=14.5, bold=True, color=c)
    rect(s, 8.75, 1.8, 4.05, 3.7, fill=GTINT, round_=0.06)
    tx(s, 9.0, 2.02, 3.55, 0.4, "왜 '두 배'가 아닌가", size=14.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 9.0, 2.5, 3.6, 2.8,
       "인력 1명으로도 가용도가\n이미 98.4%입니다.\n\n개선 여지는 전원고장 상태\n(확률 1.6%)뿐 — 인력 2명은\n그 상태의 체류를 줄이는\n것만 가능합니다.\n\n그래서 개선량은 0.008,\n즉 0.8%포인트에 그칩니다.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.75, 12.2, 0.9,
       "이 세 숫자는 아직 '미리보기'입니다 — 손계산(14–17장)으로 유도하고 실행(31–33장)으로 확인합니다.\n"
       "지금 기억할 것 한 가지: 인력을 두 배로 늘려도 가용도는 두 배가 되지 않습니다.",
       size=13.5, color=MUTED, leading=1.35)
    note(s, "'한계 효과' 감각이 오늘의 숨은 목표. 값의 출처는 뒤에서 유도하므로 여기선 크기 감상만.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "예측 문제 — 인력을 두 명으로", "Mercury를 고치기 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. 인력 1명의 가용도는 0.983607입니다(4·8회차 실측).\n인력을 2명으로 늘리면 가용도는 얼마가 될까요?",
       size=20, bold=True, color=INK, leading=1.3)
    opts = [
        ("① 소폭 상승", "≈ 0.985 안팎 — 전원고장이 워낙 드물어 티가 안 남"),
        ("② 0.99 돌파", "≈ 0.992 — 전원고장이 반쯤 사라지는 효과"),
        ("③ 큰 폭 상승", "≈ 0.996 이상 — 인력이 두 배면 거의 완벽해짐"),
    ]
    for i, (t, d) in enumerate(opts):
        x = 0.55 + i*4.15
        rect(s, x, 3.9, 3.9, 1.3, fill=WHITE, line=LINE, lw=1.2, round_=0.06)
        tx(s, x+0.22, 4.08, 3.5, 0.4, t, size=14.5, bold=True, color=PRIMARY)
        tx(s, x+0.22, 4.5, 3.55, 0.6, d, size=11.5, color=MUTED, leading=1.2)
    tx(s, 0.55, 5.6, 12.2, 0.9,
       "힌트 — 개선이 일어나는 곳은 상태 #Up=0(확률 0.016393)뿐입니다(8장). 그 상태가 줄어들 수 있는 한계를 생각해 보세요.\n"
       "예측을 적어두고 14–15장 손계산, 32–33장 실행값과 차례로 대조합니다.",
       size=13.5, color=TEXT, leading=1.35)
    note(s, "정답 ② 0.991736. 학생 손짓 확인 후 진행 — 손계산에서 정확히 유도하므로 여기선 방향만.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 시스템 정의", "장비 두 대와 수리 인력 r명 — 4회차 설정 그대로")
    rect(s, 0.55, 1.8, 4.3, 3.3, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "시스템", size=15, bold=True, color=PRIMARY)
    rect(s, 1.5, 2.6, 2.4, 1.1, fill=WHITE, line=PRIMARY, lw=1.5)
    tx(s, 1.5, 2.85, 2.4, 0.5, "장비 2대 +\n수리 인력 r명", size=14, bold=True, color=INK,
       align=PP_ALIGN.CENTER, leading=1.2)
    tx(s, 0.85, 3.9, 3.7, 1.1,
       "두 장비는 같은 종류, 고장은 각각 독립적으로\n평균 100h마다 발생합니다.\n인력 r명은 고장 건이 생기면 즉시 투입되고,\n한 명이 맡을 수 있는 수리는 한 건뿐입니다.",
       size=12, color=MUTED, leading=1.3)
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["파라미터", "장비 수 N", "동시 운영 대수", "2"],
        ["파라미터", "인력 수 r", "동시 수리 가능 건수", "1 또는 2 (오늘 비교)"],
        ["전이율", "λ (고장)", "작동 장비 1대당 고장률", "0.01 /h (delay 100)"],
        ["전이율", "μ (수리)", "인력 1명·1건당 수리율", "0.1 /h (delay 10)"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[1.3,1.5,2.9,2.1], size=12.5, row_h=0.52, bold_col0=True)
    tx(s, 5.3, 4.85, 7.4, 0.9,
       "4회차와 같은 시스템입니다 — 오늘은 r을 1과 2로 놓고 두 번 돌려 비교합니다.\n"
       "지표는 8회차의 것을 그대로 씁니다: P{#Up>0}(가용도), E{#Up}(평균 작동 대수), π₂·π₁·π₀.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "이 표가 곧 비교 실험의 명세입니다. 25장 입력 표와 31–32장 결과 표가 이 형식을 유지합니다")
    note(s, "r이 '파라미터'로 승격 — 4회차에선 고정값이었던 인력 수가 오늘 실험 변수.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "세 상태와 흐름", "#Up = 2, 1, 0 — 인력 2명의 전이율")
    chip(s, 0.55, 1.62, "모식도")
    ctmc_chain(s, 0.7, 2.15, 6.0, 2.9,
               states=[("#Up=2", 0.10, 0.5, False, True),
                       ("#Up=1", 0.50, 0.5, False, False),
                       ("#Up=0", 0.90, 0.5, False, False)],
               arcs=[("#Up=2", "#Up=1", "2λ = 0.02", 0.30),
                     ("#Up=1", "#Up=2", "μ = 0.1", -0.30),
                     ("#Up=1", "#Up=0", "λ = 0.01", 0.30),
                     ("#Up=0", "#Up=1", "2μ = 0.2", -0.30)], d=0.78, size=12)
    tx(s, 0.7, 4.75, 6.0, 0.4, "인력 2명(r=2)의 CTMC — 출발 marking #Up=2",
       size=12.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    rows = [
        ["전이", "뜻", "율", "인력 1과 다른 점"],
        ["2 → 1", "한 대 고장", "2λ = 0.02", "없음"],
        ["1 → 2", "수리 완료", "μ = 0.1", "없음"],
        ["1 → 0", "남은 한 대도 고장", "λ = 0.01", "없음"],
        ["0 → 1", "수리 완료", "2μ = 0.2", "인력 1은 μ = 0.1 (유일한 차이)"],
    ]
    tbl(s, 7.1, 2.1, 5.75, rows, col_w=[0.9,1.8,1.4,2.6], size=11.5, row_h=0.52, bold_col0=True)
    tx(s, 7.1, 4.9, 5.75, 0.8,
       "네 개 화살표 중 0→1 하나만 인력 수에 따라 바뀝니다.\n"
       "그 한 화살표(0.1 → 0.2)가 π 분포 전체를 움직입니다.",
       size=13, color=TEXT, leading=1.3)
    footer(s, "7회차 CTMC 관점의 재방문 — 상태는 marking 수준에서 3개(#Up=2,1,0)")
    note(s, "상태 그래프에서 '차이의 위치'를 눈으로 못박는 장. 13장 표, 14장 손계산이 이 그림의 숫자화.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "수리율 검산 — 모델의 이름 붙이기", "M/M/1//2 와 M/M/2//2")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "인력 1 (r=1)", "인력 2 (r=2)"],
        ["고장 장비 1건일 때 수리율", "1·μ = 0.1 /h", "1·μ = 0.1 /h"],
        ["고장 장비 2건일 때 수리율", "1·μ = 0.1 /h", "2·μ = 0.2 /h"],
        ["동시 수리 가능 건수", "1건", "2건"],
        ["큐잉 이름", "M/M/1//2", "M/M/2//2"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[3.1,2.1,2.1], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.15, 2.0, 4.65, 2.75, fill=ATINT, round_=0.05)
    tx(s, 8.4, 2.22, 4.15, 0.4, "M/M/r//N 읽는 법", size=13.5, bold=True, color=AMBER)
    tx(s, 8.4, 2.68, 4.2, 1.95,
       "M — 고장 도착이 지수(마르코프)\nM — 수리 시간이 지수\nr — 인력(서버) 수\nN — 장비(용량) 수\n\n오늘: 장비 2대(N=2), 인력 r=1 또는 2.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.05, 7.3, 1.3,
       "검산 — Repair의 활성도는 min(#Down, r)입니다(8장). 인력 1은 두 건이 나열(0.1), 인력 2는 병렬(0.2).\n"
       "6회차에서 배운 birth-death의 상태별 전이율 표와 정확히 같은 구조 — 그래서 정상분포 π를 손으로 구할 수 있습니다(다음 장).",
       size=13, color=TEXT, leading=1.35)
    footer(s, "큐잉 표기는 읽는 법만 — 대기열 모델링은 15회차에 정식으로 다룹니다")
    note(s, "M/M/r//N 이름은 '우리가 이미 만든 PN이 표준 큐잉 모델과 같다'는 확인용. 유도에 필요한 것은 아님.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "손계산 ① — π 비율 (인력 2)", "상세평형 두 번이면 비율이 나옵니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 6.0, [
        ("컷 1↔2 상세평형", "π₂·(2λ) = π₁·(μ)\nπ₂·0.02 = π₁·0.1  →  π₁ = 0.2·π₂"),
        ("컷 0↔1 상세평형", "π₀·(2μ) = π₁·(λ)\nπ₀·0.2 = π₁·0.01  →  π₁ = 20·π₀"),
        ("비율로 정리", "π₂ : π₁ : π₀ = 1 : 0.2 : 0.01\n(π₂ = 1 기준)"),
        ("정규화 상수", "1 + 0.2 + 0.01 = 1.21\n전체를 1.21로 나눕니다"),
    ], gap=1.05)
    rect(s, 6.9, 2.15, 5.95, 2.0, fill=GTINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "상세평형(detailed balance) 회수", size=14, bold=True,
       color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.2, 2.85, 5.4, 1.15,
       "7회차에 쓴 것과 같은 도구 — 컷 하나를 가로지르는 양방향 흐름이 같다고 씁니다.\n"
       "birth-death 구조(오늘 CTMC)에서는 컷 2개로 비율이 전부 나옵니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 6.9, 4.35, 5.95, 1.45, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.2, 4.55, 5.4, 1.1,
       "숫자 감상 — 상태 #Up=1은 #Up=2의 0.2배, #Up=0은 0.01배.\n"
       "전원고장(#Up=0)은 정말 드문 사건이라는 뜻입니다. 인력 2가 이 0.01을 더 작게 만듭니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "0.02 = 2λ(작동 2대), 0.1 = μ(고장 1건·인력 충분), 0.2 = 2μ(고장 2건·인력 2) — 12장 그림의 숫자")
    note(s, "π₂ 기준 비율로 쓰는 것이 실수를 줄임. 다음 장에서 1.21로 나눠 확률을 완성.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "손계산 ② — π 와 두 지표 (인력 2)", "기준값: avail 0.991736 · E{#Up} 1.818182")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 6.0, [
        ("π 확정", "π₂ = 1/1.21 = 0.826446\nπ₁ = 0.2/1.21 = 0.165289\nπ₀ = 0.01/1.21 = 0.008264"),
        ("가용도 (8회차 보상)", "P{#Up>0} = 1 − π₀\n= 1 − 0.008264 = 0.991736"),
        ("평균 작동 대수", "E{#Up} = 2·π₂ + 1·π₁\n= 1.652893 + 0.165289 = 1.818182"),
        ("검산", "π₂+π₁+π₀ = 1.21/1.21 = 1  o\nE{#Up} ≤ 2 (장비 수)  o"),
    ], gap=1.05)
    stat(s, 7.05, 2.3, 5.8, "0.991736", "인력 2의 가용도 — 10장 예측 ②의 정체 ( = 120/121 )",
         color=ACCENT, size=34, lsize=13)
    rect(s, 7.05, 3.85, 5.8, 1.9, fill=ATINT, round_=0.05)
    tx(s, 7.3, 4.07, 5.3, 0.4, "분수로 보면", size=13.5, bold=True, color=AMBER)
    tx(s, 7.3, 4.52, 5.35, 1.1,
       "π₂ = 100/121, π₁ = 20/121, π₀ = 1/121 — 비율 1:0.2:0.01의 정체는 100:20:1.\n"
       "avail = 120/121 = 0.991736, E{#Up} = 220/121 = 1.818182.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 6.25, 12.2, 0.5,
       "이 값들이 오늘의 해석 기준값입니다 — 32장 실행값과 33장 대조표에서 그대로 씁니다.",
       size=13.5, bold=True, color=INK)
    note(s, "1/121=0.0082645 확인. 분수꼴(100:20:1)이 암기에 좋음 — 17장 개선량, 41장 예측 회수에서 재등장.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "인력 1 결과와 나란히", "4·8회차 데이터 재인용 — 비율 (1 : 0.2 : 0.02)/1.22")
    chip(s, 0.55, 1.62, "실행값")
    steps_calc(s, 0.55, 2.15, 6.0, [
        ("인력 1의 컷 0↔1", "π₀·(1μ) = π₁·(λ)\nπ₀·0.1 = π₁·0.01  →  π₁ = 10·π₀"),
        ("비율", "π₂ : π₁ : π₀ = 1 : 0.2 : 0.02\n정규화 합 1.22"),
        ("π 확정", "π₂ = 0.819672, π₁ = 0.163934\nπ₀ = 0.016393"),
        ("지표", "avail = 1−π₀ = 0.983607\nE{#Up} = 2π₂+π₁ = 1.803279"),
    ], gap=1.05)
    rows = [
        ["항목", "인력 1 (M/M/1//2)", "인력 2 (M/M/2//2)"],
        ["π 비율 기준", "1 : 0.2 : 0.02 (합 1.22)", "1 : 0.2 : 0.01 (합 1.21)"],
        ["π₂ / π₁ / π₀", "0.819672 / 0.163934 / 0.016393", "0.826446 / 0.165289 / 0.008264"],
        ["가용도 P{#Up>0}", "0.983607", "0.991736"],
        ["평균 작동 E{#Up}", "1.803279", "1.818182"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[1.9,2.0,2.0], size=11.5, row_h=0.56, bold_col0=True)
    tx(s, 6.9, 5.05, 5.95, 1.0,
       "인력 1 값은 4·8회차 실행 결과와 같습니다(동일 모델).\n"
       "비율 표에서 달라진 것은 π₀ 항(0.02 → 0.01) 하나 — 12장 '유일한 차이' 화살표의 결과입니다.",
       size=12.5, color=TEXT, leading=1.3)
    footer(s, "인력 1 실측(4·8회차): P{#Up>0}=0.9836065496881906, E{#Up}=1.8032786744283493 — 오늘 31장에서 재실행해 재확인")
    note(s, "왼쪽 유도는 8회차에서 이미 해 본 계산의 재활용. 새로운 것은 오른쪽 열과 그 차이뿐.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "개선량 손계산", "예측의 답을 종이 위에서 먼저 확정합니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 6.6, [
        ("가용도 개선", "0.991736 − 0.983607\n= +0.008129  (+0.81%p)"),
        ("평균 작동 대수", "1.818182 − 1.803279\n= +0.014903대"),
        ("전원고장 확률", "0.016393 → 0.008264\n0.008264/0.016393 = 0.504 (반감)"),
        ("개선의 출처", "π₀ = 1/61 → 1/121\n61/121 = 0.504 — 정확히 이 비율"),
    ], gap=1.05)
    rect(s, 7.5, 2.15, 5.3, 2.1, fill=GTINT, round_=0.06)
    tx(s, 7.75, 2.38, 4.8, 0.4, "10장 예측 회수", size=14, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.75, 2.85, 4.85, 1.25,
       "정답은 ② — 0.991736로 0.99를 돌파.\n"
       "하지만 개선량은 +0.008, 즉 0.8%포인트.\n"
       "'돌파'와 '큰 개선'은 다른 이야기입니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 7.5, 4.45, 5.3, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.75, 4.65, 4.85, 1.15,
       "왜 π₀는 정확히 '반감'에 가까운가 — π₀는 각각 1/61, 1/121.\n"
       "인력 2는 전원고장 상태의 탈출을 두 배(2μ)로 만들어\n체류 비중을 61/121배로 줄입니다.",
       size=12, color=TEXT, leading=1.3)
    tx(s, 0.55, 6.4, 12.2, 0.5,
       "이 개선량 표는 34장에서 실행값 기반으로 다시 등장합니다 — 손계산과 실행이 같은 표를 공유합니다.",
       size=13, color=MUTED)
    note(s, "π₀의 분수꼴(1/61, 1/121)이 반감의 정체. 'directly'가 아닌 0.504 — 정확히 말하면 61/121배.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "보존·검산", "구조 보존과 확률 합 — 두 모델 모두 성립")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["불변량", "식", "인력 1", "인력 2"],
        ["장비 수 보존", "#Up + #Down = 2 (모든 발화)", "성립", "성립"],
        ["인력 수 보존", "#Repairman = r (빌려 쓰고 바로 반환)", "성립 (1)", "성립 (2)"],
        ["확률 합", "π₂ + π₁ + π₀ = 1", "1.22/1.22 o", "1.21/1.21 o"],
        ["기대값 상한", "E{#Up} ≤ 2 (장비 수)", "1.803 o", "1.818 o"],
    ]
    tbl(s, 0.55, 2.0, 7.5, rows, col_w=[1.9,3.1,1.2,1.3], size=11.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.75, 7.4, 1.8, [
        ("5회차 불변량 회수", "P-invariant 관점에서도 #Up+#Down=2, #Repairman=r — 행렬 증명은 5회차"),
        ("확률 버전 보존", "세 상태 확률의 합이 1 — 수치해석 π에서도 소수 6자리까지 확인됩니다"),
    ], size=13, gap=10)
    rect(s, 8.35, 2.0, 4.45, 2.75, fill=TINT, round_=0.05)
    tx(s, 8.6, 2.22, 3.95, 0.4, "E{#Up} 두 가지 검산", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.6, 2.68, 4.0, 1.9,
       "① 보상 합: 2·π₂ + 1·π₁ + 0·π₀\n    인력 2: 2(0.826446)+0.165289\n    = 1.818182  o\n\n② 보폭 검산: E{#Up} = 2 − E{#Down}\n    = 2 − (π₁+2π₀)도 같은 값",
       size=12, color=TEXT, leading=1.35)
    note(s, "검산 습관의 정리 장. E{#Down}=π₁+2π₀=0.181818이므로 E{#Up}=2−0.181818=1.818182.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 체크리스트", "Mercury를 켜기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "활성도", "총 율 (r=1)", "총 율 (r=2)"],
        ["Fail", "min(#Up, 2)", "2λ = 0.02", "2λ = 0.02 (동일)"],
        ["Repair", "min(#Down, r)", "0.1 / 0.1 (1건/2건)", "0.1 / 0.2 (1건/2건)"],
    ]
    tbl(s, 0.55, 2.0, 6.7, rows, col_w=[1.0,1.7,1.9,2.1], size=12, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 3.85, 6.6, 2.4, [
        ("비교 설계 점검", "바꾼 것 = Repairman 토큰 1→2, 고정 목록 7장 표와 일치"),
        ("기준값 확보", "avail 0.991736 / E{#Up} 1.818182 / π = (0.826446, 0.165289, 0.008264)"),
        ("개선량 예약", "+0.008129 · +0.014903 · π₀ 반감(0.504배) — 34장 대조용"),
        ("준비 완료", "Mercury에서 고칠 곳은 한 군데뿐 (22장)"),
    ], size=13, gap=9)
    rect(s, 7.5, 2.0, 5.3, 3.1, fill=GTINT, round_=0.05)
    tx(s, 7.75, 2.25, 4.8, 0.4, "체크리스트 요약", size=13.5, bold=True, color=RGBColor(0x14,0x6A,0x3A))
    tx(s, 7.75, 2.72, 4.85, 2.2,
       "[v] 설계 질문·비교 설계 확정\n[v] 상태별 수리율 표 확인 (13장)\n[v] π 비율·지표 유도 (14–15장)\n[v] 인력 1 결과와 대비 (16장)\n[v] 개선량·보존 검산 (17–18장)\n[v] 예측 답 적어 둠 (10장)",
       size=12.5, color=TEXT, font=F, leading=1.5)
    note(s, "여기까지 약 50분. 이후 절반은 조작(짧음)·실행·비교·해석.")

# ---------- D. 설계 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "오늘의 조작은 4분 컷 — 고칠 곳이 한 곳뿐입니다")
    steps = [("모델 열기", "4회차 shared2.xml\n(또는 r1 .mry)", 21),
             ("토큰 변경", "Place Properties\nRepairman 1 → 2", 22),
             ("다른 이름 저장", "shared2_r2.xml\n(.mry도 한 줄)", 27),
             ("Stationary 실행", "direct, Run\n결과 읽기", 28)]
    for i, (t, d, page) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.9, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.1, 2.7, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.7, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
        if i < 3:
            arrow(s, x+2.92, 3.25, x+3.14, 3.25, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.6, 12.2, 0.4,
       "1–8회차에서 모든 조작을 배웠습니다 — 오늘은 Place Properties의 숫자 하나만 바꿉니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.15, 12.2, 0.9,
       "그 대신 실행이 두 벌(r1, r2), 결과 읽기가 두 표, 비교·해석이 세 장(34–35장)으로 늘었습니다.\n"
       "조작이 짧고 해석이 길어지는 것이 설계 비교 회차의 특징입니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "왼쪽 번호 = 이 덱의 해당 슬라이드. GUI 절차 4단계를 칠판에 적어 두고 진행.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "두 net을 나란히", "다른 것은 Repairman의 점 개수뿐입니다")
    chip(s, 0.55, 1.62, "모식도")
    _shared_net(s, 0.7, 2.05, sc=0.72, up=2, repairmen=1)
    tx(s, 0.7, 5.35, 4.25, 0.55, "모델 r1 — 인력 1명\nshared2_r1 · M/M/1//2", size=13, bold=True,
       color=PRIMARY, align=PP_ALIGN.CENTER, leading=1.25)
    _shared_net(s, 5.5, 2.05, sc=0.72, up=2, repairmen=2)
    tx(s, 5.5, 5.35, 4.25, 0.55, "모델 r2 — 인력 2명\nshared2_r2 · M/M/2//2", size=13, bold=True,
       color=PRIMARY, align=PP_ALIGN.CENTER, leading=1.25)
    rect(s, 10.3, 2.05, 2.5, 3.3, fill=ATINT, round_=0.06)
    tx(s, 10.52, 2.27, 2.1, 0.4, "읽는 법", size=13.5, bold=True, color=AMBER)
    tx(s, 10.52, 2.7, 2.15, 2.5,
       "Repairman 원 안의\n점 — r1은 1개,\nr2는 2개.\n\n나머지 구조·토큰·\ndelay·지표는\n모두 동일합니다.",
       size=12, color=TEXT, leading=1.4)
    tx(s, 0.55, 6.05, 12.2, 0.6,
       "장비 토큰(Up+Down=2)과 인력 토큰(#Repairman=r)은 두 모델 모든 marking에서 보존됩니다(18장).",
       size=13, color=MUTED)
    note(s, "'토큰 2는 점 2개' — Mercury도 같은 방식으로 그립니다(22장 화면에서 확인).")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "Place Properties — 토큰 수 변경", "오늘의 조작 전부: Marking 1 → 2")
    chip(s, 0.55, 1.62, "화면")
    px, py, iw, ih = img_h(s, f"{FIG}/fig49_place_props.png", 0.7, 2.0, 4.9, 3.3)
    tx(s, 0.7, 5.45, 4.9, 0.3, "Properties of Places (공식 매뉴얼 Figure 49)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["항목", "내용"],
        ["어디를", "Repairman place 더블클릭 (또는 우클릭 → Properties)"],
        ["무엇을", "Name = Repairman 그대로, Marking = 1 → 2"],
        ["무슨 뜻", "수리 인력 2명 — 두 건을 동시에 수리할 수 있습니다"],
        ["어디서 확인", "원 안에 점 2개로 렌더링, 구성요소 목록의 marking 표시"],
    ]
    tbl(s, 6.0, 2.0, 6.85, rows, col_w=[1.5,5.3], size=12, row_h=0.62, bold_col0=True)
    rect(s, 6.0, 5.35, 6.85, 1.05, fill=GTINT, round_=0.05)
    tx(s, 6.25, 5.55, 6.4, 0.7,
       "실수 방지 — 바꾸는 것은 Repairman의 Marking 하나입니다. Up(tokens=2)을 건드리면\n장비 수가 바뀌어 비교 자체가 무효가 됩니다(7장 고정 목록 위반).",
       size=12.5, color=TEXT, leading=1.3)
    note(s, "1회차 33장과 같은 창 — 값만 다르다는 점을 강조하며 30초 실습.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "InfiniteServer 회수 — 왜 동시 수리가 되는가", "4회차에 심어 둔 설정이 오늘 발동합니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["항목", "값 (4회차와 동일)", "오늘의 의미"],
        ["Fail Server Type", "InfiniteServer", "작동 2대가 동시에 고장 진행 — 총 고장률 2λ"],
        ["Repair Server Type", "InfiniteServer", "활성도 min(#Down, #Repairman)만큼 동시 수리"],
        ["Repair inputs", "[Down, Repairman]", "인력 토큰이 활성도의 상한 — r=2이면 2건 병렬"],
        ["Priority", "1 (기본)", "양쪽 모두 timed — 우선순위 무관"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.9,2.5,3.2], size=11.5, row_h=0.6, bold_col0=True)
    rect(s, 8.45, 2.0, 4.35, 3.0, fill=ATINT, round_=0.05)
    tx(s, 8.7, 2.22, 3.85, 0.4, "만약 SSS 였다면?", size=13.5, bold=True, color=AMBER)
    tx(s, 8.7, 2.68, 3.9, 2.2,
       "SSS(단일 서버)는 한 번에\n한 건만 진행합니다.\n\n인력을 2명으로 늘려도\nRepair가 한 건씩만 처리하면\n총 수리율은 μ 그대로 —\n인력 2 모델이 인력 1과\n같은 결과를 냈을 것입니다.",
       size=12, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.3, 12.2, 0.9,
       "정리 — 동시 수리라는 '물리'를 표현한 것은 4회차의 arc(inputs=[Down,Repairman])와 InfiniteServer 조합이고,\n"
       "오늘은 거기에 인력 토큰 2개를 넣어 설계를 바꾼 것입니다. 모델 구조가 곧 설계 공간입니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "Server Type 입력 위치: Timed Transition Properties (1회차 Figure 44) — 오늘은 값을 바꾸지 않습니다")
    note(s, "'설계를 바꾼다 = 모델의 어디를 고친다'의 대응표. SSS 반례는 개념 확인용 질문으로도 좋음.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "Token Game 확인 — 순서는 같습니다", "차이는 순서가 아니라 시간(속도)에 있습니다")
    chip(s, 0.55, 1.62, "모식도")
    for i, (r, cap) in enumerate([(1, "r1 — 인력 1"), (2, "r2 — 인력 2")]):
        _shared_net(s, 0.7 + i*3.6, 2.15, sc=0.52, up=0, repairmen=r)
        tx(s, 0.7 + i*3.6, 4.35, 3.1, 0.3, cap + " · 전원고장 marking (0, 2, r)",
           size=11.5, bold=True, color=PRIMARY, align=PP_ALIGN.CENTER)
    rows = [
        ["전이", "활성 조건", "(2,0,r)", "(1,1,r)", "(0,2,r)"],
        ["Fail", "#Up ≥ 1", "활성(×2)", "활성", "비활성"],
        ["Repair", "#Down ≥ 1 그리고 #Repairman ≥ 1", "비활성", "활성", "활성"],
    ]
    tbl(s, 7.55, 2.15, 5.3, rows, col_w=[0.9,2.4,0.75,0.75,0.75], size=10.5, row_h=0.56, bold_col0=True)
    tx(s, 0.55, 4.85, 6.9, 1.6,
       "관찰 — 두 모델 모두 (2,0)→(1,1)→(0,2)에서 Repair가 활성이고,\n"
       "Token Game의 발화 순서는 완전히 같습니다. 인력 1·2의 차이는\n"
       "'몇 건을 동시에 진행하는가(속도)'이므로 순서 도구로는 보이지 않습니다.\n"
       "순서 검증은 끝 — 이제 해석(정상상태)으로 갑니다(28장).",
       size=13, color=TEXT, leading=1.4)
    footer(s, "1회차 원칙 회수: Token Game은 구조·순서 디버깅 도구, 확률·속도는 해석 실행의 몫")
    note(s, "표의 marking 표기는 (#Up, #Down, #Repairman). (0,2,r)에서 r1·r2 모두 Repair 활성 — 순서 동일.")
