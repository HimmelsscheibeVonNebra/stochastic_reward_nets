"""SRN 과목의 그림 도구 — notefig(상자·화살표·검사) 위에 Petri net, 상태 전이도, 토큰 경로, 시간표를 얹었다.

    # plots/week04.py
    from srnfig import *

    @fig("scene")                              # → week04/graph-scene.png, 가로 100 × 세로 50 의 빈 종이
    def scene(ax): ...

    @fig("net", size=(8, 3.6))
    def net(ax):
        up = place(ax, 20, 22, "Up", tokens=3)
        fail = timed(ax, 45, 34, "Fail")
        arc(ax, up, fail); arc(ax, fail, down, mult=2)

    @fig("curve", kind="plot")                 # 보통의 matplotlib 축
    @fig("pair", panels=("canvas", "plot"))    # 두 칸: 함수가 축 목록을 받는다

    run(__file__)                              # python plots/week04.py [이름 …]

그린 뒤 글자 겹침·상자를 넘친 글자·작은 글자를 검사해 WARN 으로 알린다. 0건이 되게 고치고 PNG 를 눈으로 본다.
그림의 숫자는 그 자리에서 계산하거나 lab.py 의 함수를 불러와 쓴다 (손으로 옮겨 적지 않는다).
"""
import importlib.util
import logging
import math
import sys
import warnings
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

import notefig as nf
import storyfig as sf
from notefig import (arrow, badge, box, bubble, cloud, cylinder, doc, grid, height, line, magnifier, node, note,
                     person, robot, style, text)

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
sf.use_language("ko")
matplotlib.rcParams["font.family"] = sf.FONTS["ko"] + ["Noto Sans Math"]
matplotlib.rcParams["text.parse_math"] = False

INK, MUTED, LINE, PAPER, WHITE = nf.INK, nf.MUTED, nf.LINE, nf.PAPER, nf.WHITE
INDIGO, INDIGO_SOFT, AMBER, AMBER_SOFT = nf.INDIGO, nf.INDIGO_SOFT, nf.AMBER, nf.AMBER_SOFT
RED, RED_SOFT, GREEN, GREEN_SOFT, BLUE, BLUE_SOFT, GRAY_SOFT = (nf.RED, nf.RED_SOFT, nf.GREEN, nf.GREEN_SOFT, nf.BLUE,
                                                               nf.BLUE_SOFT, nf.GRAY_SOFT)
SERIES = [INDIGO, RED, GREEN, "#d98a00", BLUE, "#8b5cf6"]      # 선 그래프의 색 순서
_FIGS = []


def fig(name, size=(8, 4), kind="canvas", panels=None, widths=None):
    def register(draw):
        _FIGS.append(dict(name=name, draw=draw, size=size, kind=kind, panels=panels, widths=widths))
        return draw
    return register


def lab(week):
    """weekNN/lab.py 를 모듈로 불러온다 (출력은 버린다). 그림이 실습과 같은 계산을 쓰게 한다."""
    import contextlib
    import io
    spec = importlib.util.spec_from_file_location(f"lab{week}", HERE.parent / f"week{week:02d}" / "lab.py")
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------ Petri net

def place(ax, x, y, label="", tokens=0, r=4.2, side="below", fc=WHITE, ec=INDIGO, fs=10.5):
    """원. 토큰은 5개까지 점, 넘으면 숫자. side: below·above·left·right 에 이름을 적는다."""
    ax.add_patch(Circle((x, y), r, facecolor=fc, edgecolor=ec, linewidth=1.8, zorder=2))
    if isinstance(tokens, int) and 0 < tokens <= 5:
        d = r * 0.42
        spots = {1: [(0, 0)], 2: [(-d, 0), (d, 0)], 3: [(-d, -d * .7), (d, -d * .7), (0, d * .9)],
                 4: [(-d, -d), (d, -d), (-d, d), (d, d)], 5: [(-d, -d), (d, -d), (-d, d), (d, d), (0, 0)]}[tokens]
        for dx, dy in spots:
            ax.add_patch(Circle((x + dx, y + dy), r * 0.2, facecolor=INK, edgecolor="none", zorder=4))
    elif tokens:
        text(ax, x, y, str(tokens), fs=12, bold=True)
    s = nf.Shape(x, y, 2 * r, 2 * r, round_=True)
    _name(ax, s, label, side, fs)
    return s


def timed(ax, x, y, label="", side="above", w=3.2, h=9, fc=WHITE, ec=INK, fs=10.5):
    """시간 전이 — 속이 빈 막대."""
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, facecolor=fc, edgecolor=ec, linewidth=1.8, zorder=2))
    s = nf.Shape(x, y, w, h)
    _name(ax, s, label, side, fs)
    return s


