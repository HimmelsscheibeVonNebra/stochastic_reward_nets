# -*- coding: utf-8 -*-
"""공통 빌드 헬퍼 — lectures/common. 1회차 deck_lib을 기반으로 회차 공용 컴포넌트 추가.

각 회차의 deck 빌드 스크립트는 import 전에 set_deck()으로 회차 문구·총 장수를 지정한다.
"""
import math
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from PIL import Image

# ---------- 팔레트 ----------
BG      = RGBColor(0xF7, 0xF8, 0xFA)   # 라이트 배경
INK     = RGBColor(0x0F, 0x1E, 0x2E)   # 다크 배경/제목
PRIMARY = RGBColor(0x0F, 0x4C, 0x5C)   # 페트롤(구조색)
PRIM_D  = RGBColor(0x0A, 0x35, 0x42)
ACCENT  = RGBColor(0x1F, 0x9D, 0x55)   # 활성 전이 그린
AMBER   = RGBColor(0xB4, 0x6A, 0x0A)   # 예측/기준값
TEXT    = RGBColor(0x1A, 0x24, 0x30)
MUTED   = RGBColor(0x5B, 0x6B, 0x7A)
LINE    = RGBColor(0xD8, 0xDE, 0xE4)
WHITE   = RGBColor(0xFF, 0xFF, 0xFF)
TINT    = RGBColor(0xEC, 0xF2, 0xF3)   # 연한 페트롤 틴트
GTINT   = RGBColor(0xE8, 0xF5, 0xEE)   # 연한 그린 틴트
ATINT   = RGBColor(0xFA, 0xF0, 0xDF)   # 연한 앰버 틴트
CODE_BG = RGBColor(0x12, 0x22, 0x33)

F  = "Apple SD Gothic Neo"   # 한글/본문
FM = "Menlo"                 # 코드/터미널

W, H = 13.333, 7.5

# ---------- 텍스트 ----------
def set_font(run, size=14, bold=False, color=TEXT, font=F, italic=False):
    run.font.size = Pt(size); run.font.bold = bold; run.font.italic = italic
    run.font.color.rgb = color; run.font.name = font
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        e = rPr.find(qn(tag))
        if e is None:
            e = rPr.makeelement(qn(tag), {}); rPr.append(e)
        e.set("typeface", font)

def tx(slide, x, y, w, h, lines, size=14, color=TEXT, bold=False, font=F,
       align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, leading=1.0, space_after=0, wrap=True):
    """lines: str 또는 [(text,{opts}), ...] (한 문단) 또는 [[...],[...]] (여러 문단)"""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = wrap
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    if isinstance(lines, str): lines = [[(lines, {})]]
    elif lines and isinstance(lines[0], tuple): lines = [lines]
    for i, para in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if leading != 1.0: p.line_spacing = leading
        if space_after: p.space_after = Pt(space_after)
        for text, o in para:
            r = p.add_run(); r.text = text
            set_font(r, size=o.get("size", size), bold=o.get("bold", bold),
                     color=o.get("color", color), font=o.get("font", font),
                     italic=o.get("italic", False))
    return box

def bullets(slide, x, y, w, h, items, size=15, gap=8, color=TEXT, dot=PRIMARY, lead_bold=True):
    """items: [(리드어, 설명)] → '· 리드어  설명' 형태 문단들"""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, (lead, desc) in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap); p.line_spacing = 1.06
        r0 = p.add_run(); r0.text = "•  "
        set_font(r0, size=size, bold=True, color=dot)
        if lead:
            r1 = p.add_run(); r1.text = lead + "  "
            set_font(r1, size=size, bold=lead_bold, color=color)
        if desc:
            r2 = p.add_run(); r2.text = desc
            set_font(r2, size=size, color=MUTED if lead_bold else color)
    return box

# ---------- 헤더/푸터/칩 ----------
SEC = {"A": "도입", "B": "핵심 개념", "C": "기초·손계산", "D": "설계",
       "E": "Mercury 모델 만들기", "F": "실행과 결과", "G": "비교·확장", "H": "마무리"}
TOTAL = 50
RUN_TITLE = "1회차 · 첫 Petri net"

