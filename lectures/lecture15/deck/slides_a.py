# -*- coding: utf-8 -*-
"""15회차 슬라이드 1–25번 — 유한 용량 대기열."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GREEN_D = RGBColor(0x14, 0x6A, 0x3A)

# 실측값 (results/*_stdout.txt 원본)
MM11 = (0.4444444444444444, 0.4444444444444444, 0.4444444444444444)   # full, nq, busy
MM12 = (0.26229506351396237, 0.8524589876883859, 0.5901639241744235)


def _qnet(s, x, y, w=8.8, h=2.6, k=2, buf=0, gen=0, size=10.5, place_d=0.62,
          tok=12, c_txt=None):
    """M/M/1/K 표준 배치(매뉴얼 Figure 334 패턴). k = free 초기 토큰 = 용량.
    검은 막대 enter/loss(즉시), 흰 막대 generate/service(지수)."""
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
    tx(s, x + 0.86*w + 0.18, y + 0.45*h - 0.30, 0.78, 0.6, "service\n1h",
       size=size, bold=True, color=c_txt, leading=1.05)
    return pos

# ---------- A. 도입 ----------
def s01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=INK)
    LIGHT = RGBColor(0xC7, 0xD3, 0xDE); LGREEN = RGBColor(0x7F, 0xD1, 0xA8)
    rect(s, 6.7, 1.45, 6.1, 4.6, fill=RGBColor(0x16, 0x28, 0x3C), round_=0.04)
    _qnet(s, 6.95, 2.5, w=5.6, h=2.5, k=2, size=10, place_d=0.56,
          c_txt=RGBColor(0xE4, 0xEC, 0xF2))
    tx(s, 6.95, 5.25, 5.6, 0.3, "오늘 완성할 net의 전부 — 매뉴얼 M/M/1/K 패턴",
       size=11.5, color=RGBColor(0x9F, 0xB4, 0xC6), align=PP_ALIGN.CENTER)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 15회차",
       size=14, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "유한 용량\n대기열", size=42, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.8,
       "대기실이 꽉 찼을 때 도착한 손님은 돌아갑니다. 그 확률을 π로 계산하고,\n"
       "Mercury의 즉시 전이·억제 arc로 '수용 아니면 거절' 구조를 만듭니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "3·4회차 도구(immediate·억제 arc)가 처음으로 '실전'에 쓰이는 회차. 표지 그림=오늘 완성 모델 mm12(k=2).")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "이 질문 하나에 50장 전부를 씁니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“대기실이 꽉 찬 순간 도착한 손님은\n어디로 갈까 — 그리고 그 확률은\n얼마일까?”",
       size=25, bold=True, color=INK, leading=1.25)
    bullets(s, 0.62, 4.0, 6.9, 2.3, [
        ("오늘의 산출물 ①", "M/M/1/K 대기열 모델 mm11·mm12 — 즉시 전이 2개·억제 arc 1개"),
        ("오늘의 산출물 ②", "π 비율 (1 : ρ : … : ρᵏ) 유도 — 차단·평균 고객·처리율"),
        ("오늘의 산출물 ③", "Mercury 정상상태 실행 — 손계산과 6자리 일치 대조"),
    ], size=15, gap=12)
    _qnet(s, 7.9, 2.35, w=5.1, h=2.3, k=2, size=9.5, place_d=0.52)
    tx(s, 7.9, 5.5, 5.1, 0.3, "오늘 완성할 모델의 전부입니다", size=12, color=MUTED,
       align=PP_ALIGN.CENTER)
    note(s, "'용량이 있다'는 것만으로 새 질문(차단)이 생긴다는 것이 포인트. 지금까지의 모델은 토큰이 무한히 쌓일 수 있었음.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "과정 목표 중 오늘 다루는 것")
    goals = [
        ("용량 k의 정의", "서비스 중인 고객을 포함해 시스템에 최대 k명까지 있음을 말로 정의한다"),
        ("M/M/1/K 표기 읽기", "도착 M·서비스 M·서버 1·용량 K가 무엇을 약속하는 표기인지 안다"),
        ("π 비율 (1:ρ:…:ρᵏ) 유도", "상세평형으로 k+1상태 정상분포를 손으로 계산한다"),
        ("차단·처리율 지표", "π에서 만원 확률과 처리율(μ·가동률 = λ(1−π만원))을 낸다"),
        ("Mercury 실행·대조", "stationaryAnalysis 결과를 손계산과 대조해 검증한다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 과제의 '지표 정의와 단위'와 '기준값 대조표'가 오늘 산출물로 완성됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 3·4가 이 회차의 계산 핵심. 상세평형 비율은 7회차(2상태)·9회차(3상태)에서 두 번 연습한 방법의 k+1상태 확장.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "3·4·7·8회차에서 가져온 것, 오늘 새로 배우는 것")
    cols = [
        ("가져올 것", PRIMARY, TINT, [
            ("즉시 전이 (3회차)", "시간 0에 발화하는 검은 막대 — 분기·정책 표현"),
            ("억제 arc (4회차)", "place가 비어 있어야 발화 허용 — 조건의 반대"),
            ("π·상세평형 (7회차)", "비율 (1 : ρ)을 정규화해 정상분포를 만든 경험"),
            ("metric 보상 (8회차)", "P{#p>0}, E{#p} 식 정의 — 오늘 3개 사용"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("대기열 용량 k", "시스템에 동시에 있을 수 있는 최대 고객 수"),
            ("차단 loss", "만원 순간의 도착은 사라짐 — 확률 π_k"),
            ("처리율 throughput", "단위시간당 서비스 완료 수 — 두 경로로 계산"),
            ("M/M/1/K 표기", "대기열 문헌의 표준 이름 — 6장에서 읽습니다"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("과도 해석", "정상상태만 씁니다 — 곡선은 7회차 방식 그대로"),
            ("시뮬레이션", "12·13회차 도구 없이 direct(GTH) 해석만"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=12.5, gap=9, dot=c)
    note(s, "억제 arc는 4회차 별도 예제(Block→GoA)로만 써 봄 — 오늘 처음 '본 모델'의 부품으로. 26장 .mry에서 inhibitors=[free]로 재회.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "완성 모델 미리 보기", "오늘 만들 모델의 전체 모습")
    chip(s, 0.55, 1.62, "모식도")
    _qnet(s, 0.7, 2.35, w=6.9, h=2.5, k=2)
    tx(s, 0.7, 5.3, 6.9, 0.7,
       "도착(generate)은 generated에 쌓이고, 자리가 있으면(free≥1) enter로 buffer에,\n"
       "만원이면(free=0) loss로 사라집니다. service가 끝내면 자리는 free로 돌아옵니다.",
       size=13, color=MUTED, leading=1.3, align=PP_ALIGN.CENTER)
    rows = [
        ["구성요소", "이름", "값/의미", "개수"],
        ["place", "buffer / free / generated", "대기·서비스 중 / 빈 자리 / 방금 도착", "3"],
        ["즉시 전이", "enter / loss", "수용 / 거절 — 조건이 서로 배타", "2"],
        ["timed 전이", "generate / service", "평균 1.25h / 1h (지수)", "2"],
        ["억제 arc", "free ⇢ loss", "free=0(만원)일 때만 loss 허용", "1"],
        ["초기 marking", "free tokens = k", "k=용량 — 오늘 k=1과 k=2 두 모델", "—"],
    ]
    tbl(s, 7.8, 1.95, 5.1, rows, col_w=[1.35,1.85,2.2,0.6], size=10.5, row_h=0.52, bold_col0=True)
    tx(s, 7.8, 5.35, 5.1, 0.6, "검은 막대 2개(즉시)와 흰 막대 2개(지수) — 색만 봐도 종류가 보입니다.",
       size=12, color=MUTED, leading=1.3)
    note(s, "구조는 매뉴얼 Figure 334의 M/M/1/K 예제 패턴 그대로. 세부 만들기는 20장부터, 오늘의 'k'는 free 초기 토큰 하나로 결정됨을 미리 못박기.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "대기열 용량 k란", "시스템에 '동시에' 있을 수 있는 최대 고객 수")
    def_card(s, 0.55, 1.75, 6.3, 2.35, "용량 k (system capacity)",
        "서비스를 받는 고객까지 포함해 시스템 안에 있을 수 있는 최대 인원입니다.\n"
        "k=1이면 '서비스 중인 1명, 대기 0명' — 자리가 없으면 도착은 곧바로 거절됩니다.",
        formula="k = #buffer 최댓값 = free 초기 토큰 수")
    rows = [
        ["표기 조각", "뜻", "오늘 값"],
        ["M / M", "도착 간격 지수 / 서비스시간 지수", "1.25h / 1h"],
        ["1", "서버(창구) 수 — 동시 서비스 가능 수", "1개"],
        ["K", "용량 — 시스템 내 최대 고객 수", "k=1, k=2"],
    ]
    tbl(s, 7.15, 1.95, 5.75, rows, col_w=[1.1,3.1,1.6], size=12, row_h=0.56, bold_col0=True)
    tx(s, 7.15, 4.4, 5.75, 0.5, "M/M/1/1, M/M/1/2 — 대기열 이론의 표준 이름입니다.",
       size=13, bold=True, color=INK)
    rect(s, 0.55, 4.35, 6.3, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.8, 4.55, 5.8, 1.0,
       "혼동 주의 — '대기석 k개'가 아닙니다. 서비스 중인 1석을 포함한 총 석 수입니다.\n"
       "M/M/1/2 = 창구 1 + 대기석 1 = 시스템에 최대 2명. 정의를 문장으로 못 쓰면 표기도 못 씁니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "Kendall 표기 A/B/c/K — 교과서·논문이 모두 이 이름으로 소통합니다")
    note(s, "'용량=서비스 포함'이 오늘 최대 오개념. mm12의 buffer가 2까지 차오르는 그림(30장 Token Game)으로 다시 확인.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "만원과 차단 loss", "꽉 찬 순간의 도착은 기다리지 않고 사라집니다")
    def_card(s, 0.55, 1.75, 6.3, 2.0, "차단 (blocking, loss)",
        "시스템이 가득 찬(#buffer=k) 상태에서 도착한 고객은 즉시 거절되어 시스템 밖으로 사라집니다.\n"
        "기다리는 것이 아니라 없던 일이 되는 것 — 이 회차의 손실 비용이 곧 차단확률 π_k입니다.",
        formula="차단확률 = P{#buffer = k} = π_k")
    bullets(s, 6.9, 1.95, 6.0, 2.2, [
        ("만원 (full)", "#buffer = k, #free = 0 — 두 표현은 항상 같습니다"),
        ("차단의 조건", "도착 발화(generate)가 만원 중에 일어남"),
        ("영향", "고객 손실·매출 손실 — 반대로 대기 비용은 0 (아무도 기다리지 않음)"),
    ], size=13, gap=10)
    rect(s, 0.55, 4.35, 12.25, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.55, 11.7, 1.15,
       "설계 시각 — 차단확률은 '고객이 겪는 거절률'이자 '버려진 도착의 비율'입니다. 100명 도착에 π_k=0.26이면 26명이 그냥 돌아갑니다.\n"
       "무한 대기열(1–14회차의 흐름)은 아무도 차단되지 않는 대신 줄이 무한히 길어질 수 있습니다. 비용의 종류가 다릅니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "전화망의 busy signal, 네트워크의 packet drop — 모두 이 모델의 loss입니다")
    note(s, "'차단'과 '대기'는 상충하는 두 비용. 18회차가 목표 차단확률로 k를 고르는 근거가 여기서 나옴.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "처리율 throughput", "단위시간당 실제로 끝낸 서비스 수")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "처리율 X (throughput)",
        "서버가 '바빴던 시간 비율'에 서비스율을 곱한 값입니다. 도착률 λ에서 차단된 몫을 뺀 값과 같아야 합니다.\n"
        "두 계산이 같다는 사실 자체가 모델 검산 도구가 됩니다(오늘 36장).",
        formula="X = μ·P{#buffer>0} = λ·(1−π_k)")
    rows = [
        ["식", "읽기", "오늘 계산처"],
        ["μ·(1−π₀)", "서버 관점 — 바쁜 시간 × 서비스 속도", "17장 손계산"],
        ["λ·(1−π_k)", "고객 관점 — 받아들인 도착의 흐름", "17장 손계산"],
        ["μ × busy", "실행값 busy(P{#buffer>0})에 μ 곱", "36장 실측 검산"],
    ]
    tbl(s, 7.15, 1.95, 5.75, rows, col_w=[1.15,3.15,1.45], size=12, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.3, 12.25, 1.35, fill=GTINT, round_=0.05)
    tx(s, 0.85, 4.5, 11.7, 1.0,
       "주의 — λ가 처리율이 아닙니다. λ=0.8/h라도 만원이면 일부 도착은 버려지고, 실제로 흘러가는 양은 X = λ(1−π_k)입니다.\n"
       "반대로 k→∞(그리고 λ<μ)면 차단이 사라져 X→λ — 44장에서 이 극한을 봅니다.",
       size=13, color=TEXT, leading=1.35)
    footer(s, "단위 — 처리율은 '명/시간'(고객 흐름), π는 비율(무차원), E{#buffer}는 '명'(재고)")
    note(s, "'λ를 넣었으니 처리율도 λ'가 학생 최다 오개념. k=1 실측(0.4444<0.8)이 반례 숫자로 쓰인다.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "수용 아니면 거절", "enter·loss, 즉시 전이 2개가 만드는 문")
    chip(s, 0.55, 1.62, "모식도")
    _qnet(s, 0.7, 2.3, w=5.9, h=2.5, k=2, gen=1, size=9.5, place_d=0.56)
    tx(s, 0.7, 5.15, 5.9, 0.35, "generated에 토큰 1개 — 문 앞에서 갈라집니다",
       size=12.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["상태", "활성 조건", "enter", "loss", "결론"],
        ["자리 있음 (#free≥1)", "generated≥1", "활성", "억제됨", "무조건 수용"],
        ["만원 (#free=0)", "generated≥1", "입력 부족", "활성", "무조건 거절"],
    ]
    tbl(s, 6.9, 2.05, 6.0, rows, col_w=[2.0,1.4,1.0,1.0,1.35], size=12, row_h=0.6, bold_col0=True)
    tx(s, 6.9, 4.1, 5.95, 1.3,
       "3회차의 '경쟁'과 다른 점 — 두 즉시 전이가 같은 marking에서 동시에 활성인 적이 없습니다.\n"
       "free 토큰 유무가 조건을 배타적으로 가르므로 가중치·확률은 필요 없고,\n"
       "분기는 상태가 100% 결정합니다.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 6.9, 5.55, 5.95, 0.5, "억제 arc의 방향 — free가 '비어 있을 때' loss를 허용합니다.",
       size=12.5, bold=True, color=PRIMARY)
    footer(s, "억제 arc(4회차): 입력 place에 토큰이 있으면 발화 금지 — 조건의 '부정'을 담당")
    note(s, "'상태 의존 분기'(3회차 49장 비교표)의 정확한 실현 사례. Token Game 29–30장에서 두 marking으로 눈 확인.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "오늘의 지표 세 개", "π 하나에서 나오는 세 가지 읽기 (8회차 보상)")
    rows = [
        ["metric", "식", "이름", "단위", "읽기"],
        ["full", "P{#buffer=k}", "만원(차단)확률", "비율", "도착이 거절될 확률"],
        ["nq", "E{#buffer}", "평균 고객 수", "명", "시스템 내 평균 인원(대기+서비스)"],
        ["busy", "P{#buffer>0}", "가동률", "비율", "서버가 일하는 시간 비율 → ×μ = 처리율"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[1.0,2.0,1.9,0.8,3.2], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.35, 12.0, 1.3, [
        ("같은 π, 세 지표", "세 식 모두 정상분포 π 하나에서 계산됩니다 — 8회차 '보상' 관점 그대로"),
        ("식의 k", "full의 k는 모델의 용량값으로 바뀝니다 — mm11은 P{#buffer=1}, mm12는 P{#buffer=2}"),
        ("Mercury 입력", "stationaryAnalysis(method=\"direct\", ...) — 7회차 창·옵션 그대로"),
    ], size=13, gap=9)
    footer(s, "stdout 형식 — RESULT,태그,0,full,nq,busy (32장) — 세 값의 순서가 곧 이 표의 순서")
    note(s, "P{...}·E{...} 문법은 8회차. 'metric 이름은 내 마음대로, 식이 본체' 재강조. 처리율은 metric이 아니라 busy×μ 파생 계산임을 33장에서 다시 못박기.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "실습 대상 시스템 정의", "작은 서점의 계산대 한 개")
    rect(s, 0.55, 1.8, 4.3, 3.3, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "시스템 가정", size=15, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 3.75, 2.4,
       "계산대(서버)가 한 개뿐인 작은 매장입니다.\n\n"
       "• 손님은 평균 1.25시간에 한 명 도착\n"
       "• 계산은 한 명당 평균 1시간\n"
       "• 매장 안에는 k명까지만 들어올 수 있음\n"
       "  (계산 중인 손님 포함)\n\n"
       "꽉 차면 문 밖 손님은 그냥 돌아갑니다.",
       size=13, color=TEXT, leading=1.4)
    rows = [
        ["구분", "이름", "뜻", "수치"],
        ["사건", "generate", "손님 도착", "평균 간격 1.25h"],
        ["사건", "service", "계산 완료·퇴장", "평균 1h"],
        ["정책", "enter / loss", "수용 / 거절", "즉시(시간 0)"],
        ["제약", "용량 k", "매장 내 최대 인원", "k=1, k=2 두 모델"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[0.9,1.7,3.0,2.2], size=13, row_h=0.5, bold_col0=True)
    tx(s, 5.3, 5.15, 7.4, 0.6,
       "왜 계산대가 1개인가 — M/M/1/K의 '1'을 유지하면 π가 닫힌 형태(비율)로 나옵니다.\n"
       "서버를 늘리는 문제(M/M/2)는 17회차 공유 수리에서 다룹니다.",
       size=13, color=MUTED, leading=1.3)
    footer(s, "시간 단위는 h로 통일(1회차 관례) — delay 입력값은 평균시간입니다")
    note(s, "구체적 매장 비유가 π 숫자의 체감을 만든다. '1.25h에 한 명'=시간당 0.8명 환산은 다음 장.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "파라미터 환산표", "delay → rate → ρ, 오늘 계산의 원료")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "delay (Mercury 입력)", "rate = 1/delay", "설명"],
        ["generate", "1.25 h", "λ = 0.8 h⁻¹", "시간당 0.8명 도착"],
        ["service", "1 h", "μ = 1 h⁻¹", "시간당 1명 처리"],
        ["비 ρ", "—", "ρ = λ/μ = 0.8", "서버가 1명 처리하는 동안 0.8명 도착"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[1.3,2.1,1.9,2.9], size=13, row_h=0.55, bold_col0=True)
    rect(s, 8.5, 2.0, 4.3, 2.75, fill=ATINT, round_=0.05)
    tx(s, 8.75, 2.25, 3.8, 0.4, "ρ의 읽기 (7·9회차 회수)", size=13.5, bold=True, color=AMBER)
    tx(s, 8.75, 2.7, 3.85, 1.9,
       "ρ=0.8 : 서버보다 도착이 살짝 느림.\n\n"
       "ρ<1이어도 유한 용량에선 차단이\n0이 아닙니다 — ρ^k만큼의 확률이\n만원 상태에 쌓입니다.",
       size=12.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 4.85, 7.6, 0.9,
       "검산 — 1.25h 간격 = 시간당 1/1.25 = 0.8명. delay에 0.8을 넣으면 '평균 0.8시간마다 도착'(48분 간격)이 됩니다.\n"
       "입력은 delay(1.25, 1), 계산은 rate(0.8, 1) — 2회차 규칙 그대로 표로 남깁니다.",
       size=13, bold=True, color=INK, leading=1.3)
    footer(s, "ρ = λ/μ — 오늘 모든 손계산이 이 숫자 하나로 됩니다")
    note(s, "ρ가 '유일한 파라미터'가 되는 순간. k별 비교(16회차)·λ 변경 예측(18회차)도 전부 ρ 하나로 요약됨.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "marking 상태", "#buffer만 보면 됩니다 — 나머지는 따라옵니다")
    chip(s, 0.55, 1.62, "모식도")
    rows = [
        ["marking (#buffer,#free)", "상태 이름", "일어나는 일"],
        ["(0, k)", "빈 가게", "generate만 활성 — 도착하면 (1, k−1)로"],
        ["(1, k−1)", "한 명 서비스 중", "generate·service 동시 활성"],
        ["(2, k−2)", "k=2: 만원", "service 활성, 도착은 enter 없이 loss로"],
        ["(k, 0)", "만원(일반)", "#free=0 — enter 불가, loss만 남음"],
    ]
    tbl(s, 0.55, 2.0, 7.3, rows, col_w=[2.6,1.6,3.2], size=12, row_h=0.52, bold_col0=True)
    tx(s, 0.55, 4.85, 7.3, 0.5,
       "도달 가능 marking은 #buffer = 0..k의 k+1개 — 세 place지만 상태는 1차원입니다.",
       size=13.5, bold=True, color=INK)
    rect(s, 8.15, 2.0, 4.65, 3.2, fill=TINT, round_=0.05)
    tx(s, 8.4, 2.25, 4.15, 0.4, "보존 법칙 (5회차 관점)", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.4, 2.7, 4.2, 2.3,
       "#buffer + #free = k — 어느 발화에서도 보존.\n\n"
       "• enter: free−1, buffer+1\n"
       "• service: buffer−1, free+1\n"
       "• loss: generated만 소멸 (자리 합 불변)\n\n"
       "generated는 0 또는 1 — 즉시 전이가\n바로 치우므로 정상상태에 남지 않습니다.",
       size=12.5, color=TEXT, leading=1.35)
    footer(s, "만원 판정 — #buffer=k ↔ #free=0 : 같은 사실의 두 표기")
    note(s, "5회차 P-불변량의 대기열 버전. '상태=1차원'이라 π 유도가 쉬운 이유를 이 장에서 못박아 두면 14장이 저절로 이해됨.")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "π 유도 ① — M/M/1/1", "두 상태, 상세평형 한 줄로 끝납니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("상태와 흐름", "0(빈 가게) ↔ 1(서비스 중)\n0→1은 λ=0.8, 1→0은 μ=1"),
        ("상세평형", "들어가는 흐름 = 나가는 흐름\nπ₀·λ = π₁·μ"),
        ("비율", "π₁/π₀ = λ/μ = ρ = 0.8\n즉 비율 (1 : 0.8)"),
        ("정규화", "π₀+π₁ = 1 → π₀ = 1/1.8\nπ₁ = 0.8/1.8 = 0.444444"),
    ], gap=1.02)
    ctmc_chain(s, 6.9, 2.4, 5.9, 1.7,
               states=[("0 : 빈 가게", 0.14, 0.5, False, True), ("1 : 만원=서비스중", 0.86, 0.5, False, False)],
               arcs=[("0 : 빈 가게", "1 : 만원=서비스중", "λ = 0.8", 0.24),
                     ("1 : 만원=서비스중", "0 : 빈 가게", "μ = 1", 0.24)], d=0.62, size=11)
    tx(s, 6.9, 4.35, 5.9, 0.3, "k=1에서는 만원 = 서비스 중 — 같은 상태입니다",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    rect(s, 6.9, 4.8, 5.95, 1.35, fill=GTINT, round_=0.05)
    tx(s, 7.15, 5.0, 5.45, 1.0,
       "기준값 — 차단확률 π₁ = 0.444444, 평균 고객 E{#buffer} = π₁ = 0.444444,\n"
       "가동률 = π₁ = 0.444444. 세 지표가 전부 같습니다(이유는 38장).",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "2상태 π는 7회차 복습. 'k=1은 특수하지만 구조는 동일'을 먼저 돌려주고 2상태→3상태로 확장.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "π 유도 ② — M/M/1/2", "비율 (1 : ρ : ρ²)이 세 상태를 정합니다")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("상태와 흐름", "0 ↔ 1 ↔ 2, 오른쪽으로 λ=0.8,\n왼쪽으로 μ=1 (양쪽 모두 동일)"),
        ("상세평형 ×2", "π₀λ = π₁μ, π₁λ = π₂μ\n→ π₁ = ρπ₀, π₂ = ρ²π₀"),
        ("비율", "(1 : ρ : ρ²) = (1 : 0.8 : 0.64)\n등비수열 — 곱셈으로 이어짐"),
        ("정규화", "합 = 1+0.8+0.64 = 2.44\nπ = (1, 0.8, 0.64)/2.44"),
    ], gap=1.02)
    rows = [
        ["상태 #buffer", "비율 ρⁿ", "π (기준값)"],
        ["0", "1", "0.409836"],
        ["1", "0.8", "0.327869"],
        ["2 (만원)", "0.64", "0.262295"],
    ]
    tbl(s, 6.9, 2.15, 5.95, rows, col_w=[1.7,1.6,1.8], size=13, row_h=0.52, bold_col0=True)
    tx(s, 6.9, 4.45, 5.95, 0.5, "검산 — 세 π의 합 = 2.44/2.44 = 1 (다음 장 CTMC로 재확인)",
       size=13, bold=True, color=INK)
    rect(s, 6.9, 5.05, 5.95, 1.1, fill=ATINT, round_=0.05)
    tx(s, 7.15, 5.25, 5.45, 0.8,
       "π₂ = 0.262295 — 이 숫자가 오늘의 주인공입니다.\n도착 100명 중 약 26명이 만원을 만나 돌아갑니다.",
       size=12.5, color=TEXT, leading=1.35)
    note(s, "9회차 3상태 상세평형과 같은 절차. λ·μ가 구간마다 같아 등비가 되는 것 — 서버 1개라 성립(M/M/1).")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "CTMC로 확인", "세 상태, 화살표 네 개 — 6회차 그림 그대로")
    chip(s, 0.55, 1.62, "모식도")
    ctmc_chain(s, 0.7, 2.3, 6.0, 3.0,
               states=[("0", 0.10, 0.5, False, True), ("1", 0.5, 0.5, False, False),
                       ("2", 0.90, 0.5, False, False)],
               arcs=[("0", "1", "λ=0.8", 0.24), ("1", "0", "μ=1", 0.24),
                     ("1", "2", "λ=0.8", 0.24), ("2", "1", "μ=1", 0.24)], d=0.66, size=13)
    tx(s, 0.7, 5.5, 6.0, 0.35, "상태 = #buffer, 초기 상태 0 — 흡수 없는 순환 구조",
       size=12, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["상세평형", "식", "결론"],
        ["0 ↔ 1", "π₀(0.8) = π₁(1)", "π₁ = 0.8·π₀"],
        ["1 ↔ 2", "π₁(0.8) = π₂(1)", "π₂ = 0.64·π₀"],
        ["합", "π₀(1+0.8+0.64) = 1", "π₀ = 1/2.44"],
    ]
    tbl(s, 7.1, 2.3, 5.75, rows, col_w=[1.3,2.5,1.95], size=12.5, row_h=0.56, bold_col0=True)
    tx(s, 7.1, 4.6, 5.7, 1.2,
       "6회차 Q 행렬을 세우지 않아도 됩니다 — 상세평형(각 화살표 쌍의 균형)이\n"
       "π 비율을 전부 결정합니다. Q를 굳이 쓰면 각 행의 합이 0인지로 검산(6회차 관례).",
       size=13, color=TEXT, leading=1.35)
    note(s, "'Q 없이 풀어도 되는가' 질문 대비 — 상세평형은 πQ=0의 성립 조건을 화살표별로 나눈 것(가역성 있는 트리 구조).")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "지표 손계산과 이중 검산", "π에서 세 지표와 처리율까지 한 번에")
    chip(s, 0.55, 1.62, "기준값")
    steps_calc(s, 0.55, 2.15, 5.9, [
        ("평균 고객 E{#buffer}", "(0·1 + 1·0.8 + 2·0.64)/2.44\n= 2.08/2.44 = 0.852459명"),
        ("가동률 busy", "P{#buffer>0} = (0.8+0.64)/2.44\n= 1.44/2.44 = 0.590164"),
        ("처리율 — 서버 관점", "X = μ·busy = 1 × 0.590164\n= 0.590164명/시간"),
        ("처리율 — 고객 관점", "X = λ(1−π₂)\n= 0.8 × 0.737705 = 0.590164"),
    ], gap=1.02)
    rect(s, 6.9, 2.15, 5.95, 2.0, fill=GTINT, round_=0.06)
    tx(s, 7.15, 2.38, 5.45, 0.4, "두 경로가 같습니다 — 우연이 아닙니다", size=14.5, bold=True, color=GREEN_D)
    tx(s, 7.15, 2.85, 5.45, 1.2,
       "정상상태에서 '받아들인 도착의 흐름'과 '끝낸 서비스의 흐름'은 같아야 합니다\n"
       "(오래 관찰하면 들어온 만큼 나갑니다). 두 계산이 어긋나면 모델이나 손계산에\n버그가 있는 것 — 강력한 검산 도구입니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 6.9, 4.35, 5.95, 1.5, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 7.15, 4.55, 5.45, 1.15,
       "예약할 기준값 — M/M/1/2: 만원 0.262295 · 평균 0.852459명 ·\n"
       "가동률 0.590164 · 처리율 0.590164명/h. M/M/1/1: 세 지표 모두 0.444444.\n"
       "실측 대조는 33–36장.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "E{#buffer} 계산은 8회차 보상 합(상태확률×보상)의 직접 실행. 두 처리율 일치는 36장에서 실측 busy로 세 번째 확인.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "예측 문제 — 자리를 하나 더 늘리면", "Mercury를 고치기 전에 답을 적어둡니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.25, 12.2, 1.1,
       "Q. k=2에서 k=3으로 늘리면(대기석 하나 추가) 만원 확률은 얼마로 줄어들까요?\n"
       "π 비율 (1 : ρ : ρ² : ρ³)으로 계산해 보세요.",
       size=20, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.9, 12.2, 1.4, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.12, 11.6, 1.0,
       "힌트 — ρ³ = 0.8³ = 0.512. 분모는 1 + 0.8 + 0.64 + 0.512.\n"
       "k=2의 답 0.262295보다 얼마나 작아지는지 감과 계산을 둘 다 남기세요.",
       size=14.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.7, 12.2, 0.8,
       "계산 회수는 42장, 실측 확인은 16회차(mm13 실행값 0.173442...)에서 — 지금 예측을 적어두세요.",
       size=13.5, color=MUTED)
    note(s, "정답 0.512/2.952 = 0.173442. '감'이 과대폭(절반 이하로 줄 것으로 기대하는 경우 많음) — k의 한계 효과 체감용.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 검산 — 체크리스트", "Mercury를 켜기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["전이", "종류", "입력 → 출력", "억제", "delay"],
        ["generate", "timed", "(없음) → generated", "—", "1.25 h"],
        ["enter", "즉시", "generated, free → buffer", "—", "0"],
        ["loss", "즉시", "generated → (없음)", "free", "0"],
        ["service", "timed", "buffer → free", "—", "1 h"],
    ]
    tbl(s, 0.55, 2.0, 7.0, rows, col_w=[1.2,0.9,2.6,0.9,0.9], size=11.5, row_h=0.52, bold_col0=True)
    bullets(s, 0.62, 4.9, 6.9, 1.5, [
        ("구조 점검", "buffer+free = k 보존, 만원은 #free=0으로 판정"),
        ("상태 점검", "도달 marking #buffer = 0..k — k+1개"),
        ("기준값 점검", "k=1: 0.444444 · k=2: 0.262295 / 0.852459 / 0.590164"),
    ], size=13, gap=8)
    rect(s, 7.8, 2.0, 5.0, 3.3, fill=GTINT, round_=0.05)
    tx(s, 8.05, 2.25, 4.5, 0.4, "체크리스트 요약", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.05, 2.72, 4.55, 2.4,
       "[v] 용량 정의 문장 작성(서비스 포함)\n"
       "[v] delay→rate 환산(1.25→0.8, 1→1)\n"
       "[v] π 비율 (1:ρ:…:ρᵏ) 유도·합 1 검산\n"
       "[v] 처리율 두 경로 일치 확인\n"
       "[v] 예측(k=3: 0.1734?) 메모 완료\n"
       "[v] metric 3개 식 확정 — 20장부터 입력",
       size=12.5, color=TEXT, font=F, leading=1.5)
    note(s, "여기까지 약 55분. 표의 '억제 free' 한 칸이 .mry의 inhibitors=[free]와 1:1 대응임을 다음 섹션에서 보여주기.")

# ---------- D. 설계·모델 만들기 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "설계 로드맵", "새 부품은 즉시 전이와 억제 arc뿐입니다")
    steps = [("place 3개", "buffer·free(tokens=k)·\ngenerated — 21장", None),
             ("즉시 전이 2개", "enter·loss —\n3회차 도구 회수 — 22장", None),
             ("억제 arc 1개", "free ⇢ loss —\n4회차 도구 회수 — 23장", None),
             ("timed·metric", "generate·service, 지표 3개 —\n24–25장", None)]
    for i, (t, d, _) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.75, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.08, 2.7, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.6, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.15)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.5, 12.2, 0.4,
       "place·timed·metric 만들기는 1·7·8회차와 완전히 같은 절차 — 오늘의 새 조작은 22·23장 두 장뿐입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.05, 12.2, 0.9,
       "k를 바꾸는 일은 free의 초기 토큰 하나를 고치는 것 — 모델 구조는 그대로입니다.\n"
       "그래서 k=1(mm11)과 k=2(mm12)는 파일 한 줄 차이입니다(27장 diff).",
       size=13, color=MUTED, leading=1.3)
    note(s, "조작 부담 최소 메시지. 16회차는 이 diff만 다섯 벌 만들어 비교·진단하는 회차라고 예고.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "place 설계", "이름 3개와 초기 토큰 k")
    rows = [
        ["place", "뜻", "초기 토큰", "이유"],
        ["buffer", "대기+서비스 중 인원", "0", "빈 가게에서 시작"],
        ["free", "빈 자리 수", "k (1 또는 2)", "용량이 이 숫자입니다"],
        ["generated", "방금 도착(판정 직전)", "0", "즉시 전이가 곧 치움"],
    ]
    tbl(s, 0.55, 1.95, 7.4, rows, col_w=[1.5,2.6,1.5,2.0], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.45, 7.3, 1.6, [
        ("free tokens = k", "용량 변경은 이 칸 하나 — 16회차가 k=1/2/3을 이렇게 찍습니다"),
        ("marking 표기", "(#buffer, #free, #generated) 순서로 덱 전체 통일"),
    ], size=13, gap=10)
    img_h(s, f"{FIG}/fig49_place_props.png", 8.4, 2.1, 4.3, 2.9)
    tx(s, 8.4, 5.15, 4.3, 0.5,
       "Place Properties — free의 Marking에 k 입력 (매뉴얼 Figure 49)\nbuffer·generated는 0(기본값 그대로)",
       size=11, color=MUTED, align=PP_ALIGN.CENTER, leading=1.2)
    note(s, "1회차·4회차 화면 재사용. 'free=자원 place'는 4회차 Repairman과 같은 패턴 — 토큰이 '남은 자원'을 셈.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "즉시 전이 설계 — enter·loss", "수용과 거절은 시간 0에 결정됩니다")
    rows = [
        ["전이", "종류", "입력", "출력", "역할"],
        ["enter", "immediate", "generated, free", "buffer", "자리가 있으면 즉시 입장"],
        ["loss", "immediate", "generated", "(없음)", "자리가 없으면 즉시 퇴장(버림)"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.0,1.4,1.9,1.2,2.6], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.05, 7.6, 1.5, fill=GTINT, round_=0.05)
    tx(s, 0.8, 4.25, 7.1, 1.15,
       "설계 이유 — '기다림 없음'이 정책입니다. 판정 자체에 시간이 걸리지 않으므로 두 전이 모두 즉시(검은 막대).\n"
       "3회차 weight·priority는 기본값(1) 그대로 — 두 전이가 동시에 활성인 marking이 없어 경쟁 자체가 없습니다(9장).",
       size=12.5, color=TEXT, leading=1.35)
    img_h(s, f"{FIG}/fig48_immediate_props.png", 8.5, 2.1, 4.2, 3.6)
    tx(s, 8.5, 5.85, 4.2, 0.3, "Immediate Transition Properties (매뉴얼 Figure 48)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "3회차 덱 18장 화면 재사용. weight/priority 필드가 있지만 오늘은 손댈 곳이 없음 — '왜 없는지'가 9장의 복습 질문.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "억제 arc — free ⇢ loss", "만원 조건을 arc 하나로 담습니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig41_spn_toolbar.png", 0.6, 2.0, 7.2, 2.2)
    tx(s, 0.6, 4.3, 7.2, 0.3, "SPN Toolbar (매뉴얼 Figure 41) — 14번 버튼으로 inhibitor 모드 전환 후 free→loss 클릭",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["arc", "종류", "뜻"],
        ["free → enter", "입력 (io)", "자리 토큰 하나를 소비 — 입장 확정"],
        ["service → free", "출력 (io)", "서비스 끝나 자리 반환"],
        ["free ⇢ loss", "억제 (inh)", "free에 토큰이 있으면 loss 금지 — 비어 있어야 발화"],
    ]
    tbl(s, 8.1, 2.0, 4.75, rows, col_w=[1.5,1.0,2.6], size=11.5, row_h=0.62, bold_col0=True)
    tx(s, 8.1, 4.7, 4.7, 0.9,
       "억제는 '토큰이 있으면 금지' — 그래서 만원(free=0)에서만\nloss가 살아납니다. 조건의 부정을 담당합니다.",
       size=12, color=TEXT, leading=1.3)
    tx(s, 0.55, 4.95, 7.3, 0.5,
       "4회차 복습 — 억제 arc 끝의 빈 작은 원이 표시입니다. 그림에서 바로 확인하세요.",
       size=13, bold=True, color=PRIMARY)
    note(s, "4회차 30장에서 Block→GoA로 배운 도구의 본격 사용. 'guard 식으로도 가능하지만 억제 arc가 그림으로 남는다' — 매뉴얼은 두 방식 모두 제공.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "timed 전이 — generate·service", "delay는 평균시간, 2회차 규칙 그대로")
    rows = [
        ["전이", "입력 → 출력", "Delay", "rate", "serverType"],
        ["generate", "(없음) → generated", "1.25", "λ=0.8 h⁻¹", "기본(단일)"],
        ["service", "buffer → free", "1", "μ=1 h⁻¹", "기본(단일) — 서버 1개"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.2,2.1,0.9,1.3,1.8], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.05, 7.6, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.8, 4.25, 7.1, 1.0,
       "입력란에는 1.25와 1(평균 h) — 0.8과 1(rate)이 아닙니다.\n"
       "serverType은 기본 단일 서버 — M/M/1/K의 '1'을 담당하는 설정입니다(4회차 InfiniteServer와 대비).",
       size=12.5, color=TEXT, leading=1.35)
    img_h(s, f"{FIG}/fig44_timed_props.png", 8.5, 2.1, 4.2, 3.9)
    tx(s, 8.5, 6.1, 4.2, 0.3, "Timed Transition Properties (매뉴얼 Figure 44)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    note(s, "service가 단일 서버 semantic이어야 M/M/1 — InfiniteServer로 바꾸면 k명 동시 서비스(M/M/k처럼)가 되어 π가 달라짐. 17회차와 연결되는 대비.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", "Definitions — 용량을 변수로", "k를 '값'이 아니라 '이름'으로 두면 실험이 쉬워집니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig56_definition_props.png", 0.7, 2.0, 4.7, 3.1)
    tx(s, 0.7, 5.2, 4.7, 0.3, "Definition Properties (매뉴얼 Figure 56)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["필드", "오늘 예시", "의미"],
        ["Name", "K", "정의 이름 — 모델 곳곳에서 참조"],
        ["Value", "2", "기본값 — mm12에 해당"],
        ["사용처", "free marking = K\nmetric 식 P{#buffer=K}", "값을 한 곳에서 바꾸면 전체가 따라감"],
    ]
    tbl(s, 5.85, 2.0, 7.0, rows, col_w=[1.2,2.6,3.4], size=12, row_h=0.62, bold_col0=True)
    tx(s, 5.85, 4.75, 7.0, 1.3,
       "9회차 37장의 약속 회수 — Definitions는 실험(Experiment 스윕)의 입력 재료입니다.\n"
       "우리의 .mry 두 파일은 tokens=1, tokens=2를 직접 적었습니다(기록이 한눈에 들어오는 방식).\n"
       "GUI에서 K로 두면 파일 수정 없이 K=1,2,3을 돌릴 수 있습니다 — 16회차 스윕의 준비.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "매뉴얼: 'Definitions are useful to support experiments.' CLI 기록 파일과 GUI 실험용 정의의 역할 분담을 구분해서 설명.")
