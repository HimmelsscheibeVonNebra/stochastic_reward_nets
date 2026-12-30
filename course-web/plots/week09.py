"""9회차 그림 — 양식장의 산소 펌프."""
from matplotlib.colors import ListedColormap

from srnfig import *

L = lab(9)
NAMES = list(L.DESIGNS)
COL = dict(zip(NAMES, (MUTED, INDIGO, "#d98a00", GREEN)))
SOFT = dict(zip(NAMES, (GRAY_SOFT, INDIGO_SOFT, AMBER_SOFT, GREEN_SOFT)))
M = {n: L.metrics(*L.DESIGNS[n][:2]) for n in NAMES}


def fish(ax, x, y, s=1.0, c=BLUE, flip=1):
    from matplotlib.patches import Ellipse, Polygon
    ax.add_patch(Ellipse((x, y), 6 * s, 3 * s, color=c, zorder=3))
    ax.add_patch(Polygon([(x - 2.6 * s * flip, y), (x - 4.6 * s * flip, y + 1.6 * s), (x - 4.6 * s * flip, y - 1.6 * s)], color=c, zorder=3))
    ax.add_patch(Circle((x + 1.8 * s * flip, y + .4 * s), .35 * s, color=WHITE, zorder=4))


def pump(ax, x, y, label, ec=INDIGO, fc=INDIGO_SOFT, dashed=False):
    b = box(ax, x, y, 13, 7, label, fc=fc, ec=ec, fs=10, dashed=dashed)
    return b


@fig("scene", size=(8, 4.2))
def scene(ax):
    ax.add_patch(Rectangle((3, 4), 56, 20, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, zorder=1))
    for x, y, f in ((12, 9, 1), (25, 7.5, -1), (37, 10, 1), (50, 8, -1), (30, 14, 1)):
        fish(ax, x, y, .9, flip=f)
    pump(ax, 15, 33, "1번 펌프"); pump(ax, 33, 33, "2번 펌프", ec=RED, fc=RED_SOFT); pump(ax, 51, 33, "예비?", ec=MUTED, fc=PAPER, dashed=True)
    for x, c in ((15, INDIGO), (33, RED)):
        ax.plot([x, x], [29.3, 18], color=c, lw=2.4, zorder=2)
    for dx, dy in ((-1.5, 19), (1.4, 21), (-1, 22.6), (1.7, 17.4)):
        ax.add_patch(Circle((15 + dx, dy - 1), .7, facecolor=WHITE, edgecolor=BLUE, lw=1, zorder=4))
    text(ax, 33, 38.7, "멈춤", fs=10, color=RED)
    text(ax, 31, 48, "육상 양식장, 새벽 세 시", fs=13, bold=True)
    person(ax, 64, 27, s=9, color=GREEN); text(ax, 64, 24, "주인", fs=10, color=GREEN)
    box(ax, 84, 43, 28, 11, "예비 펌프를 산다\n한 달 60만 원", fc=INDIGO_SOFT, ec=INDIGO, fs=10.5)
    box(ax, 84, 28, 28, 11, "수리를 빠르게\n30시간 → 10시간\n한 달 30만 원", fc=AMBER_SOFT, ec="#d98a00", fs=10)
    box(ax, 81, 10, 36, 13, "두 대 다 멈추면\n한 시간에 350만 원 손해", fc=RED_SOFT, ec=RED, fs=10.5)
    arrow(ax, (69, 33.5), (69.4, 40), color=MUTED); arrow(ax, (68, 30.5), (69.4, 28.6), color=MUTED)