def set_deck(run_title, total=None, sec=None):
    """deck 빌드 시작 시 회차 문구·총 장수(·섹션명) 지정."""
    global RUN_TITLE, TOTAL, SEC
    RUN_TITLE = run_title
    if total is not None: TOTAL = total
    if sec is not None: SEC = sec

def header(slide, n, sec, title, sub=None):
    tx(slide, 0.55, 0.34, 9.5, 0.3, f"SRN · MERCURY 실습 — {RUN_TITLE}",
       size=11, bold=True, color=PRIMARY)
    tx(slide, 0.55, 0.62, 10.8, 0.62, title, size=27, bold=True, color=INK)
    if sub:
        tx(slide, 0.55, 1.24, 11.2, 0.3, sub, size=13, color=MUTED)
    tx(slide, 11.3, 0.38, 1.5, 0.28, f"{n:02d} / {TOTAL}", size=11, bold=True, color=MUTED,
       align=PP_ALIGN.RIGHT)
    tx(slide, 10.0, 0.66, 2.8, 0.26, SEC[sec], size=11, color=MUTED, align=PP_ALIGN.RIGHT)

def footer(slide, text, y=7.08):
    tx(slide, 0.55, y, 12.2, 0.28, text, size=10, color=MUTED)

CHIP = {
    "모식도":     (TINT,   PRIMARY, "개념용 모식도"),
    "화면":       (PRIMARY, WHITE,  "Mercury 실제 화면"),
    "실행값":     (GTINT,  RGBColor(0x14, 0x6A, 0x3A), "실제 실행값 · Mercury 6.2 CLI"),
    "기준값":     (ATINT,  AMBER,  "손계산 · 해석 기준값"),
    "예측":       (WHITE,  AMBER,  "예측 문제"),
}
def chip(slide, x, y, kind):
    fill, fg, label = CHIP[kind]
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(2.95), Inches(0.32))
    box.adjustments[0] = 0.5
    box.fill.solid(); box.fill.fore_color.rgb = fill
    box.line.color.rgb = PRIMARY if kind == "예측" else fill; box.line.width = Pt(1)
    box.shadow.inherit = False
    tf = box.text_frame; tf.margin_left = tf.margin_right = Inches(0.08); tf.margin_top = tf.margin_bottom = 0
    tf.word_wrap = False
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label
    set_font(r, size=10.5, bold=True, color=fg)
    return box

# ---------- 도형 ----------
def rect(slide, x, y, w, h, fill=WHITE, line=None, lw=1.0, round_=None, shadow=False):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if round_ is not None else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    if round_ is not None: shp.adjustments[0] = round_
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None: shp.line.fill.background()
    else: shp.line.color.rgb = line; shp.line.width = Pt(lw)
    shp.shadow.inherit = False
    return shp

def circle(slide, cx, cy, d, fill=WHITE, line=PRIMARY, lw=2.0):
    shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - d/2), Inches(cy - d/2), Inches(d), Inches(d))
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None: shp.line.fill.background()
    else: shp.line.color.rgb = line; shp.line.width = Pt(lw)
    shp.shadow.inherit = False
    return shp

def arrow(slide, x1, y1, x2, y2, color=PRIMARY, w=2.0, dash=None):
    con = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    con.line.color.rgb = color; con.line.width = Pt(w)
    con.shadow.inherit = False
    if dash:
        con.line.dash_style = dash
    ln = con.line._get_or_add_ln()
    tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
    ln.append(tail)
    return con

def line(slide, x1, y1, x2, y2, color=PRIMARY, w=2.0, dash=None):
    con = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    con.line.color.rgb = color; con.line.width = Pt(w)
    con.shadow.inherit = False
    if dash:
        con.line.dash_style = dash
    return con

