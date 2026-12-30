"""15회차 그림 — 휴게소의 전기차 충전기."""
import random

from srnfig import *

L = lab(15)
PI = list(L.pi.values())
RHO = L.CHARGE / L.ARRIVE


def car(ax, x, y, s=1.0, color=INDIGO):
    ax.add_patch(Rectangle((x - 5 * s, y + 1.3 * s), 10 * s, 3 * s, facecolor=color, edgecolor="none", zorder=3))
    ax.add_patch(Rectangle((x - 2.8 * s, y + 4.2 * s), 5.6 * s, 2.4 * s, facecolor=color, edgecolor="none", zorder=3))
    ax.add_patch(Rectangle((x - 2 * s, y + 4.5 * s), 4 * s, 1.6 * s, facecolor=WHITE, edgecolor="none", zorder=4))
    for dx in (-2.8, 2.8):
        ax.add_patch(Circle((x + dx * s, y + 1.3 * s), 1.2 * s, color=INK, zorder=4))


@fig("scene", size=(8, 4.2))
def scene(ax):
    text(ax, 50, 49.5, "토요일 오후의 휴게소", fs=13, bold=True)
    ax.add_patch(Rectangle((0, 0), 100, 12, color=GRAY_SOFT, zorder=0))
    ax.plot([0, 100], [6, 6], color=WHITE, lw=2.5, ls=(0, (6, 5)), zorder=1)
    for i, (x, s) in enumerate(((24, "충전 중"), (42, "대기 1"), (60, "대기 2"))):
        ax.add_patch(Rectangle((x - 8, 19), 16, 11, facecolor=GREEN_SOFT if i == 0 else WHITE, edgecolor=GREEN if i == 0 else MUTED,
                               lw=1.4, zorder=1))
        car(ax, x, 20, .95, INDIGO); text(ax, x, 16, s, fs=10.5)
    ax.add_patch(Rectangle((8, 19), 5, 15, facecolor=GREEN, edgecolor="none", zorder=3))
    ax.add_patch(Rectangle((9, 28.5), 3, 3.5, facecolor=WHITE, edgecolor="none", zorder=4))
    ax.plot([13, 15, 17, 19.2], [30, 32, 27, 23.6], color=INK, lw=1.8, zorder=5)
    text(ax, 10.5, 37, "충전기 한 대", fs=10.5, color=GREEN)
    car(ax, 74, 3, 1.0, RED); arrow(ax, (82, 6.5), (94, 6.5), color=RED, lw=2.2)
    text(ax, 74, 13.5, "자리가 없어 지나간다", fs=10.5, color=RED, va="bottom")
    person(ax, 86, 21, s=9, color=AMBER)
    bubble(ax, 80, 40, 36, 9, "대기 자리를 늘릴까, 충전기를 바꿀까?", fc=AMBER_SOFT, ec=AMBER, tail=None)
    text(ax, 86, 18.6, "지훈", fs=10)
    text(ax, 42, 38, "자리 셋이 모두 찼다", fs=11)


def net(ax, x0, y0, s, tokens, hot=None, names=True):
    """tokens = (Gate, Free, Cars), 가로 s 배."""
    X = lambda v: x0 + v * s
    Y = lambda v: y0 + v * s
    r, h = 4 * s, 8.5 * s
    fc = lambda n: AMBER if hot == n else WHITE
    ic = lambda n: AMBER if hot == n else INK
    nm = lambda n: n if names else ""
    ar = timed(ax, X(8), Y(22), nm("Arrive"), w=3 * s, h=h, fc=fc("Arrive"))
    ga = place(ax, X(25), Y(22), nm("Gate"), tokens[0], r=r)
    en = immediate(ax, X(43), Y(33), nm("Enter"), w=1.3 * s, h=h, color=ic("Enter"))
    pa = immediate(ax, X(43), Y(8), nm("PassBy"), side="below", w=1.3 * s, h=h, color=ic("PassBy"))
    ca = place(ax, X(66), Y(33), nm("Cars"), tokens[2], r=r, side="above")
    ch = timed(ax, X(88), Y(33), nm("Charge"), w=3 * s, h=h, fc=fc("Charge"))
    fr = place(ax, X(66), Y(12), nm("Free"), tokens[1], r=r)
    arc(ax, ar, ga); arc(ax, ga, en); arc(ax, ga, pa); arc(ax, en, ca); arc(ax, ca, ch); arc(ax, ch, fr); arc(ax, fr, en)
    arc(ax, fr, pa, inhibitor=True)