def draw(ax, tok, ox=0, oy=0, k=1.0, names=True, hot=None):
    """Run, Spare, Broken, Slot 네 place 의 그물."""
    n = (lambda s: s) if names else (lambda s: "")
    r = 4.2 * k
    P = lambda x, y, s, t, side: place(ax, ox + x * k, oy + y * k, s, t, r=r, side=side, fs=10.5 if names else 9.5)
    run, sp = P(14, 30, "Run", tok[0], "above"), P(76, 30, "Spare", tok[1], "above")
    br, sl = P(45, 12, "Broken", tok[2], "below"), P(45, 30, "Slot", tok[3], "above")
    c = lambda s: AMBER if hot == s else WHITE
    fail = timed(ax, ox + 28 * k, oy + 19 * k, n("Fail"), side="left", w=3.2 * k, h=8 * k, fc=c("Fail"))
    rep = timed(ax, ox + 62 * k, oy + 16 * k, n("Repair"), side="right", w=3.2 * k, h=8 * k, fc=c("Repair"))
    st = immediate(ax, ox + 45 * k, oy + 46 * k, n("Start"), side="above", w=1.1 * k, h=8 * k)
    arc(ax, run, fail); arc(ax, fail, br); arc(ax, fail, sl); arc(ax, br, rep); arc(ax, rep, sp); arc(ax, sp, st, rad=.12)
    arc(ax, sl, st) if not names else arrow(ax, (45, 37.6), (45, 41.4), color=INK, lw=1.5, gap=0)
    arc(ax, st, run, rad=.12)


@fig("net", size=(8, 4.6))
def net(ax):
    draw(ax, (2, 1, 0, 0))
    text(ax, 8, 12, "도는 펌프마다\n평균 1000시간", fs=9.5, color=MUTED)
    text(ax, 80, 9, "기사 한 명, 평균 30시간", fs=9.5, color=MUTED)
    text(ax, 49, 51.5, "예비와 빈 자리가 있으면 바로 켠다", fs=9.5, color=MUTED, ha="left")
    text(ax, 91, 36, "예비 펌프를\n사면 1, 아니면 0", fs=9.5, color=INDIGO)