# ---------- 1회차 호환: 단일 장비 2-place net ----------
def draw_pn(slide, ox, oy, s=1.0, up=0, down=0, hl=None, names=True, arcs=True,
            note_up=None, note_down=None, up_name="Up", down_name="Down",
            t1="Fail", t2="Repair", hl_note=False,
            c_place=None, c_bar=None, c_hl=None, c_txt=None, c_tok=None):
    """기준 좌표(5.85 x 3.4)를 스케일 s로 확대해 (ox,oy)에 배치.
    hl: 'Fail'|'Repair' — 활성 전이를 그린으로 강조."""
    c_place = c_place or PRIMARY; c_bar = c_bar or PRIM_D; c_hl = c_hl or ACCENT
    c_txt = c_txt or INK; c_tok = c_tok or INK
    def P(px, py): return (ox + px*s, oy + py*s)
    d_place = 1.0*s; bar_w = 0.30*s; bar_h = 0.88*s
    upC, dnC = P(0.85, 1.7), P(5.0, 1.7)
    failC, repC = P(2.92, 0.52), P(2.92, 2.88)
    if arcs:
        a1, a2 = P(1.48, 1.32), P(2.80, 0.78)
        b1, b2 = P(3.05, 0.78), P(4.37, 1.32)
        c1, c2 = P(4.37, 2.08), P(3.05, 2.62)
        d1, d2 = P(2.80, 2.62), P(1.48, 2.08)
        for (x1, y1), (x2, y2) in [(a1,a2),(b1,b2),(c1,c2),(d1,d2)]:
            arrow(slide, x1, y1, x2, y2, color=c_place, w=max(1.5, 1.8*s))
    for (cx, cy), nm, is_hl in [(failC, t1, hl == t1), (repC, t2, hl == t2)]:
        bar = rect(slide, cx-bar_w/2, cy-bar_h/2, bar_w, bar_h,
                   fill=c_hl if is_hl else c_bar,
                   line=c_hl if is_hl else c_bar, lw=1.2)
        if names:
            tx(slide, cx+bar_w/2+0.08*s, cy-0.16*s, 1.15*s, 0.32*s, nm,
               size=13*s, bold=True,
               color=(RGBColor(0x14,0x6A,0x3A) if c_hl == ACCENT else c_hl) if is_hl
                     else (PRIMARY if c_bar == PRIM_D else c_txt))
    for c, nm, k, note in [(upC, up_name, up, note_up), (dnC, down_name, down, note_down)]:
        circle(slide, c[0], c[1], d_place, fill=WHITE, line=c_place, lw=max(1.8, 2.0*s))
        if k == 1:
            circle(slide, c[0], c[1], 0.18*s, fill=c_tok, line=None)
        elif k >= 2:
            circle(slide, c[0]-0.13*s, c[1], 0.16*s, fill=c_tok, line=None)
            circle(slide, c[0]+0.13*s, c[1], 0.16*s, fill=c_tok, line=None)
            if k >= 3:
                tx(slide, c[0]-0.5*s, c[1]-0.4*s, 1.0*s, 0.3*s, str(k), size=11*s,
                   bold=True, color=c_txt, align=PP_ALIGN.CENTER)
        if names:
            tx(slide, c[0]-0.7*s, c[1]+d_place/2+0.04*s, 1.4*s, 0.3*s, nm,
               size=13*s, bold=True, color=c_txt, align=PP_ALIGN.CENTER)
        if note:
            tx(slide, c[0]-0.85*s, c[1]+d_place/2+0.32*s, 1.7*s, 0.3*s, note,
               size=10.5*s, color=MUTED, align=PP_ALIGN.CENTER)
    return {"up": upC, "down": dnC, "fail": failC, "repair": repC,
            "w": 5.85*s, "h": 3.4*s}