@fig("net", size=(8, 4.2))
def fig_net(ax):
    net(ax, 2, 5, 1.0, (0, 3, 0))
    note(ax, 10, 38, "평균 40분마다 한 대", fs=10); note(ax, 90, 48, "평균 30분", fs=10)
    note(ax, 84, 13, "Free 가 비었을 때만\nPassBy 가 열린다", fs=10, color=RED)


@fig("tokengame", size=(8.4, 6.4))
def tokengame(ax):
    steps = [("① 도착, 빈자리 하나", (1, 1, 2), "Enter"), ("② 들어가서 가득 참", (0, 0, 3), "Arrive"),
             ("③ 또 도착, 빈자리 없음", (1, 0, 3), "PassBy"), ("④ 지나감, 자리는 그대로", (0, 0, 3), None)]
    for k, (title, m, hot) in enumerate(steps):
        ox, oy = 1 + 50 * (k % 2), 42 - 37 * (k // 2)
        text(ax, ox + 23, oy + 27.5, title, fs=11, bold=True)
        net(ax, ox, oy, .5, m, hot, names=False)
        for x, y, s in ((25, 14.5, "Gate"), (66, 4.6, "Free"), (66, 40.5, "Cars")):
            text(ax, ox + x * .5 - (1.5 if s == "Gate" else 0), oy + y * .5, s, fs=9.5)
        text(ax, ox + 42, oy + 5, f"{m}", fs=10.5, color=INDIGO)
    note(ax, 50, 1.5, "주황색이 다음에 발화하는 전이다. 괄호는 (Gate, Free, Cars) 다.", fs=10)


@fig("states", size=(8, 3.1))
def states(ax):
    st = [state(ax, 12 + 24.6 * n, 17, "비어 있음" if n == 0 else f"{n}대" + (" (가득)" if n == 3 else ""), f"π = {p:.4f}", w=15,
                fc=RED_SOFT if n == 3 else INDIGO_SOFT, ec=RED if n == 3 else INDIGO) for n, p in enumerate(PI)]
    for a, b in zip(st, st[1:]):
        both(ax, a, b, "1.5/h", "2/h", rad=.35)
    text(ax, 50, 34, "상태는 휴게소 안의 차 대수다", fs=12.5, bold=True)


@fig("balance", kind="plot", size=(8, 3.6))
def balance(ax):
    for k, (r, s) in enumerate(((.5, "20분 충전 (ρ = 0.5)"), (RHO, "30분 충전 (ρ = 0.75)"), (1.2, "48분 충전 (ρ = 1.2)"))):
        w = [r**n for n in range(4)]
        b = ax.bar(np.arange(4) + (k - 1) * .27, [x / sum(w) for x in w], .25, color=[GREEN, INDIGO, RED][k], label=s)
        ax.bar_label(b, [f"{x / sum(w):.3f}" for x in w], fontsize=8.5, padding=2)
    ax.set_xticks(range(4), ["비어 있음", "1대", "2대", "3대 (가득)"]); ax.set_ylabel("장기 확률"); ax.set_ylim(0, .62)
    ax.legend(loc="upper right")


def record(seed, end):
    """한 대씩 들어온 순서로 충전하는 기록: (도착, 시작, 끝) 목록과 지나간 시각."""
    rng = random.Random(seed)
    t, cars, lost = 0.0, [], []
    while True:
        t += rng.expovariate(1 / L.ARRIVE)
        if t >= end:
            return cars, lost
        if sum(c[2] > t for c in cars) >= L.SPACES:
            lost.append(t)
        else:
            s = max(t, cars[-1][2] if cars else 0)
            cars.append((t, s, s + rng.expovariate(1 / L.CHARGE)))


def steps_of(cars, end):
    ev = sorted([(a, 1) for a, _, _ in cars] + [(c, -1) for _, _, c in cars if c < end])
    ts, vs = [0.0], [0]
    for t, d in ev:
        ts.append(t); vs.append(vs[-1] + d)
    return ts, vs


CARS, LOST = record(9, 480)


@fig("timeline", kind="plot", size=(8, 4.6))
def timeline(ax):
    colors = {"대기": AMBER, "충전": GREEN}
    rows = [(f"{i + 1}번 차", [(a, s, "대기"), (s, min(e, 520), "충전")]) for i, (a, s, e) in enumerate(CARS)]
    bars(ax, rows, colors, fs=8.5)
    for k, t in enumerate(LOST):
        ax.axvline(t, color=RED, lw=1.5, ls="--", label="지나간 차" if k == 0 else None)
    for k, c in colors.items():
        ax.bar(0, 0, color=c, label=k)
    ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.11), frameon=False)
    ax.set_xlabel("문을 연 뒤 지난 시간 (분)"); ax.set_xlim(0, 520)


