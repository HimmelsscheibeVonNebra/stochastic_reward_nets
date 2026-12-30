"""10회차 그림 — 축제의 이동식 발전기."""
import random

from srnfig import *

L = lab(10)
T = np.linspace(0, L.HOURS, 101)
P = lambda n, t, start=0: L.uniform(n, float(t), start)[0][n]
AREA = lambda n, t, start=0: L.uniform(n, float(t), start)[1][n]
HATCH = "#d98a00"


def gen(ax, x, y, label, ok=True, dashed=False):
    c, f = (INDIGO, INDIGO_SOFT) if ok else (RED, RED_SOFT)
    if dashed:
        c, f = MUTED, PAPER
    b = box(ax, x, y, 16, 9, label, fc=f, ec=c, fs=10.5, dashed=dashed)
    for dx in (-5, 5):
        ax.add_patch(Circle((x + dx, y - 5.6), 1.4, color=c, zorder=3))
    return b


@fig("scene", size=(8, 4.1))
def scene(ax):
    text(ax, 32, 47.5, "강변 음악 축제, 정오부터 밤 10시까지", fs=13, bold=True)
    ax.plot([2, 98], [10, 10], color=LINE, lw=2)
    ax.add_patch(Rectangle((4, 10), 34, 6, facecolor=GRAY_SOFT, edgecolor=INK, lw=1.5, zorder=2))
    ax.plot([5, 5], [16, 38], color=INK, lw=2.5); ax.plot([37, 37], [16, 38], color=INK, lw=2.5); ax.plot([5, 37], [38, 38], color=INK, lw=2.5)
    for x in (12, 21, 30):
        ax.add_patch(plt.Polygon([(x, 37.5), (x - 4, 25), (x + 4, 25)], closed=True, facecolor=AMBER_SOFT, edgecolor="none", zorder=1))
        ax.add_patch(Circle((x, 37), 1.2, color=AMBER, zorder=3))
    for x, c in ((14, INDIGO), (21, RED), (28, INDIGO)):
        person(ax, x, 16, s=7.5, color=c)
    text(ax, 21, 13, "본공연 밤 8시", fs=10)
    for x in range(5, 40, 5):
        person(ax, x, 1.2, s=6, color=MUTED)
    gen(ax, 56, 17.5, "발전기 1"); gen(ax, 78, 17.5, "발전기 2?", dashed=True)
    ax.plot([38, 47.6], [18, 18], color=INK, lw=2); text(ax, 43, 21, "전선", fs=9.5, color=MUTED)
    person(ax, 93, 10.4, s=8.5, color=GREEN); text(ax, 93, 21.5, "정비 기사", fs=10, color=GREEN)
    box(ax, 58, 35, 30, 11, "한 시간 끊기면\n손해 300만 원", fc=RED_SOFT, ec=RED, fs=10.5)
    box(ax, 84, 35, 20, 11, "한 대 더 빌리면\n150만 원", fc=AMBER_SOFT, ec=HATCH, fs=10.5)
    text(ax, 71, 4.5, "평균 12시간에 한 번 고장, 수리는 평균 2시간", fs=10, color=MUTED)


@fig("net", size=(8, 3.8))
def net(ax):
    up, dn = place(ax, 20, 25, "Up", 2), place(ax, 62, 25, "Down", 0)
    f, r = timed(ax, 41, 36, "Fail"), timed(ax, 41, 14, "Repair", side="below")
    arc(ax, up, f); arc(ax, f, dn); arc(ax, dn, r); arc(ax, r, up)
    text(ax, 55, 40, "무한 서버: 도는 대수 × 1/12", fs=9.5, color=MUTED, ha="left")
    text(ax, 50, 10, "단일 서버: 기사 한 명, 1/2", fs=9.5, color=MUTED, ha="left")
    box(ax, 85, 25, 24, 13, "처음 marking (2, 0) 이\n답에 들어간다", fc=AMBER_SOFT, ec=HATCH, fs=10)
    text(ax, 9, 14, "보상: #Up = 0 이면 1", fs=9.5, color=RED)