# ---------- 범용 Petri net (2장비·인력·대기열 등) ----------
def pn_model(slide, x, y, w, h, places, transitions, arcs,
             place_d=0.62, bar=(0.22, 0.62), size=11, tok_size=11,
             c_txt=None, c_place=None, c_bar=None, c_tok=None, c_imm=None):
    """상대좌표(0..1) 기반 범용 PN. 각 요소 이름은 고유해야 한다.
    places:      [(name, rx, ry, tokens)]
    transitions: [(name, rx, ry, kind, label)]  kind: 'timed'|'imm'
                  timed=빈 사각 막대(테두리), imm=채워진 막대
    arcs:        [(src, dst, kind, label)]      kind: 'io'|'inh'
    반환: {name: (cx, cy)} 절대 좌표 사전."""
    c_txt = c_txt or INK; c_place = c_place or PRIMARY
    c_bar = c_bar or PRIM_D; c_tok = c_tok or INK
    c_imm = c_imm or INK
    pos = {}
    for nm, rx, ry, _tok in places:
        pos[nm] = (x + rx*w, y + ry*h, "place", place_d/2)
    for nm, rx, ry, kind, _lab in transitions:
        pos[nm] = (x + rx*w, y + ry*h, kind, max(bar)/2)
    # arc 먼저 (요소 아래에 깔림)
    for src, dst, kind, lab in arcs:
        (x1, y1, t1, r1), (x2, y2, t2, r2) = pos[src], pos[dst]
        dx, dy = x2-x1, y2-y1
        L = math.hypot(dx, dy) or 1e-6
        ux, uy = dx/L, dy/L
        # 막대는 폭이 좁으므로 반지름 보정
        rr1 = r1 if t1 == "place" else 0.13
        rr2 = r2 if t2 == "place" else 0.13
        ax1, ay1 = x1+ux*rr1, y1+uy*rr1
        ax2, ay2 = x2-ux*rr2, y2-uy*rr2
        if kind == "inh":
            # 억제 arc: 끝에 빈 작은 원
            ex, ey = ax2-ux*0.16, ay2-uy*0.16
            line(slide, ax1, ay1, ex, ey, color=MUTED, w=1.6)
            circle(slide, ax2-ux*0.08, ay2-uy*0.08, 0.14, fill=WHITE, line=MUTED, lw=1.4)
        else:
            arrow(slide, ax1, ay1, ax2, ay2, color=c_place, w=1.8)
        if lab:
            mx, my = (ax1+ax2)/2, (ay1+ay2)/2
            tx(slide, mx-0.55, my-0.34, 1.1, 0.26, lab, size=size-1.5, color=AMBER,
               bold=True, font=FM, align=PP_ALIGN.CENTER)
    # 전이 막대
    for nm, rx, ry, kind, lab in transitions:
        cx, cy = x + rx*w, y + ry*h
        if kind == "imm":
            rect(slide, cx-bar[0]/2, cy-bar[1]/2, bar[0], bar[1], fill=c_imm, line=c_imm, lw=1.0)
        else:
            rect(slide, cx-bar[0]/2, cy-bar[1]/2, bar[0], bar[1], fill=WHITE, line=c_bar, lw=1.6)
        if lab:
            tx(slide, cx+bar[0]/2+0.06, cy-0.15, 1.22, 0.3, lab, size=size-0.5, bold=True,
               color=(c_place if c_place != PRIMARY else PRIMARY) if kind != "imm" else c_txt)
    # place
    for nm, rx, ry, k in places:
        cx, cy = x + rx*w, y + ry*h
        circle(slide, cx, cy, place_d, fill=WHITE, line=c_place, lw=1.8)
        if k == 1:
            circle(slide, cx, cy, 0.15, fill=c_tok, line=None)
        elif k == 2:
            circle(slide, cx-0.12, cy, 0.14, fill=c_tok, line=None)
            circle(slide, cx+0.12, cy, 0.14, fill=c_tok, line=None)
        elif k >= 3:
            tx(slide, cx-0.3, cy-0.16, 0.6, 0.32, str(k), size=tok_size, bold=True,
               color=c_txt, align=PP_ALIGN.CENTER)
        # 하단 가장자리 place(ry>0.82)는 라벨을 원 위에, 상단(ry<0.14)은 아래에, 나머지는 아래
        if ry > 0.82:
            ly = cy - place_d/2 - 0.31
        else:
            ly = cy + place_d/2 + 0.03
        tx(slide, cx-0.85, ly, 1.7, 0.28, nm, size=size, bold=True,
           color=c_txt, align=PP_ALIGN.CENTER)
    return pos