@fig("path", kind="plot", size=(8, 3.2))
def fig_path(ax):
    ts, vs = steps_of(CARS, 520)
    ax.fill_between(ts + [520], vs + [vs[-1]], step="post", color=INDIGO_SOFT)
    path(ax, ts, vs, 520)
    ax.plot(LOST, [3.25] * len(LOST), "x", color=RED, ms=9, mew=2.4, label="지나간 차")
    ax.axhline(3, color=MUTED, ls=":", lw=1.2)
    ax.set_ylim(0, 3.7); ax.set_yticks(range(4)); ax.set_xlim(0, 520)
    ax.set_xlabel("문을 연 뒤 지난 시간 (분)"); ax.set_ylabel("안에 있는 차"); ax.legend(loc="upper left")


@fig("flows", size=(8, 3.4))
def flows(ax):
    lam, x = 60 / L.ARRIVE, 60 * L.base["done"]
    a = box(ax, 13, 25, 20, 11, f"오는 차\n시간당 {lam:.2f}대", fc=BLUE_SOFT, ec=BLUE)
    g = node(ax, 33, 25, "", r=2.6, fc=INK)
    e = box(ax, 58, 25, 22, 11, f"안에 평균\n{L.base['cars']:.3f}대")
    d = box(ax, 90, 25, 16, 11, "충전 마침", fc=GREEN_SOFT, ec=GREEN)
    p = box(ax, 58, 7, 22, 8, "지나가는 차", fc=RED_SOFT, ec=RED)
    arrow(ax, a, g); arrow(ax, g, e, f"{x:.4f}"); arrow(ax, e, d, "")
    text(ax, 75.6, 27.8, f"{x:.4f}", fs=9.5)
    arrow(ax, g, p, color=RED); text(ax, 37.5, 14.5, f"{lam - x:.4f}", fs=9.5, color=RED, ha="right")
    text(ax, 50, 38.5, "시간당 대수로 본 흐름 (K = 3)", fs=12.5, bold=True)
    note(ax, 50, 1.2, f"{x:.4f} + {lam - x:.4f} = {lam:.4f}. 들어온 만큼 충전을 마치고 나간다.", fs=10)


@fig("tradeoff", panels=("plot", "plot"), size=(8.6, 3.6))
def tradeoff(axes):
    k = list(L.table)
    axes[0].plot(k, [L.table[i]["miss"] for i in k], "o-", color=RED, lw=2)
    axes[1].plot(k, [L.table[i]["wait"] for i in k], "o-", color=INDIGO, lw=2)
    axes[0].annotate(f"지금 {L.base['miss']:.2f}대", (3, L.base["miss"]), (3.7, 5.6), fontsize=9.5, arrowprops=dict(arrowstyle="-", color=MUTED))
    axes[1].annotate(f"지금 {L.base['wait']:.1f}분", (3, L.base["wait"]), (3.9, 16), fontsize=9.5, arrowprops=dict(arrowstyle="-", color=MUTED))
    axes[1].axhline(90, color=MUTED, ls=":", lw=1.4); axes[1].text(1, 84, "자리가 끝없이 많을 때 90분", fontsize=9, color=MUTED)
    style(axes[0], "전체 자리 수 K", None, "하루에 지나가는 차 (대)"); style(axes[1], "전체 자리 수 K", None, "들어온 차의 평균 대기 (분)")
    axes[0].set_ylim(0, 11); axes[1].set_ylim(0, 97)
    for a in axes:
        a.set_xticks(k)