@fig("states", size=(8, 2.9))
def states(ax):
    fc, ec = (INDIGO_SOFT, INDIGO_SOFT, RED_SOFT), (INDIGO, INDIGO, RED)
    now = L.uniform(2, L.SHOW)[0]; end = (.72, .24, .04)
    st = [state(ax, 16 + 34 * i, 25, s, "", w=17, fc=fc[i], ec=ec[i]) for i, s in enumerate(("2대", "1대", "0대: 정전"))]
    for i in range(2):
        both(ax, st[i], st[i + 1], f"{2 - i}/12", "1/2", rad=.3)
    for i in range(3):
        text(ax, 16 + 34 * i, 11.8, f"처음 {1 if i == 0 else 0}\n8시간 뒤 {now[i]:.4f}\n장기 {end[i]:.2f}", fs=9.5, color=MUTED)
    text(ax, 50, 3.4, "출발은 2대에서 확률 1. 흐름이 균형을 찾아가는 동안 확률이 시각마다 다르다.", fs=10, color=MUTED)


@fig("timeline", kind="plot", size=(8, 3.6))
def timeline(ax):
    """두 대의 하루 한 번: 수리는 먼저 고장 난 것부터."""
    for seed in range(400):
        rng, t, down, since = random.Random(seed), 0.0, [], [0.0, 0.0]
        spans = [[], []]; kind = ["가동", "가동"]; power, last = [], 0.0

        def flip(i, now, new):
            spans[i].append((since[i], now, kind[i])); since[i], kind[i] = now, new
        while True:
            up = [i for i in (0, 1) if i not in down]
            a, b = len(up) / L.MTTF, 1 / L.MTTR if down else 0
            nt = t + rng.expovariate(a + b)
            power.append((t, min(nt, L.HOURS), "전기 있음" if up else "정전"))
            t = nt
            if t >= L.HOURS:
                break
            if rng.random() * (a + b) < a:
                i = rng.choice(up); flip(i, t, "차례 기다림" if down else "수리 중"); down.append(i)
            else:
                flip(down.pop(0), t, "가동")
                if down:
                    flip(down[0], t, "수리 중")
        for i in (0, 1):
            flip(i, L.HOURS, "")
        dark = sum(b - a for a, b, k in power if k == "정전")
        if .7 < dark < 1.3 and len(power) >= 7:
            break
    col = {"가동": INDIGO_SOFT, "수리 중": GREEN, "차례 기다림": AMBER, "전기 있음": BLUE_SOFT, "정전": RED}
    bars(ax, [("발전기 1", spans[0]), ("발전기 2", spans[1]), ("무대 전기", power)], col)
    for k, c in col.items():
        ax.bar(0, 0, color=c, label=k)
    ax.axvline(L.SHOW, color=INK, ls=":"); ax.text(L.SHOW + .1, .42, "본공연", fontsize=9.5)
    ax.set_xlim(0, L.HOURS); ax.set_xticks(range(0, 11, 2), [f"{12 + h}시" for h in range(0, 11, 2)]); ax.grid(axis="y", visible=False)
    ax.set_xlabel(f"어느 하루의 예시 (정전 {dark:.2f}시간)"); ax.legend(ncol=5, loc="upper center", bbox_to_anchor=(.5, 1.17), frameon=False, fontsize=9.5)


@fig("curves", kind="plot", size=(8, 3.8))
def curves(ax):
    for n, c, lim in ((1, RED, 1 / 7), (2, INDIGO, .04)):
        ax.plot(T, [P(n, t) for t in T], color=c, lw=2.3, label=f"발전기 {n}대"); ax.axhline(lim, color=c, ls="--", lw=1.2)
        ax.text(.1 if n == 1 else 1.4, lim + .003, f"장기 값 {lim:.4f}", color=c, fontsize=9.5)
        y = P(n, L.SHOW); ax.plot(L.SHOW, y, "o", color=c); ax.text(L.SHOW + .12, y - .011, f"{y:.4f}", color=c, fontweight="bold")
    ax.axvline(L.SHOW, color=MUTED, ls=":"); ax.text(L.SHOW - .1, .08, "본공연 시작", ha="right", color=MUTED)
    ax.set_xlim(0, 10); ax.set_ylim(0, .165); ax.set_xlabel("축제 시작부터 지난 시간 (h)"); ax.set_ylabel("그 순간 정전일 확률"); ax.legend(loc="center left", bbox_to_anchor=(.38, .53))