@fig("tokengame", size=(8, 6.9))
def tokengame(ax):
    steps = [("① 두 대 가동, 한 대 대기", (2, 1, 0, 0), "Fail"), ("② 고장 직후: 예비가 곧바로 켜졌다", (2, 0, 1, 0), "Fail"),
             ("③ 예비 없이 또 고장: 한 대만 돈다", (1, 0, 2, 1), "Repair"), ("④ 수리된 펌프가 빈 자리로 들어갔다", (2, 0, 1, 0), None)]
    for i, (title, m, hot) in enumerate(steps):
        ox, oy = 2 + 49 * (i % 2), 47.5 - 41 * (i // 2)
        text(ax, ox + 23, oy + 35.5, title, fs=10.5, bold=True)
        text(ax, ox + 37, oy + 27, str(m), fs=10, color=INDIGO)
        k = .53
        r = 4.2 * k * 1.12
        P = lambda x, y, s, t, side: place(ax, ox + x * k, oy + y * k, s, t, r=r, side=side, fs=9)
        run, sp = P(12, 28, "Run", m[0], "above"), P(76, 28, "Spare", m[1], "above")
        br, sl = P(45, 10, "Broken", m[2], "below"), P(45, 28, "Slot", m[3], "left")
        f = timed(ax, ox + 28 * k, oy + 17 * k, w=1.9, h=4.6, fc=AMBER if hot == "Fail" else WHITE)
        q = timed(ax, ox + 62 * k, oy + 17 * k, w=1.9, h=4.6, fc=AMBER if hot == "Repair" else WHITE)
        s = immediate(ax, ox + 45 * k, oy + 46 * k, w=.8, h=4.6)
        for a, b, rad in ((run, f, 0), (f, br, 0), (f, sl, 0), (br, q, 0), (q, sp, 0), (sp, s, 0), (sl, s, 0), (s, run, 0)):
            arc(ax, a, b, rad=rad, lw=1.2)
    note(ax, 50, 1.8, "주황색 막대가 다음에 발화한다. 괄호는 (Run, Spare, Broken, Slot) 이다.", fs=10)


@fig("states", size=(8.4, 4.1))
def states(ax):
    for y, title, sp, rep, name in ((37, "예비 펌프", 1, 30, "예비 펌프"), (12, "빠른 수리", 0, 10, "빠른 수리")):
        st, pi = L.solve(sp, float(rep))
        text(ax, 3, y + 8.6, f"설계: {title}", fs=11, bold=True, color=COL[name], ha="left")
        xs = [12, 37, 62, 87][-len(st):]
        fc = {2: INDIGO_SOFT, 1: AMBER_SOFT, 0: RED_SOFT}; ec = {2: INDIGO, 1: "#d98a00", 0: RED}
        b = [state(ax, x, y, f"{m[0]}대 가동" + ("\n예비 1" if m[1] else ""), f"π = {p:.6f}", w=15, h=8.5, fc=fc[m[0]], ec=ec[m[0]]) for x, m, p in zip(xs, st, pi)]
        for i in range(len(st) - 1):
            both(ax, b[i], b[i + 1], f"{st[i][0]}/1000", f"1/{rep}", rad=.35)
    text(ax, 12, 11, "예비가 없어\n이 칸이 없다", fs=9.5, color=MUTED)


@fig("downtime", panels=("plot", "plot"), size=(8.4, 3.5))
def downtime(axes):
    for ax, k, t in zip(axes, (0, 1), ("한 대만 도는 시간 (h/년)", "두 대 다 멈춘 시간 (h/년)")):
        v = [M[n][k] * 8760 for n in NAMES]
        b = ax.barh(NAMES, v, color=[COL[n] for n in NAMES], height=.6); ax.bar_label(b, [f"{x:.4g}" if x > 1 else f"{x:.2g}" for x in v], padding=4)
        ax.invert_yaxis(); ax.set_xlim(0, max(v) * 1.2); ax.set_title(t); ax.grid(axis="y", visible=False)
    axes[1].tick_params(labelleft=False)


@fig("costs", kind="plot", size=(8, 3.6))
def costs(ax):
    left = np.zeros(4)
    parts = [("고정비", [L.DESIGNS[n][2] for n in NAMES], INDIGO), ("한 대만 돌 때의 손해", [L.MONTH * L.LOW * M[n][0] for n in NAMES], "#d98a00"),
             ("전면 정지의 손해", [L.MONTH * L.DEAD * M[n][1] for n in NAMES], RED)]
    for name, v, c in parts:
        ax.barh(NAMES, v, left=left, color=c, height=.55, label=name); left = left + np.array(v)
    for i, n in enumerate(NAMES):
        ax.text(min(left[i], 145) + 2 if i else 143, i, f"{L.cost(n):.1f}" + (" (축 밖까지 이어진다)" if i == 0 else ""), va="center",
                ha="left" if i else "right", color=INK if i else WHITE, fontweight="bold", fontsize=10.5)
    ax.invert_yaxis(); ax.set_xlim(0, 145); ax.grid(axis="y", visible=False); ax.set_xlabel("한 달 평균 비용 (만 원)")
    ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.18), frameon=False)


X1, X2 = L.cross("예비 펌프", "빠른 수리"), L.cross("둘 다", "예비 펌프")


@fig("breakeven", kind="plot", size=(8, 4))
def breakeven(ax):
    d = np.linspace(0, 600, 50)
    for n in NAMES[1:]:
        ax.plot(d, [L.cost(n, x) for x in d], color=COL[n], lw=2.2, label=n)
    ax.plot(d, [L.cost(NAMES[0], x) for x in d], color=COL[NAMES[0]], lw=1.6, ls="--", label=NAMES[0])
    for a, b, n in ((0, X1, "빠른 수리"), (X1, X2, "예비 펌프"), (X2, 600, "둘 다")):
        ax.axvspan(a, b, color=SOFT[n], zorder=0, alpha=.7); ax.text(min((a + b) / 2, X1 + 40) if n == "예비 펌프" else (a + b) / 2, 44, n, ha="center", color=COL[n], fontweight="bold")
    for x, n in ((X1, "예비 펌프"), (X2, "예비 펌프")):
        ax.plot(x, L.cost(n, x), "o", color=INK, ms=6, zorder=5); ax.text(x, L.cost(n, x) + (5 if x == X1 else -7.5), f"{x:.0f}", ha="center", fontweight="bold")
    ax.axvline(L.DEAD, color=RED, ls=":", lw=1.5); ax.text(L.DEAD, 122, "지금: 350", color=RED, ha="center", bbox=dict(facecolor=WHITE, edgecolor="none", pad=1.5))
    ax.set_xlim(0, 600); ax.set_ylim(38, 130); ax.set_xlabel("두 대 다 멈췄을 때의 손해 (만 원/h)"); ax.set_ylabel("한 달 비용 (만 원)")
    for n, x, dy in (("예비 펌프", 552, 4.5), ("빠른 수리", 520, 6), ("둘 다", 562, -5.5)):
        ax.text(x, L.cost(n, x) + dy, n, color=COL[n], ha="center", fontweight="bold")
    ax.text(72, 122, "지금 그대로", color=MUTED, fontweight="bold")