def regular(k):
    """도착이 정확히 40분 간격일 때 (놓친 차의 비율, 가득 찬 시간의 비율)."""
    a = L.ARRIVE / L.CHARGE
    q = [math.exp(-a) * a**j / math.factorial(j) for j in range(k + 1)]
    see = [1 / (k + 1)] * (k + 1)
    for _ in range(500):
        new = [0.0] * (k + 1)
        for n, p in enumerate(see):
            b = min(n + 1, k)
            for j in range(b):
                new[b - j] += p * q[j]
            new[0] += p * (1 - sum(q[:b]))
        see = new
    return see[k], (see[k] + see[k - 1]) * (1 - math.exp(-a)) / a


@fig("pasta", kind="plot", size=(8, 3.8))
def pasta(ax):
    f = PI[-1]
    rows = [("아무 때나 온다\n(포아송)", f, f), ("앱이 만석을 알려\n그때는 절반만 온다", f, .5 * f / (1 - .5 * f)), ("정확히 40분마다\n온다", *regular(3)[::-1])]
    for k, (c, s) in enumerate(((INDIGO, "가득 찬 시간의 비율"), (RED, "온 차 가운데 지나간 비율"))):
        b = ax.bar(np.arange(3) + (k - .5) * .36, [r[k + 1] for r in rows], .34, color=c, label=s)
        ax.bar_label(b, fmt="%.4f", fontsize=9.5, padding=2)
    ax.set_xticks(range(3), [r[0] for r in rows]); ax.set_ylim(0, .2); ax.legend(loc="upper right"); ax.set_ylabel("비율")


@fig("seen", panels=("plot", "plot"), size=(8.6, 3.4))
def seen(axes):
    two = list(L.solve(L.NET, 2).values())
    b = axes[0].bar(range(4), PI, .6, color=[INDIGO] * 3 + [RED_SOFT], edgecolor=[INDIGO] * 3 + [RED])
    axes[0].bar_label(b, fmt="%.4f", fontsize=9, padding=2)
    axes[0].text(3, .22, "이때 온 차는\n지나간다", ha="center", fontsize=9, color=RED)
    b = axes[1].bar(range(3), two, .6, color=GREEN); axes[1].bar_label(b, fmt="%.4f", fontsize=9, padding=2)
    style(axes[0], "자리 셋인 휴게소의 차 대수", "확률", "온 차가 보는 대수")
    style(axes[1], "들어갈 때 이미 있던 차", None, "들어간 차가 보는 대수")
    axes[0].set_xticks(range(4)); axes[1].set_xticks(range(3))
    for a in axes:
        a.set_ylim(0, .52)


@fig("plans", kind="plot", size=(8, 3.9))
def plans(ax):
    for (s, v), c, (dx, dy, ha) in zip(L.plans.items(), (INK, RED, GREEN, INDIGO), ((8, 6, "left"), (9, 6, "left"), (9, 6, "left"), (6, -32, "left"))):
        ax.plot(v["wait"], v["miss"], "o", color=c, ms=11)
        ax.annotate(f"{s}\n{v['miss']:.2f}대, {v['wait']:.1f}분", (v["wait"], v["miss"]), (dx, dy), textcoords="offset points", ha=ha, fontsize=9.5, color=c)
    ks = [k for k in L.table if k >= 2]
    ax.plot([L.table[k]["wait"] for k in ks], [L.table[k]["miss"] for k in ks], color=MUTED, lw=1.2, ls=":", zorder=1)
    ax.set_xlim(0, 68); ax.set_ylim(0, 6.3); ax.set_xlabel("들어온 차의 평균 대기 (분)"); ax.set_ylabel("하루에 지나가는 차 (대)")
    ax.text(19, 5.2, "점선: 충전기는 그대로 두고\n자리만 2, 3, …, 8 로 늘릴 때", fontsize=9, color=MUTED)


@fig("mistake", kind="plot", size=(8, 3.1))
def mistake(ax):
    right, wrong = L.base["stay"], L.base["cars"] * L.ARRIVE
    b = ax.barh(["옳은 식: L ÷ 들어온 차의 율", "잘못된 식: L ÷ 온 차 전체의 율"], [right, wrong], color=[INDIGO, RED], height=.5)
    ax.bar_label(b, [f"{x:.2f}분" for x in (right, wrong)], padding=4)
    ax.axvline(L.CHARGE, color=GREEN, ls="--", lw=1.5); ax.text(L.CHARGE + .5, .5, "충전만 30분", fontsize=9.5, color=GREEN, va="center")
    ax.invert_yaxis(); ax.set_xlim(0, 65); ax.set_xlabel("계산된 평균 머문 시간 (분)")


run(__file__)