@fig("area", panels=("plot", "plot"), size=(8.4, 3.7))
def area(axes):
    a, b = axes; y = [P(1, t) for t in T]
    style(a, "시간 (h)", "정전 확률", "발전기 한 대: 곡선 아래 넓이"); a.fill_between(T, y, color=RED_SOFT); a.plot(T, y, color=RED, lw=2)
    a.plot([0, 10], [1 / 7] * 2, color=MUTED, ls="--"); a.text(5.6, .06, f"넓이 = {L.dark[1]:.3f} h", ha="center", fontweight="bold", color=RED)
    a.annotate("빠진 넓이:\n처음엔 멀쩡했으므로", (.9, .11), (1.6, .162), fontsize=9.5, color=MUTED, arrowprops=dict(arrowstyle="-", color=MUTED)); a.set_ylim(0, .2); a.set_xlim(0, 10)
    style(b, "축제 길이 s (h)", "평균 정전 시간 (h)", "s 시간까지 쌓인 정전")
    for n, c, lim in ((1, RED, 1 / 7), (2, INDIGO, .04)):
        b.plot(T, [AREA(n, t) for t in T], color=c, lw=2.2, label=f"발전기 {n}대"); b.plot(T, lim * T, color=c, ls="--", lw=1.1)
        b.text(9.9, .88, f"{L.dark[n]:.3f}", ha="right", color=c, fontweight="bold") if n == 1 else b.text(9.9, .1, f"{L.dark[n]:.3f}", ha="right", color=c, fontweight="bold")
    b.plot([], [], color=MUTED, ls="--", label="장기 값 × s"); b.legend(loc="upper left"); b.set_xlim(0, 10); b.set_ylim(0, 1.55)


@fig("cost", kind="plot", size=(8, 3.5))
def cost(ax):
    x = np.linspace(0, 500, 11); be = L.RENT / (L.dark[1] - L.dark[2])
    ax.plot(x, L.dark[1] * x, color=RED, lw=2.2, label="한 대로 버틴다"); ax.plot(x, L.RENT + L.dark[2] * x, color=INDIGO, lw=2.2, label="한 대 더 빌린다")
    ax.plot(be, L.dark[1] * be, "o", color=INK); ax.text(be + 8, L.dark[1] * be - 32, f"갈림점 {be:.0f}만 원/h", fontweight="bold")
    ax.axvline(L.LOSS, color=MUTED, ls=":"); ax.text(L.LOSS + 6, 12, "이 축제: 300", color=MUTED)
    for y, c, d in ((L.dark[1] * L.LOSS, RED, 22), (L.RENT + L.dark[2] * L.LOSS, INDIGO, -36)):
        ax.plot(L.LOSS, y, "o", color=c); ax.text(L.LOSS + (-6 if d > 0 else 6), y + d, f"{y:.0f}만", color=c, ha="right" if d > 0 else "left", fontweight="bold")
    ax.set_xlim(0, 500); ax.set_ylim(0, 620); ax.set_xlabel("정전 한 시간의 손해 (만 원)"); ax.set_ylabel("평균 비용 (만 원)"); ax.legend(loc="upper left")