# ---------- CTMC 상태 그래프 ----------
def ctmc_chain(slide, x, y, w, h, states, arcs, d=0.66, size=12):
    """states: [(name, rx, ry, absorbing, initial)] absorbing=True → 이중 원.
    arcs: [(src, dst, label, off)]  off: 화살표의 수직/수평 오프셋(in, 왕복 구분용).
    반환: {name: (cx, cy)}."""
    pos = {}
    for nm, rx, ry, _ab, _ini in states:
        pos[nm] = (x + rx*w, y + ry*h)
    for src, dst, lab, off in arcs:
        (x1, y1), (x2, y2) = pos[src], pos[dst]
        dx, dy = x2-x1, y2-y1
        L = math.hypot(dx, dy) or 1e-6
        ux, uy = dx/L, dy/L
        nx, ny = -uy, ux          # 법선
        cx, cy = (x1+x2)/2 + nx*off, (y1+y2)/2 + ny*off
        # 끝점: 각 노드 중심에서 오프셋 중심을 향해 원 가장자리까지 — 항상 노드에 닿음
        ux1, uy1 = cx-x1, cy-y1
        L1 = math.hypot(ux1, uy1) or 1e-6
        sx, sy = x1 + ux1/L1*(d/2+0.02), y1 + uy1/L1*(d/2+0.02)
        ux2, uy2 = cx-x2, cy-y2
        L2 = math.hypot(ux2, uy2) or 1e-6
        ex, ey = x2 + ux2/L2*(d/2+0.02), y2 + uy2/L2*(d/2+0.02)
        arrow(slide, sx, sy, ex, ey, color=PRIMARY, w=1.8)
        if lab:
            # 라벨은 이 arc의 바깥쪽(중심에서 멀어지는 방향)에 배치 — 반대 arc 선과 충돌 방지
            side = 1.0 if off >= 0 else -1.0
            lx, ly = cx + nx*side*0.30, cy + ny*side*0.30
            tx(slide, lx-0.6, ly-0.13, 1.2, 0.26, lab, size=size-1, color=AMBER,
               bold=True, font=FM, align=PP_ALIGN.CENTER)
    for nm, rx, ry, ab, ini in states:
        cx, cy = pos[nm]
        circle(slide, cx, cy, d, fill=WHITE, line=PRIMARY, lw=2.0)
        if ab:
            circle(slide, cx, cy, d+0.12, fill=None, line=PRIMARY, lw=1.4)
        if ini:
            circle(slide, cx, cy, 0.16, fill=PRIMARY, line=None)
        tx(slide, cx-0.8, cy+d/2+0.04, 1.6, 0.28, nm, size=size, bold=True,
           color=INK, align=PP_ALIGN.CENTER)
    return pos

# ---------- 손계산 단계열 ----------
def steps_calc(slide, x, y, w, steps, size=13, gap=1.02, badge_fill=PRIMARY):
    """steps: [(헤더, 본문)] — 번호 배지 + 헤더 + 본문. 1회차 손계산 우측열 일반화."""
    for i, (t, d) in enumerate(steps):
        yy = y + i*gap
        badge(slide, x, yy, i+1, fill=badge_fill, size=12, d=0.32)
        tx(slide, x+0.44, yy-0.02, w-0.44, 0.3, t, size=size, bold=True, color=PRIMARY)
        tx(slide, x+0.44, yy+0.28, w-0.44, 0.68, d, size=size-1, color=TEXT,
           font=FM, leading=1.15)

# ---------- 개념 정의 카드 ----------
def def_card(slide, x, y, w, h, term, body, formula=None, tint=TINT, c=PRIMARY, size=15):
    rect(slide, x, y, w, h, fill=tint, round_=0.06)
    tx(slide, x+0.28, y+0.18, w-0.56, 0.4, term, size=size+2, bold=True, color=c)
    tx(slide, x+0.28, y+0.62, w-0.56, formula and h-1.72 or h-0.8, body, size=size-1.5,
       color=TEXT, leading=1.28)
    if formula:
        rect(slide, x+0.28, y+h-0.92, w-0.56, 0.6, fill=WHITE, line=c, lw=1.2, round_=0.1)
        tx(slide, x+0.28, y+h-0.79, w-0.56, 0.36, formula, size=size-1, bold=True,
           color=INK, font=FM, align=PP_ALIGN.CENTER)

# ---------- 행렬(Q 등) ----------
def qm(slide, x, y, rows, col_w=0.62, row_h=0.4, size=12.5, title=None, brackets=True):
    """rows: 정사각 행렬(문자열). 좌우 대괄호는 얇은 rect 3개로 렌더."""
    if title:
        tx(slide, x, y-0.34, col_w*len(rows)+1.2, 0.3, title, size=size, bold=True, color=PRIMARY)
    n = len(rows)
    gw, gh = col_w*len(rows[0]), row_h*n
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            tx(slide, x+0.28+j*col_w, y+i*row_h, col_w, row_h, str(v), size=size,
               color=TEXT, font=FM, align=PP_ALIGN.CENTER)
    if brackets:
        b = 0.09
        for bx in (x+0.06, x+0.28+gw+0.10):
            line(slide, bx, y, bx, y+gh, color=INK, w=1.8)
            line(slide, bx, y, bx+(0.14 if bx < x+0.2 else -0.14), y, color=INK, w=1.8)
            line(slide, bx, y+gh, bx+(0.14 if bx < x+0.2 else -0.14), y+gh, color=INK, w=1.8)
    return gw, gh