def immediate(ax, x, y, label="", side="above", w=1.1, h=9, color=INK, fs=10.5):
    """즉시 전이 — 속이 찬 얇은 막대."""
    return timed(ax, x, y, label, side, w, h, fc=color, ec=color, fs=fs)


def _name(ax, s, label, side, fs):
    if not label:
        return
    n = label.count("\n")
    if side == "below":
        text(ax, s.x, s.y - s.h / 2 - 1.2, label, fs=fs, va="top")
    elif side == "above":
        text(ax, s.x, s.y + s.h / 2 + 1.2, label, fs=fs, va="bottom")
    elif side == "left":
        text(ax, s.x - s.w / 2 - 1.4, s.y, label, fs=fs, ha="right")
    else:
        text(ax, s.x + s.w / 2 + 1.4, s.y, label, fs=fs, ha="left")


def arc(ax, p, q, mult=1, inhibitor=False, rad=0.0, color=INK, lw=1.5, off=2.2):
    """입력·출력 arc. mult 가 2 이상이면 다중도를 적고, inhibitor 면 끝에 작은 동그라미를 그린다 (rad 는 쓰지 않는다)."""
    s = str(mult) if mult != 1 else None
    if not inhibitor:
        return arrow(ax, p, q, s, color=color, lw=lw, rad=rad, gap=0.5, off=off)
    a, b = nf._point(p, q, 0.5), nf._point(q, p, 0.9)
    ax.add_patch(Circle(b, 0.9, facecolor=PAPER, edgecolor=color, linewidth=lw, zorder=4))
    d = math.dist(a, b) or 1
    end = (b[0] + (a[0] - b[0]) / d * 0.9, b[1] + (a[1] - b[1]) / d * 0.9)
    return arrow(ax, a, end, s, color=color, lw=lw, head=False, gap=0, off=off)


# ------------------------------------------------------------------ 상태 전이도 · 표본 경로

def state(ax, x, y, s, sub="", w=17, h=9, fc=INDIGO_SOFT, ec=INDIGO, fs=10.5):
    """CTMC 의 상태 하나. sub 는 아래에 적는 확률이나 보상."""
    b = box(ax, x, y, w, h, s, fc=fc, ec=ec, fs=fs)
    if sub:
        note(ax, x, y - h / 2 - 2.4, sub, fs=9.5)
    return b


def both(ax, a, b, there, back, rad=0.22, fs=9.5, off=2.0):
    """두 상태를 오가는 전이율 한 쌍 (a → b 는 there, b → a 는 back)."""
    arrow(ax, a, b, there, rad=-rad, fs=fs, off=off, color=RED, tc=RED)
    arrow(ax, b, a, back, rad=-rad, fs=fs, off=-off, color=GREEN, tc=GREEN)


def path(ax, times, values, end, color=INDIGO, lw=2, label=None):
    """계단 모양 표본 경로: times[i] 부터 values[i], 마지막 값은 end 까지."""
    ax.step(list(times) + [end], list(values) + [values[-1]], where="post", color=color, lw=lw, label=label)


def bars(ax, rows, colors, height_=0.6, fs=9):
    """시간표(간트). rows = [(이름, [(시작, 끝, 종류), …]), …], colors = {종류: 색}. 위에서 아래로 그린다."""
    for i, (name, spans) in enumerate(rows):
        for a, b, kind in spans:
            ax.barh(-i, b - a, left=a, height=height_, color=colors[kind], edgecolor=WHITE, linewidth=0.8)
    ax.set_yticks([-i for i in range(len(rows))], [r[0] for r in rows], fontsize=fs + 1)
    ax.set_ylim(-len(rows) + 0.4, 0.6)


def run(script):
    week = Path(script).stem
    out = HERE.parent / week
    only, warned = [a for a in sys.argv[1:] if not a.startswith("-")], 0
    for spec in _FIGS:
        if only and spec["name"] not in only:
            continue
        f, axes = nf._new_figure(spec)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            spec["draw"](axes)
            problems = nf._lint(f, "ko")
            nf._save(f, out / f"graph-{spec['name']}.png", 110)
        problems += [f"글꼴에 없는 글자: {w.message}" for w in caught if "Glyph" in str(w.message)]
        plt.close(f)
        for p in dict.fromkeys(problems):
            print(f"WARN {week}/graph-{spec['name']}: {p}")
        warned += len(set(problems))
    print(f"{week}: 그림 {len(only) or len(_FIGS)}장, 경고 {warned}건")