@fig("clock", size=(8.4, 4.5))
def clock(ax):
    """균등화: 포아송 시계와, 종이 울릴 때마다 한 걸음."""
    text(ax, 50, 50.3, "시계가 울릴 때마다 한 걸음, 제자리걸음도 센다", fs=13, bold=True)
    _, q = L.rates(2); p = [[(i == j) + q[i][j] / L.CLOCK for j in range(3)] for i in range(3)]
    b = [box(ax, 18 + 32 * i, 36, 15, 8, s, fc=RED_SOFT if i == 2 else INDIGO_SOFT, ec=RED if i == 2 else INDIGO) for i, s in enumerate(("2대", "1대", "0대"))]
    fr = lambda x: f"{x.numerator}/{x.denominator}"
    from fractions import Fraction as F
    pr = [[fr(F(x).limit_denominator(100)) for x in r] for r in p]
    for i in range(2):
        both(ax, b[i], b[i + 1], pr[i][i + 1], pr[i + 1][i], rad=.25)
    for i in range(3):
        text(ax, 18 + 32 * i, 44.2, f"제자리 {pr[i][i]}", fs=9.5, color=MUTED)
    for seed in range(1000):                                # 점이 서로 겹치지 않고 0대까지 가는 예를 고른다
        rng = random.Random(seed); t, k, gap, seen = 0.0, 0, 9.0, set()
        while (d := rng.expovariate(L.CLOCK)) + t <= 10:
            t += d; gap = min(gap, d); k = rng.choices(range(3), p[k])[0]; seen.add(k)
        if gap > .45 and 2 in seen and k != 2:
            break
    rng = random.Random(seed); t, k, pts = 0.0, 0, [(0.0, 0)]
    X = lambda t: 10 + t * 8.2
    ax.plot([X(0), X(10)], [7, 7], color=INK, lw=1.5)
    for h in range(0, 11, 2):
        ax.plot([X(h)] * 2, [6.3, 7], color=INK, lw=1.2); text(ax, X(h), 4.2, f"{h}h", fs=9.5, color=MUTED)
    while True:
        t += rng.expovariate(L.CLOCK)
        if t > 10:
            break
        nk = rng.choices(range(3), p[k])[0]
        ax.plot([X(t)] * 2, [7, 23], color=LINE, lw=1, ls=":"); ax.add_patch(Circle((X(t), 7), .9, color=GREEN if nk != k else MUTED, zorder=5))
        k = nk; pts.append((t, k))
    Y = [22, 17, 12]; end = [p_[0] for p_ in pts[1:]] + [10]
    for (a, k), e in zip(pts, end):
        ax.plot([X(a), X(e)], [Y[k]] * 2, color=RED if k == 2 else INDIGO, lw=3, solid_capstyle="butt")
    for k, s in enumerate(("2대", "1대", "0대")):
        text(ax, 7.5, Y[k], s, fs=9.5, ha="right")
    note(ax, 50, 1, "초록 점은 상태가 바뀐 종소리, 회색 점은 제자리걸음. 시계는 어느 상태에서나 시간당 2/3번 울린다.", fs=9.5)


@fig("truncate", panels=("plot", "plot"), size=(8.4, 3.7))
def truncate(axes):
    a, b = axes; ks = np.arange(0, 26); m = L.CLOCK * L.HOURS
    w = np.array([math.exp(-m + k * math.log(m) - math.lgamma(k + 1)) for k in range(60)])
    style(a, "종이 울린 횟수 k", "확률", f"10시간 동안의 종소리 (평균 {m:.2f}번)"); a.bar(ks, w[:26], color=INDIGO, width=.7)
    _, q = L.rates(2); Pm = np.eye(3) + np.array(q) / L.CLOCK; v, s, err = np.array([1., 0, 0]), 0, []
    exact = L.uniform(2, L.HOURS, eps=1e-15)[0][2]
    for k in range(31):
        s += w[k] * v[2]; err.append(exact - s); v = v @ Pm
    style(b, "더한 항의 마지막 번호 K", None, "급수를 끊을 때의 오차"); kk = np.arange(31); tail = np.array([w[k + 1:].sum() for k in kk])
    b.semilogy(kk, tail, color=RED, lw=2, label="한계 P(N > K)"); b.semilogy(kk[:25], err[:25], color=INDIGO, lw=2, label="실제 오차"); b.legend(); b.set_ylim(1e-10, 3)
    ex = range(-10, 1, 2); b.set_yticks([10.0**e for e in ex], ["1" if e == 0 else "0.01" if e == -2 else "10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")) for e in ex]); b.minorticks_off()


@fig("spread", kind="plot", size=(8, 3.7))
def spread(ax):
    edges = [0, .5, 1, 2, 3, 4, 10]
    for j, (n, c) in enumerate(((1, RED), (2, INDIGO))):
        r = np.array([L.festival(n, rng) for rng in [random.Random(3)] for _ in range(100_000)])
        v = [np.mean(r == 0)] + [np.mean((r > lo) & (r <= hi)) for lo, hi in zip(edges, edges[1:])]
        b = ax.bar(np.arange(7) + (j - .5) * .4, np.array(v) * 100, .38, color=c, label=f"발전기 {n}대 (평균 {L.dark[n]:.2f}시간)")
        ax.bar_label(b, [f"{100 * x:.1f}" for x in v], fontsize=9, padding=2)
    ax.set_xticks(range(7), ["정전 없음"] + ["~0.5h", "~1h", "~2h", "~3h", "~4h", "4h 초과"]); ax.set_ylabel("그런 축제의 비율 (%)"); ax.set_xlabel("축제 하루의 정전 시간"); ax.set_ylim(0, 98); ax.legend()


run(__file__)
