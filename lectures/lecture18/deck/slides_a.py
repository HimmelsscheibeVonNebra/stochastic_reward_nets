# -*- coding: utf-8 -*-
"""18회차 슬라이드 1–25번 — 종합 예제 ② 대기열 용량 선택."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
from deck_lib import *

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common", "figs")
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GREEN_D = RGBColor(0x14, 0x6A, 0x3A)

# 실측값 (results/*_stdout.txt 원본) — (만원 full, 평균 nq, 가동 busy)
MM11 = (0.4444444444444444, 0.4444444444444444, 0.4444444444444444)
MM12 = (0.26229506351396237, 0.8524589876883859, 0.5901639241744235)
MM13 = (0.17344169698786943, 1.2249321452147592, 0.6612465886524607)
MM14 = (0.12184667573941732, 1.563064938271657, 0.7025225657205457)
TARGET = 0.20


def _qnet(s, x, y, w=8.8, h=2.6, k=2, buf=0, gen=0, size=10.5, place_d=0.62,
          tok=12, c_txt=None):
    """M/M/1/K 표준 배치(15회차와 동일)."""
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
        place_d=place_d, size=size, tok_size=tok)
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
    _qnet(s, 6.95, 2.5, w=5.6, h=2.4, k=3, size=10, place_d=0.56,
          c_txt=RGBColor(0xE4, 0xEC, 0xF2))
    tx(s, 6.95, 5.2, 5.6, 0.35, "free 토큰 = k — 오늘 결정할 숫자 하나",
       size=11.5, color=RGBColor(0x9F,0xB4,0xC6), align=PP_ALIGN.CENTER)
    rect(s, 6.95, 5.7, 5.6, 0.06, fill=RGBColor(0x50, 0x60, 0x72))
    tx(s, 6.95, 5.82, 5.6, 0.3, "목표선 — 차단확률 0.20 이하", size=11,
       color=RGBColor(0xF2, 0xC0, 0x8F), align=PP_ALIGN.CENTER)
    tx(s, 0.9, 1.35, 6.4, 0.4, "SRN · MERCURY 확률적 모델링 실습 · 18회 중 18회차 (마지막)",
       size=13.5, bold=True, color=LGREEN)
    tx(s, 0.9, 1.85, 6.6, 2.1, "종합 예제 ②\n대기열 용량 선택", size=38, bold=True,
       color=WHITE, leading=1.12)
    tx(s, 0.9, 4.35, 6.3, 0.8,
       "“차단확률 20% 이하를 보이는 가장 작은 대기실은?”\n"
       "목표를 정하고 후보를 비교하고, 조건을 명시해 선택합니다.",
       size=14.5, color=LIGHT, leading=1.25)
    tx(s, 0.9, 5.7, 6.3, 0.9,
       [("Mercury 6.2 ·", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        (" 180분 · ", {"color": RGBColor(0x9F,0xB4,0xC6)}),
        ("실습 패키지 mercury-srn", {"color": RGBColor(0x9F,0xB4,0xC6)})], size=12.5)
    note(s, "마지막 회차 — 17회차 뼈대에 '목표 숫자'가 얹힌 버전. 피날레이자 프로젝트 예행.")

def s02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 2, "A", "오늘의 질문", "목표가 있는 설계 질문입니다")
    tx(s, 0.55, 1.75, 7.2, 1.6,
       "“손님 100명 중 20명까지만 돌려보내도 되는\n계산대 시스템을 만들려면\n대기실을 몇 자리로 해야 할까?”",
       size=23, bold=True, color=INK, leading=1.28)
    bullets(s, 0.62, 4.0, 6.9, 2.3, [
        ("오늘의 산출물 ①", "후보 비교 k=1..4 — 실행값 4벌(만원·평균·가동)"),
        ("오늘의 산출물 ②", "선택 k=3과 근거 — 목표 만족 최소 용량 판정"),
        ("오늘의 산출물 ③", "재현 패키지 — 실행 명령·기록·보고서 관례 총정리"),
    ], size=15, gap=12)
    rect(s, 7.9, 4.0, 4.9, 2.25, fill=ATINT, round_=0.06)
    tx(s, 8.15, 4.22, 4.4, 0.4, "17회차와 다른 점", size=14.5, bold=True, color=AMBER)
    tx(s, 8.15, 4.7, 4.45, 1.45,
       "지난주 — “얼마나 오르나”(측정)\n오늘 — “목표를 채우는 최소는?”(선택)\n측정이 선택으로 승격합니다.\n뼈대는 같습니다.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "'목표 숫자가 질문에 들어 있다'가 유일한 구조적 차이 — 선택 문제로서 정답(k=3)이 존재하는 회차.")

def s03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 3, "A", "학습 목표", "마지막 회차가 남기는 힘")
    goals = [
        ("목표의 언어", "차단확률 ≤ 0.20처럼 측정 가능한 목표를 지표·단위와 쓴다"),
        ("후보 비교 설계", "k=1..4 스윕을 π 예측과 함께 준비하고 실행한다"),
        ("최소 k 선택 논리", "목표를 만족하는 가장 작은 후보를 근거와 함께 고른다"),
        ("트레이드오프 서술", "차단 감소와 평균 고객 증가를 같은 표에서 읽는다"),
        ("재현 패키지 작성", "실행 명령·기록·보고서(4–6쪽) 관례로 정리한다"),
    ]
    for i, (t, d) in enumerate(goals):
        x = 0.55 + (i % 2)*6.25; y = 1.7 + (i//2)*1.4
        badge(s, x, y+0.1, i+1, fill=PRIMARY)
        tx(s, x+0.62, y, 5.4, 0.4, t, size=16.5, bold=True, color=INK)
        tx(s, x+0.62, y+0.4, 5.45, 0.75, d, size=13, color=MUTED, leading=1.15)
    tx(s, 0.55, 5.95, 12.2, 0.4,
       "평가 기준 연계 — 최종 프로젝트의 ‘타인이 재현 가능한 보고서’가 오늘 산출물로 완성됩니다.",
       size=12.5, color=MUTED)
    note(s, "목표 5가 과정의 마지막 의무 — 연구 트랙 8회차(재현)의 관례를 실습으로 확정하는 장.")

def s04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 4, "A", "사전 지식 점검", "15·16·17회차에서 가져온 것")
    cols = [
        ("가져올 것", PRIMARY, TINT, [
            ("15회차 — 모델·π", "M/M/1/K net, 비율 (1:ρ:…:ρᵏ), 세 지표"),
            ("16회차 — 스윕·감도", "k별 실행 절차, Δ읽기, 진단 골격"),
            ("17회차 — 뼈대", "질문→모델→검산→해석→한계 5단"),
        ]),
        ("오늘 처음 배우는 것", ACCENT, GTINT, [
            ("목표 기반 선택", "지표값이 목표와 만나는 지점에서 후보를 고름"),
            ("트레이드오프 정식화", "두 지표의 반대 방향을 한 표·한 차트에"),
            ("재현 패키지", "실행 명령·기록·보고서 관례의 총정리"),
        ]),
        ("오늘 필요 없는 것", MUTED, RGBColor(0xF1,0xF4,0xF6), [
            ("새 문법·새 화면", "모든 도구는 이미 배웠습니다 — 조립만 합니다"),
            ("시뮬레이션", "정상상태 direct로 충분합니다"),
        ]),
    ]
    xw = [(0.55, 4.15), (4.95, 4.35), (9.5, 3.3)]
    for (title, c, tint, items), (x, w) in zip(cols, xw):
        rect(s, x, 1.7, w, 4.6, fill=tint, round_=0.05)
        tx(s, x+0.25, 1.95, w-0.5, 0.4, title, size=15.5, bold=True, color=c)
        bullets(s, x+0.25, 2.5, w-0.45, 3.6, items, size=12.5, gap=9, dot=c)
    note(s, "'새 것 없음'이 마지막 회차의 메시지 — 18회분 전체가 조립과 관례화. 프로젝트 자신감용.")

def s05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 5, "A", "오늘의 결론 미리 보기", "보고서 한 장 분량의 결론 카드")
    rect(s, 0.55, 1.8, 5.0, 3.6, fill=TINT, round_=0.06)
    tx(s, 0.85, 2.05, 4.5, 0.4, "결정", size=14, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.5, 4.5, 1.1, "k = 3", size=52, bold=True, color=INK)
    tx(s, 0.85, 3.75, 4.5, 1.4,
       "대기+서비스 포함 시스템 용량 3명\n(창구 1 + 대기석 2)\n차단확률 0.173442 ≤ 0.20 달성",
       size=13.5, color=TEXT, leading=1.4)
    rows = [
        ["근거", "값(예약 — 12–14장 유도)", "판정"],
        ["k=2 차단확률", "0.262295", "0.20 초과 — 탈락"],
        ["k=3 차단확률", "0.173442", "첫 만족 — 선택"],
        ["k=4 차단확률", "0.121847", "만족하지만 과잉"],
        ["k=3 평균 고객", "1.224932명", "치르는 대가"],
    ]
    tbl(s, 5.95, 1.9, 6.85, rows, col_w=[2.1,3.0,1.75], size=12, row_h=0.56, bold_col0=True)
    tx(s, 5.95, 5.0, 6.85, 1.2,
       "아직 '예약'입니다 — 유도(12–14장)와 실행(33장)을 거쳐 이 카드가\n"
       "확정됩니다. 결론을 먼저 보여주는 이유는 판정의 모양을 알고 출발하기 위해서입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "'결론 먼저'는 설계 보고서 읽기 순서와 같음 — 초록 k=3 카드가 40장(선택 근거 장)의 예고.")

# ---------- B. 핵심 개념 ----------
def s06(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 6, "B", "목표 설정", "측정 가능하지 않으면 목표가 아닙니다")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "설계 목표 (design target)",
        "지표·방향·숫자·단위가 모두 있어야 목표입니다. “차단확률 20% 이하”는\n"
        "“손님들이 많이 안 돌아갔으면 좋겠다”와 다르게 검증 가능합니다 —\n"
        "어떤 실행값과 비교할지가 목표 자체에 적혀 있습니다.",
        formula="P{#buffer=k} = π_k ≤ 0.20")
    rows = [
        ["목표 문장", "측정", "검증"],
        ["차단확률 20% 이하", "metric full (π_k)", "실행값 ≤ 0.20"],
        ["(비교) 매출 손실 최소", "π_k × 고객단가", "비용 모델 필요 — 43장 한계"],
        ["(비교) 줄 짧게", "E{#buffer}", "목표치 미정 — 후보로만"],
    ]
    tbl(s, 7.15, 1.95, 5.75, rows, col_w=[2.0,1.9,1.85], size=11.5, row_h=0.62, bold_col0=True)
    rect(s, 0.55, 4.35, 12.25, 1.35, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.55, 11.7, 1.0,
       "0.20은 어디서 오나 — 예시 목표입니다(계획서 ‘예시 차단 확률 목표’). 실무에서는 SLA·고객 불만 데이터·손실 원가가\n"
       "목표를 줍니다. 숫자의 출처를 못 대는 목표는 협상 대상이 아니라 소망입니다 — 보고서에 출처를 적습니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "'목표도 모델링 대상' — 17회차 7장(질문 다듬기)의 목표 버전. SLA 99%(17회차 39장)와 같은 족속의 숫자.")

def s07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 7, "B", "후보 집합 — k=1..4", "무한한 선택지를 네 개로 줄입니다")
    rows = [
        ["후보", "구성", "직감", "왜 포함했나"],
        ["k=1", "창구만", "차단 클 것", "최소 비용의 기준점"],
        ["k=2", "창구+대기1", "애매", "기존 시스템(15–16회차 기준)"],
        ["k=3", "창구+대기2", "가능성", "예비 계산상 목표 근처(12장)"],
        ["k=4", "창구+대기3", "넉넉", "여유 검증 — 과잉 경계선"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[0.9,2.0,1.6,3.6], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 5.0, 12.0, 1.6, [
        ("후보 축소의 논리", "π 공식으로 k별 차단을 미리 계산해 보니 0.44·0.26·0.17·0.12 — 목표 0.20을 경계로 k=3·4만 만족"),
        ("왜 k=5 이상은 안 보나", "이미 만족한 뒤의 후보는 비용만 늘립니다 — 선택 문제는 '충분'에서 멈춥니다"),
    ], size=13, gap=8)
    note(s, "'무한 후보 → 유한 후보' 압축이 설계의 절반. 15회차 42장·16회차 33장의 계산이 여기서 절약으로 작동.")

def s08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 8, "B", "선택 기준 — 목표를 만족하는 최소 k", "충분함에서 멈추는 원칙")
    def_card(s, 0.55, 1.75, 6.3, 2.3, "최소 충족 원칙 (minimal feasibility)",
        "목표를 만족하는 후보 중 가장 작은 것을 고릅니다. 그 이상은 과잉 설계 —\n"
        "더 큰 용량은 차단을 조금 더 줄이지만 공간·평균 대기·유지 비용을\n"
        "확실하게 늘립니다.",
        formula="k* = min { k : π_k ≤ 목표 }")
    rows = [
        ["판정", "k=2", "k=3", "k=4"],
        ["π_k", "0.262295", "0.173442", "0.121847"],
        ["≤ 0.20 ?", "아니오", "예", "예"],
        ["최소인가", "—", "예 ← 선택", "아니오"],
    ]
    tbl(s, 7.15, 1.95, 5.75, rows, col_w=[1.6,1.4,1.4,1.4], size=12, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.35, 12.25, 1.35, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.55, 11.7, 1.0,
       "주의 — '최소'는 목표가 신뢰할 만할 때의 원칙입니다. λ가 불확실하거나 목표에 여유가 필요하면(17회차 SLA 사례)\n"
       "k=4의 여유(0.1218)가 보험일 수 있습니다 — 그 판단은 민감도 분석(16회차 도구)의 몫입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "판정 표(오른쪽)가 36장 선택 근거 장의 본문. '최소 원칙 vs 여유' 긴장을 미리 언급해 두면 39장이 자연스러움.")

def s09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 9, "B", "트레이드오프의 두 축", "한쪽을 줄이면 다른 쪽이 늘어납니다")
    rect(s, 0.55, 1.85, 5.95, 2.6, fill=ATINT, round_=0.06)
    tx(s, 0.85, 2.08, 5.4, 0.4, "축 1 — 차단확률 (손실 비용)", size=14.5, bold=True, color=AMBER)
    tx(s, 0.85, 2.55, 5.45, 1.7,
       "줄어드는 것 — 돌아가는 손님, 놓치는 매출\n"
       "k가 커질수록 단조 감소(0.44 → 0.12)\n\n"
       "측정 — metric full π_k",
       size=13, color=TEXT, leading=1.4)
    rect(s, 6.8, 1.85, 5.95, 2.6, fill=TINT, round_=0.06)
    tx(s, 7.1, 2.08, 5.4, 0.4, "축 2 — 평균 고객 (공간·대기 비용)", size=14.5, bold=True, color=PRIMARY)
    tx(s, 7.1, 2.55, 5.45, 1.7,
       "늘어나는 것 — 매장 안 인원, 대기 공간,\n체류 시간(0.44명 → 1.56명)\n\n"
       "측정 — metric nq E{#buffer}",
       size=13, color=TEXT, leading=1.4)
    rect(s, 0.55, 4.75, 12.25, 1.4, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 0.85, 4.95, 11.7, 1.1,
       "두 축은 항상 반대 방향 — 용량 선택은 이 교환 위에서 목표가 허용한 가장 싼 점을 고르는 일입니다.\n"
       "그래서 결과 표(33장)와 차트(34–35장)가 지표 하나짜리가 아니라 짝으로 되어 있습니다.",
       size=13, color=TEXT, leading=1.4)
    note(s, "'차단↓ = 평균↑' 그림 한 장 — 16회차 33장 불릿의 정식화. 18회차 선택이 두 축을 모두 보는 이유.")

def s10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 10, "B", "조건 명시의 원칙", "결론은 조건 안에서만 참입니다")
    rows = [
        ["고정 조건", "값", "바뀌면?"],
        ["도착률 λ", "0.8/h (delay 1.25h)", "π 비율 전체 재계산"],
        ["서비스율 μ", "1/h (delay 1h)", "ρ 변화 — 16회차 실험 B"],
        ["서버 수", "1 (단일 서버)", "M/M/2 — 구조 재설계"],
        ["분포 가정", "지수(무기억)", "비지수면 π 공식 무효"],
    ]
    tbl(s, 0.55, 1.95, 7.6, rows, col_w=[1.9,2.5,3.2], size=12, row_h=0.52, bold_col0=True)
    rect(s, 8.45, 1.95, 4.35, 3.2, fill=GTINT, round_=0.05)
    tx(s, 8.7, 2.2, 3.85, 0.4, "보고서의 전제 조건 문장", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.7, 2.65, 3.9, 2.3,
       "“본 결론(k=3)은 λ=0.8/h,\nμ=1/h, 단일 서버, 지수\n가정에서 유효하다.”\n\n"
       "한 문장이면 충분합니다 —\n단 이 문장 없이는 결론이\n과장이 됩니다(17회차 43장).",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.35, 7.6, 0.9,
       "λ가 바뀌는 시나리오는 오늘의 예측 문제(16장)와 F섹션(42장)에서 직접 계산합니다 —\n"
       "조건 명시는 '경고 문구'가 아니라 다음 실험의 설계서입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "17회차 43장(한계)의 조건 명시 버전 — 42장에서 λ×2 시나리오로 내용을 채움. '조건=다음 질문' 프레임.")

# ---------- C. 기초·손계산 ----------
def s11(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 11, "C", "시스템·질문 최종 정의", "15회차 모델, 설계 질문으로 재장전")
    rect(s, 0.55, 1.8, 4.3, 3.3, fill=TINT, round_=0.05)
    tx(s, 0.85, 2.05, 3.8, 0.4, "시스템 (15회차와 동일)", size=14, bold=True, color=PRIMARY)
    tx(s, 0.85, 2.55, 3.75, 2.4,
       "계산대 1개, 손님 평균 1.25h 간격,\n계산 1h — ρ = 0.8.\n\n"
       "질문 —\n“차단확률을 0.20 이하로\n유지하는 최소 용량 k는?”\n\n후보 k = 1, 2, 3, 4.",
       size=13, color=TEXT, leading=1.4)
    rows = [
        ["단계", "오늘의 수행", "근거 회차"],
        ["모델", "mm12 복사 → k=3,4 제작", "15회차"],
        ["보상", "metric 3개 재사용(full·nq·busy)", "15·8회차"],
        ["검산", "π 비율로 k=1..4 전부 예측", "15·16회차"],
        ["해석", "목표 판정·트레이드오프·선택", "17회차 뼈대"],
        ["한계", "조건 명시·λ 시나리오·재현", "17회차 + 오늘"],
    ]
    tbl(s, 5.3, 1.95, 7.5, rows, col_w=[1.2,4.2,2.1], size=12, row_h=0.5, bold_col0=True)
    tx(s, 5.3, 5.15, 7.4, 0.6,
       "뼈대 5단(17회차 6장)에 오늘 내용을 끼운 지도입니다 — 왼쪽의 질문 문장이\n보고서 첫 줄이 됩니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "'같은 모델, 다른 질문' — 15회차는 π가 궁금했고 오늘은 π와 목표의 비교가 궁금. 질문이 도구 사용을 결정.")

def s12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 12, "C", "π 비율 — k별 계산표", "분모의 등비합이 전부입니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["k", "비율 (1 : ρ : … : ρᵏ)", "분모 Σ", "π_k", "E{#buffer}", "busy"],
        ["1", "1 : 0.8", "1.8", "0.444444", "0.444444", "0.444444"],
        ["2", "1 : 0.8 : 0.64", "2.44", "0.262295", "0.852459", "0.590164"],
        ["3", "… : 0.512", "2.952", "0.173442", "1.224932", "0.661247"],
        ["4", "… : 0.4096", "3.3616", "0.121847", "1.563065", "0.702523"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[0.5,2.9,1.0,1.6,1.7,1.5], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.95, 12.0, 1.7, [
        ("계산 법칙", "분모 = 이전 분모 + ρᵏ — 2.44+0.512=2.952, +0.4096=3.3616 (누적만 하면 됩니다)"),
        ("k=3·4 상세", "E = 3.616/2.952 = 1.224932, 5.2544/3.3616 = 1.563065 · busy = 1.952/2.952, 2.3616/3.3616"),
        ("15·16회차 회수", "k=1·2·3의 값은 이미 검증된 기준값 — 오늘은 k=4가 처음 계산하는 값"),
    ], size=12.5, gap=8)
    note(s, "누적 분모 계산을 칠판에서 — π_k는 ρᵏ/분모. k=4의 E 계산(5.2544)은 학생 실습으로 돌려도 좋음.")

def s13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 13, "C", "목표 판정 — 손으로 먼저", "유도만으로 선택이 거의 끝납니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["k", "π_k (기준값)", "≤ 0.20 ?", "판정"],
        ["1", "0.444444", "아니오 (2.2배 초과)", "탈락"],
        ["2", "0.262295", "아니오 (1.3배 초과)", "탈락 — 현행 수준"],
        ["3", "0.173442", "예 (13% 여유)", "선택 후보"],
        ["4", "0.121847", "예 (39% 여유)", "과잉 후보"],
    ]
    tbl(s, 0.55, 2.0, 7.4, rows, col_w=[0.6,2.0,2.6,2.2], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 8.25, 2.0, 4.55, 3.2, fill=GTINT, round_=0.05)
    tx(s, 8.5, 2.25, 4.05, 0.4, "유도의 힘", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.5, 2.7, 4.1, 2.4,
       "k=3이 첫 만족 — 실행 전에\n선택이 사실상 확정됩니다.\n\n"
       "실행(33장)은 이 판정표의\n확인 절차입니다. 모델이 답을\n'새다'는 말의 의미 — 공식이\n먼저, 실행이 검증.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.15, 7.4, 1.0,
       "경계의 의미 — 0.2623과 0.1734 사이(0.20)에 목표가 있으므로 k=3이 '최소'입니다.\n"
       "목표가 0.15였다면? (0.1734>0.15 → k=4 필요) — 목표가 움직이면 답이 움직입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "'목표가 움직이면 답이 움직인다' — 42장 λ 시나리오의 예고. 판정 표 형식이 run_sample extra_check와 동일(30장).")

def s14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 14, "C", "대가 계산 — 무엇을 감수하는가", "선택은 얻음과 잃음의 문장입니다")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["k", "차단 (얻음)", "평균 고객 (대가)", "처리율", "읽기"],
        ["2 → 3", "0.2623 → 0.1734", "0.852 → 1.225명", "0.590 → 0.661", "대기석 1개의 값"],
        ["3 → 4", "0.1734 → 0.1218", "1.225 → 1.563명", "0.661 → 0.703", "여유를 사는 값"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[1.2,2.5,2.6,2.0,3.9], size=12, row_h=0.6, bold_col0=True)
    bullets(s, 0.62, 4.35, 12.0, 1.8, [
        ("k=3의 대가", "평균 고객 0.852→1.225명 (+44%) — 대기 공간 1석과 그 안의 체류가 늘어납니다"),
        ("k=4를 안 고르는 이유", "차단 개선 −0.052(이미 만족한 아래로) vs 평균 +0.34명·공간 1석 — 목표가 요구하지 않음"),
        ("처리율의 안정감", "k를 늘릴수록 λ=0.8에 접근 — 수입 관점의 개선은 있지만 목표(차단)가 기준이므로 보조 지표"),
    ], size=12.5, gap=8)
    note(s, "'얻음·대가' 프레임이 보고서의 선택 근거 문단. 처리율은 목표가 아니라 부수 효과로 위치시키기.")

def s15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 15, "C", "선택 논리 정리", "네 문장으로 쓰는 결론")
    steps_calc(s, 0.55, 2.15, 6.0, [
        ("후보 평가", "k=1..4의 π_k 계산 —\n공식 하나로 전부 (12장)"),
        ("목표 판정", "0.20 기준: 불만족·불만족·\n만족·만족 (13장)"),
        ("최소 선택", "만족 중 최소 = k=3\n— 과잉 설계 회피 (8장)"),
        ("대가 명시", "평균 1.225명·공간 2석 —\n트레이드오프 보고 (14장)"),
    ], gap=1.02)
    rect(s, 6.95, 2.15, 5.9, 2.2, fill=TINT, round_=0.06)
    tx(s, 7.2, 2.38, 5.4, 0.4, "보고서 결론 문단(초안)", size=14, bold=True, color=PRIMARY)
    tx(s, 7.2, 2.85, 5.45, 1.4,
       "“차단확률 목표 0.20에 대해 k=2는\n0.2623으로 미달, k=3은 0.1734로\n달성한다. 따라서 최소 용량 k=3을\n선택하며, 평균 고객 1.22명을 감수한다.”",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 6.95, 4.6, 5.9, 1.3,
       "이 네 문장에 숫자·근거가 전부 들어 있습니다 — 실행값(33장)으로\n소수점 자릿수만 갱신하면 보고서 완성입니다.\n"
       "문장 먼저, 그림·표는 문장을 받치는 역할.",
       size=12.5, color=MUTED, leading=1.35)
    note(s, "'문장 먼저' 원칙 — 표를 다 만들고 문장을 못 쓰는 보고서가 흔함. 45장 보고서 관례와 연결.")

def s16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 16, "C", "예측 문제 — 손님이 2배로 늘면", "조건이 바뀌면 답을 다시 골라야 합니다")
    chip(s, 0.55, 1.7, "예측")
    tx(s, 0.55, 2.3, 12.2, 1.0,
       "Q. 도착률이 λ=0.8 → 1.6/h로 두 배가 되면(ρ=1.6) 방금 고른 k=3은\n여전히 목표(≤ 0.20)를 만족할까요?",
       size=20, bold=True, color=INK, leading=1.3)
    rect(s, 0.55, 3.9, 12.2, 1.4, fill=ATINT, round_=0.05)
    tx(s, 0.85, 4.12, 11.6, 1.0,
       "힌트 — 비율은 (1 : 1.6 : 2.56 : 4.096 : 6.5536). 분모 k=3은 1+1.6+2.56+4.096 = 9.256.\n"
       "π₃ = 4.096/9.256를 계산해 0.20과 비교하세요. k=4(분모 15.8096)도 함께 계산해 보세요.",
       size=14.5, color=TEXT, leading=1.35)
    tx(s, 0.55, 5.7, 12.2, 0.8,
       "계산과 결론은 42장에서 회수합니다 — 지금 적어둔 예측이 k=3 선택의 '유효 기간'을 결정합니다.",
       size=13.5, color=MUTED)
    note(s, "정답 — k=3: 0.4425, k=4: 0.4145, 어느 k도 실패(k→∞ 극한 (ρ−1)/ρ=0.375). '용량 늘리기'로는 못 채우는 목표 — μ·λ 관리 필요.")

def s17(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 17, "C", "왜 k=5 이상은 계산하지 않았나", "후보 집합 설계의 변호")
    rows = [
        ["질문", "답", "근거"],
        ["k=5의 차단은?", "0.0888 (계산 가능)", "공식상 문제없음 — 분모 3.68928"],
        ["그럼 왜 후보가 아닌가?", "k=4가 이미 만족 — k=5는 목표 여유만 늘림", "최소 충족 원칙(8장)"],
        ["언제 다시 보나?", "목표가 0.10으로 강화되거나 λ가 오르면", "16장 시나리오"],
    ]
    tbl(s, 0.55, 2.0, 12.2, rows, col_w=[3.2,5.2,3.8], size=12, row_h=0.6, bold_col0=True)
    tx(s, 0.55, 4.3, 12.2, 0.5, "후보 집합은 질문의 일부입니다 — 무엇을 '안 볼지'도 설계 결정이고 기록에 남깁니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 4.9, 12.2, 1.3,
       "주의 있는 반례 — λ가 2배인 시나리오(16장)에서는 k=4까지 전부 실패하므로 후보 집합이 'k 더 큰 쪽'이 아니라\n"
       "'μ 올리기·λ 관리'로 바뀝니다. 후보 집합은 조건이 바뀌면 다시 설계합니다 — 이것이 42장이 하는 일입니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "k=5는 0.32768/3.68928=0.0888 — 계산 가능하지만 후보가 아닌 이유(이미 만족)가 본문. 후보 제한도 기록 대상.")

def s18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 18, "C", "보고서 뼈대 — 4–6쪽", "마지막 회차의 산출물 양식")
    rows = [
        ["쪽", "절", "내용", "오늘 덱 근거"],
        ["1", "질문·목표", "차단 ≤ 0.20, 후보 k=1..4", "6·7장"],
        ["2", "모델·설정", "net 그림·파라미터·조건", "11·20–27장"],
        ["3", "검산", "π 비율 표·합 1·처리율 두 경로", "12·38장"],
        ["4", "결과", "4행 비교표·차트 2개", "33–35장"],
        ["5", "선택·트레이드오프", "k=3 근거·대가 서술", "36·39장"],
        ["6", "한계·재현", "조건 명시·실행 명령·파일", "41·45장"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[0.5,2.4,5.1,4.2], size=11.5, row_h=0.5, bold_col0=True)
    tx(s, 0.55, 5.6, 12.2, 0.9,
       "4–6쪽은 연구 트랙 8회차의 재현 보고서 규모 — 코드·실행 명령·결과·보고서·발표의 세트 중 보고서 몫입니다.\n"
       "오늘 덱의 장 번호가 그대로 목차가 되는 것을 확인하세요 — 이것이 '덱=보고서 초안'의 의미입니다.",
       size=13, color=MUTED, leading=1.35)
    note(s, "덱-보고서 대응표 — 과제가 '덱 다시 읽으며 조립'이 되는 구조. 50장(마지막)이 이 표의 요약을 재탕.")

def s19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 19, "C", "종이 체크리스트", "Mercury를 켜기 전 마지막 확인")
    chip(s, 0.55, 1.62, "기준값")
    rows = [
        ["항목", "상태", "비고"],
        ["목표 문장", "π_k ≤ 0.20 확정", "지표·단위 포함(6장)"],
        ["후보 4종 계산", "완료 — 0.4444·0.2623·0.1734·0.1218", "12장 표"],
        ["선택 예약", "k=3 (최소 충족)", "13장 판정"],
        ["λ×2 예측", "메모 완료", "16장 — 42장 회수"],
        ["실행 재료", "mm13(기존)·mm14(신규)", "20장부터"],
    ]
    tbl(s, 0.55, 2.0, 7.6, rows, col_w=[2.1,3.6,2.9], size=11.5, row_h=0.52, bold_col0=True)
    rect(s, 8.45, 2.0, 4.35, 3.3, fill=GTINT, round_=0.05)
    tx(s, 8.7, 2.25, 3.85, 0.4, "오늘의 새 계산", size=13.5, bold=True, color=GREEN_D)
    tx(s, 8.7, 2.7, 3.9, 2.45,
       "k=1·2·3 — 15·16회차가 이미\n실행·검증한 값의 재인용.\n\n"
       "k=4 — 오늘 처음 계산하고\n처음 실행하는 유일한 후보\n(0.121847 / 1.563065 / 0.702523).\n\n실행의 4분의 3은 기록 재사용.",
       size=12.5, color=TEXT, leading=1.4)
    tx(s, 0.55, 5.5, 7.6, 0.8,
       "실험 재현성의 힘 — 예측·모델·기록이 이미 있으므로 오늘의 새 부담은 파일 하나입니다.",
       size=13, color=MUTED)
    note(s, "'새 것은 k=4뿐' — 18회차가 가벼운 이유이자 과정 설계(기록 축적)의 결실을 보여주는 장.")

# ---------- D. 설계·모델 만들기 ----------
def s20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 20, "D", "만들기 로드맵", "15회차 파일 하나 복사로 시작")
    steps = [("복사", "mm12.mry →\nmm14.mry (k=4)", None),
             ("숫자 2곳", "free tokens=4,\nP{#buffer=4}", None),
             ("태그", "RESULT,mm14", None),
             ("실행", "run_sample.py에\n모델 추가", None)]
    for i, (t, d, _) in enumerate(steps):
        x = 0.55 + i*3.15
        rect(s, x, 2.3, 2.9, 1.75, fill=TINT, round_=0.08)
        badge(s, x+1.17, 2.5, i+1, fill=PRIMARY, size=16)
        tx(s, x+0.1, 3.08, 2.7, 0.35, t, size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)
        tx(s, x+0.1, 3.42, 2.7, 0.6, d, size=10.5, color=MUTED, align=PP_ALIGN.CENTER, leading=1.15)
        if i < 3:
            arrow(s, x+2.92, 3.2, x+3.14, 3.2, color=PRIMARY, w=2.0)
    tx(s, 0.55, 4.5, 12.2, 0.5,
       "mm13(k=3)은 16회차에 이미 있습니다 — 오늘 만드는 것은 mm14(k=4) 하나뿐입니다.",
       size=14, bold=True, color=INK)
    tx(s, 0.55, 5.1, 12.2, 0.9,
       "조작 4단계가 전부 15회차 27장 diff 절차의 반복 — 종합 예제 ②의 만들기는 '기록 자산의 재활용'입니다.\n"
       "GUI 사용자도 같습니다 — Place Properties의 Marking과 metric 식 두 곳만 고칩니다.",
       size=13, color=MUTED, leading=1.3)
    note(s, "'새 파일 하나'가 18회차 만들기의 전부 — 시간이 남으면 Experiment(29장) 시연에 배분.")

def s21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 21, "D", "후보 모델 4종 — 총람", "네 파일, 차이는 두 칸씩")
    rows = [
        ["모델", "free 토큰(k)", "metric full 식", "태그", "출처"],
        ["mm11", "1", "P{#buffer=1}", "mm11", "15회차"],
        ["mm12", "2", "P{#buffer=2}", "mm12", "15회차(기준)"],
        ["mm13", "3", "P{#buffer=3}", "mm13", "16회차"],
        ["mm14", "4", "P{#buffer=4}", "mm14", "★ 오늘 신규"],
    ]
    tbl(s, 0.55, 1.95, 12.2, rows, col_w=[1.6,1.9,2.4,1.5,2.2], size=12.5, row_h=0.56, bold_col0=True)
    bullets(s, 0.62, 4.9, 12.0, 1.6, [
        ("구조 100% 동일", "place 3·즉시 2·timed 2·억제 1·metric 3 — 네 파일 모두 같은 net입니다"),
        ("nq·busy는 k 불문 동일 식", "E{#buffer}·P{#buffer>0} — k가 들어가지 않으므로 고칠 필요 없음(15회차 27장)"),
    ], size=13, gap=8)
    note(s, "'차이는 두 칸' 표 — 파일 관리의 단순함이 곧 실험 관리의 안전함. k 표기 실수(식만 바꾸고 토큰 안 바꿈) 경계는 24장.")

def s22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 22, "D", "k 변경 조작 — Place Properties", "Marking 칸 하나가 용량입니다")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig49_place_props.png", 0.7, 2.05, 5.4, 3.7)
    tx(s, 0.7, 5.9, 5.4, 0.3, "Place Properties — free의 Marking에 4 입력 (매뉴얼 Figure 49)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["확인 질문", "mm14에서의 답"],
        ["free 초기 토큰?", "4"],
        ["buffer·generated?", "0 (기본)"],
        ["억제 arc 대상?", "free (그대로)"],
        ["저장 전 체크?", "marking 표기 (0,4,0)"],
    ]
    tbl(s, 6.6, 2.15, 6.25, rows, col_w=[2.6,3.65], size=12, row_h=0.56, bold_col0=True)
    tx(s, 6.6, 5.15, 6.25, 1.2,
       "16회차 진단의 교훈 — 저장 직전 marking 확인은 10초 짜리 습관입니다.\n"
       "free=0 사고(만원 0, 처리율 0)는 이 칸 하나에서 시작했습니다.",
       size=13, color=TEXT, leading=1.35)
    note(s, "fig49 재사용 3회째(15·16·18) — 이 창이 과정에서 가장 많이 열리는 속성창임이 절로 드러남.")

def s23(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 23, "D", "Definitions — K로 변수화", "후보 스윕의 재료 (강사 시연)")
    chip(s, 0.55, 1.62, "화면")
    img_h(s, f"{FIG}/fig56_definition_props.png", 0.7, 2.0, 4.7, 3.1)
    tx(s, 0.7, 5.2, 4.7, 0.3, "Definition Properties (매뉴얼 Figure 56)",
       size=10.5, color=MUTED, align=PP_ALIGN.CENTER)
    rows = [
        ["정의", "기본값", "스윕 범위", "metric 참조"],
        ["K (용량)", "2", "1 → 4 (step 1)", "marking=K, P{#buffer=K}"],
    ]
    tbl(s, 5.85, 2.0, 7.0, rows, col_w=[1.5,1.2,1.9,2.7], size=11.5, row_h=0.6, bold_col0=True)
    tx(s, 5.85, 3.55, 7.0, 1.6,
       "free marking=K, metric full 식=P{#buffer=K}로 두면 k 네 종을 파일 없이\n돌릴 수 있습니다 — 15회차 25장 약속의 완결입니다.\n\n"
       "CLI 기록은 값 4개를 직접 적은 파일 4통(mm11..mm14) — 기록과\n실험의 역할 분담(16회차 25장과 동일).",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "Definitions 경로가 3회차에 걸쳐 완성되는 이야기(9 소개→15 약속→16 재료→18 완결) — 구두 정리 포인트.")

def s24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 24, "D", "metric 식 k별 변경", "full의 k만 바꿉니다")
    rows = [
        ["metric", "mm12", "mm14", "변경?"],
        ["full", "P{#buffer=2}", "P{#buffer=4}", "예 — 만원의 정의"],
        ["nq", "E{#buffer}", "E{#buffer}", "아니오"],
        ["busy", "P{#buffer>0}", "P{#buffer>0}", "아니오"],
    ]
    tbl(s, 0.55, 1.95, 7.4, rows, col_w=[1.2,2.1,2.1,2.0], size=12.5, row_h=0.56, bold_col0=True)
    rect(s, 0.55, 4.3, 7.4, 1.55, fill=ATINT, round_=0.05)
    tx(s, 0.8, 4.5, 6.9, 1.2,
       "흔한 실수 — 토큰만 4로 바꾸고 식을 P{#buffer=2}로 남기면, k=4 모델에서\n'만원'(=buffer=4)이 아니라 '2명 상태'의 확률을 츕니다. 값이 그럴듯하게 나와\n발견이 늦습니다 — 16회차 카탈로그의 마지막 행(식·토큰 불일치)입니다.",
       size=12.5, color=TEXT, leading=1.35)
    rect(s, 8.25, 1.95, 4.55, 3.55, fill=WHITE, line=LINE, lw=1.2, round_=0.05)
    tx(s, 8.5, 2.2, 4.05, 0.4, "Expression 고치는 곳", size=13.5, bold=True, color=PRIMARY)
    tx(s, 8.5, 2.65, 4.1, 2.7,
       "GUI — metric 더블클릭 → Expression\n편집(8회차 관례)\n\nCLI — metric full 줄의\nexpression=\"P{#buffer=4}\"\n한 곳 (다음 장 전문)\n\n저장 후 결과(33장)에서\n0.121847이 나오는지로 확인.",
       size=12.5, color=TEXT, leading=1.4)
    note(s, "이 오류의 무서운 점 — k=4 모델에서 P{#buffer=2}=0.64/3.3616=0.190386이 '만원 확률'로 잘못 보고됨(옳은 값 0.121847). 12장 기준값 대조표가 유일하게 잡아줌.")

def s25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    header(s, 25, "D", ".mry 전문 — mm14.mry", "오늘의 유일한 신규 파일")
    chip(s, 0.55, 1.62, "모식도")
    code_block(s, 0.55, 2.05, 7.9, 4.55, [
        [("SPN MM14 {", "E8EDF2")],
        [(" place buffer;", "E8EDF2")],
        [(" place free(tokens=4);", "7FD1A8")],
        [(" place generated;", "E8EDF2")],
        [(" immediateTransition enter(inputs=[generated,free],", "E8EDF2")],
        [("   outputs=[buffer]);", "E8EDF2")],
        [(" immediateTransition loss(inputs=[generated],", "E8EDF2")],
        [("   inhibitors=[free]);", "E8EDF2")],
        [(" timedTransition generate(outputs=[generated], delay=1.25);", "E8EDF2")],
        [(" timedTransition service(inputs=[buffer], outputs=[free], delay=1);", "E8EDF2")],
        [(" metric full = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#buffer=4}\");", "7FD1A8")],
        [(" metric nq = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"E{#buffer}\");", "E8EDF2")],
        [(" metric busy = stationaryAnalysis(method=\"direct\",", "E8EDF2")],
        [("   expression=\"P{#buffer>0}\");", "E8EDF2")],
        [("}", "E8EDF2")],
        [("main { ... println(\"RESULT,mm14,0,\"..f..\",\"..n..\",\"..b); }", "8FA8BC")],
    ], size=10, title="models/mm14.mry (main 요약 표기)")
    tx(s, 8.75, 2.2, 4.05, 4.2,
       "15회차 26장(mm11)과 비교 —\n\n"
       "•  다른 줄: free(tokens=4),\n    P{#buffer=4}, 태그 mm14\n"
       "•  같은 줄: 나머지 전부\n\n"
       "k 시리즈의 네 번째 벽돌 —\n이 파일 하나가 오늘 만들기의\n전부입니다(19장).",
       size=12.5, color=TEXT, leading=1.45)
    note(s, "전문 공개로 '누구나 따라 만들 수 있음' 입증 — 재현 패키지(45장)의 실물 자산.")