@fig("map", kind="plot", size=(8, 4.2))
def map_(ax):
    mt, de = np.linspace(400, 2000, 401), np.linspace(0, 800, 401)
    fee = np.array([L.DESIGNS[n][2] for n in NAMES])
    m = np.array([[L.metrics(*L.DESIGNS[n][:2], t)[:2] for n in NAMES] for t in mt])            # [t, 설계, (한 대만, 0대)]
    c = fee[None, :, None] + L.MONTH * (L.LOW * m[:, :, :1] + m[:, :, 1:] * de[None, None, :])
    ax.pcolormesh(mt, de, np.argmin(c, axis=1).T, cmap=ListedColormap([SOFT[n] for n in NAMES]), vmin=-.5, vmax=3.5, shading="nearest")
    level = lambda i, j: (fee[i] - fee[j] + L.MONTH * L.LOW * (m[:, i, 0] - m[:, j, 0])) / (L.MONTH * (m[:, j, 1] - m[:, i, 1]))
    ab, both_a, both_b = level(1, 2), level(3, 1), level(3, 2)
    k = int(np.argmax((both_a > ab) & (mt > 600))); print("세 설계가 만나는 곳", mt[k], ab[k])
    for x, y in ((mt[k:], ab[k:]), (mt[k:], both_a[k:]), (mt[:k + 1], both_b[:k + 1]), (mt, level(2, 0))):
        ax.plot(x, y, color=INK, lw=1.1)
    ax.set_xlim(400, 2000); ax.set_ylim(0, 800)
    ax.text(600, 560, "둘 다", ha="center", color=COL["둘 다"], fontweight="bold", fontsize=12)
    ax.text(1450, 640, "예비 펌프", ha="center", color=COL["예비 펌프"], fontweight="bold", fontsize=12)
    ax.text(1150, 165, "빠른 수리", ha="center", color="#a86b00", fontweight="bold", fontsize=12)
    ax.text(1800, 70, "지금 그대로", ha="center", color=INK, fontweight="bold", fontsize=11)
    ax.plot(L.MTTF, L.DEAD, "o", color=RED, ms=9); ax.annotate("오늘의 양식장", (L.MTTF, L.DEAD), (640, 420), color=RED, fontweight="bold", arrowprops=dict(arrowstyle="-", color=RED))
    ax.grid(False); ax.set_xlabel("펌프 한 대의 평균 고장 간격 (h)"); ax.set_ylabel("전면 정지의 손해 (만 원/h)")


@fig("episodes", kind="plot", size=(8, 3.6))
def episodes(ax):
    t = np.linspace(0, 24, 100)
    for n in ("예비 펌프", "빠른 수리"):
        f, m = M[n][2] * 8760, M[n][1] / M[n][2]
        ax.plot(t, f * np.exp(-t / m) * 100, color=COL[n], lw=2.2, label=f"{n}: 100년에 {100 * f:.1f}번, 한 번에 평균 {m:.0f}시간")
        ax.plot(2, 100 * f * math.exp(-2 / m), "o", color=COL[n]); ax.text(2.4, 100 * f * math.exp(-2 / m) + .6, f"{100 * f * math.exp(-2 / m):.1f}번")
    ax.axvline(2, color=RED, ls=":"); ax.text(2.2, 19, "물고기가 버티는 2시간", color=RED)
    ax.set_xlim(0, 24); ax.set_ylim(0, 21); ax.set_xlabel("정지의 길이 t (h)"); ax.set_ylabel("t 보다 긴 정지 (번/100년)"); ax.legend(loc="center right")


run(__file__)