# ---------- 표 ----------
def tbl(slide, x, y, w, rows, col_w=None, size=13, hsize=None, row_h=0.34,
        header_fill=PRIMARY, header_color=WHITE, aligns=None, zebra=True,
        bold_col0=False):
    n_r, n_c = len(rows), len(rows[0])
    hsize = hsize or size
    shp = slide.shapes.add_table(n_r, n_c, Inches(x), Inches(y), Inches(w), Inches(row_h*n_r))
    t = shp.table
    t.first_row = False; t.horz_banding = False
    if col_w:
        tot = sum(col_w)
        for j, cw in enumerate(col_w):
            t.columns[j].width = Inches(w*cw/tot)
    for i in range(n_r):
        t.rows[i].height = Inches(row_h)
        for j in range(n_c):
            cell = t.cell(i, j)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if i == 0:
                cell.fill.fore_color.rgb = header_fill
            elif zebra and i % 2 == 0:
                cell.fill.fore_color.rgb = RGBColor(0xF1, 0xF4, 0xF6)
            else:
                cell.fill.fore_color.rgb = WHITE
            tf = cell.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = (aligns[j] if aligns else PP_ALIGN.LEFT)
            r = p.add_run(); r.text = str(rows[i][j])
            set_font(r, size=hsize if i == 0 else size, bold=(i == 0) or (bold_col0 and j == 0),
                     color=header_color if i == 0 else TEXT)
    return t

# ---------- 코드/터미널 블록 ----------
def code_block(slide, x, y, w, h, lines, size=12, title=None, green_rows=()):
    rect(slide, x, y, w, h, fill=CODE_BG, round_=0.06)
    if title:
        tx(slide, x+0.2, y+0.12, w-0.4, 0.26, title, size=10.5, bold=True,
           color=RGBColor(0x8F,0xA8,0xBC), font=FM)
        y0, hh = y+0.42, h-0.54
    else:
        y0, hh = y+0.14, h-0.28
    box = slide.shapes.add_textbox(Inches(x+0.2), Inches(y0), Inches(w-0.4), Inches(hh))
    tf = box.text_frame; tf.word_wrap = False
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = 1.05
        if ln == "":
            r = p.add_run(); r.text = " "; set_font(r, size=size, color=WHITE, font=FM); continue
        for seg, c in (ln if isinstance(ln, list) else [(ln, "E8EDF2")]):
            r = p.add_run(); r.text = seg
            set_font(r, size=size, bold=(i in green_rows), color=RGBColor.from_string(c), font=FM)
    return box

def img_h(slide, path, x, y, max_w, max_h, frame=True, fw=None):
    """비율 유지 이미지 배치. 반환: (px, py, w, h)."""
    with Image.open(path) as im: iw, ih = im.size
    r = min(max_w/iw, max_h/ih)
    w, h = iw*r, ih*r
    px, py = x+(max_w-w)/2, y+(max_h-h)/2
    if frame:
        rect(slide, px-0.07, py-0.07, w+0.14, h+0.14, fill=WHITE, line=LINE, lw=1.0)
    slide.shapes.add_picture(path, Inches(px), Inches(py), Inches(w), Inches(h))
    return px, py, w, h

def badge(slide, x, y, n, d=0.42, fill=PRIMARY, fg=WHITE, size=15):
    c = circle(slide, x+d/2, y+d/2, d, fill=fill, line=None)
    tf = c.text_frame; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = str(n); set_font(r, size=size, bold=True, color=fg)
    return c

def stat(slide, x, y, w, num, label, color=ACCENT, size=44, lsize=12):
    tx(slide, x, y, w, 0.75, num, size=size, bold=True, color=color)
    tx(slide, x, y+size/72*0.96, w, 0.55, label, size=lsize, color=MUTED, leading=1.05)

def note(slide, text):
    slide.notes_slide.notes_text_frame.text = text
