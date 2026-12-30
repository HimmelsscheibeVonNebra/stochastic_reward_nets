"""7회차 그림 — 지하철역 에스컬레이터: 정상상태 분포."""
from srnfig import *

L = lab(7)
COL = {"Run": INDIGO, "Check": "#d98a00", "Broken": RED}
SOFT = {"Run": INDIGO_SOFT, "Check": AMBER_SOFT, "Broken": RED_SOFT}
KO = dict(zip(L.PLACES, L.KOREAN))
Q = np.array(L.q)


def at(q, p0, ts):
    """p(t) = p(0)·e^(Qt) 를 고윳값 분해로 구한다."""
    w, v = np.linalg.eig(np.array(q).T)
    c = np.linalg.solve(v, np.array(p0, float))
    return np.array([(v @ (c * np.exp(w * t))).real for t in ts])


@fig("scene", size=(8, 4))
def scene(ax):
    text(ax, 50, 47, "깊은 승강장에서 올라오는 단 하나의 에스컬레이터", fs=13, bold=True)
    ax.add_patch(Rectangle((0, 0), 100, 6, color=GRAY_SOFT, zorder=0))
    ax.add_patch(nf.Polygon([(8, 6), (17, 6), (59, 34), (68, 34), (68, 29.5), (61, 29.5), (19, 1.5), (8, 1.5)], closed=True, facecolor=INDIGO_SOFT,
                            edgecolor=INDIGO, lw=1.6, zorder=1))
    for k in range(12):
        x, y = 18 + k * 3.23, 6.6 + k * 2.15
        ax.plot([x, x + 3.23, x + 3.23], [y, y, y + 2.15], color=INDIGO, lw=1.3, zorder=2)
    for x, y, c in ((5, 6, MUTED), (11.5, 6, INDIGO), (27, 12.9, GREEN), (40, 21.5, INDIGO), (53, 30.1, GREEN)):
        person(ax, x, y, s=9, color=c)
    ax.plot([68, 100], [29.5, 29.5], color=INK, lw=1.8)
    text(ax, 75.5, 26.5, "출구 층", fs=10, color=MUTED)
    person(ax, 76, 29.8, s=9, color="#d98a00"); text(ax, 80.5, 34, "역장", fs=10.5, ha="left")
    for i, (s, c, e) in enumerate((("정상: 돈다", INDIGO_SOFT, INDIGO), ("점검: 평균 2시간", AMBER_SOFT, AMBER), ("고장: 수리 평균 20시간", RED_SOFT, RED))):
        box(ax, 81, 20 - 6.6 * i, 32, 5.4, s, fc=c, ec=e, fs=10.5)


def net(ax, where, ox=0, oy=0, k=1.0, hot=None, names=True, r=4.2):
    P = lambda x, y: (ox + x * k, oy + y * k)
    n = lambda s: s if names else ""
    f = lambda t: AMBER if hot == t else WHITE
    S = {}
    for nm, x, y, side in (("Run", 12, 24, "left"), ("Broken", 82, 38, "right"), ("Check", 82, 10, "right")):
        S[nm] = place(ax, *P(x, y), "", int(where == nm), r=r, ec=COL[nm])
        if names:
            text(ax, *P(x, y - 6.8 if nm != "Broken" else y + 6.8), f"{nm} {KO[nm]}", fs=10.5)
    h, w = 9 * k, 3.2 * k ** .5
    fail = timed(ax, *P(47, 38), n("Fail"), w=w, h=h, fc=f("Fail"))
    chk = timed(ax, *P(47, 24), n("ToCheck"), w=w, h=h, fc=f("ToCheck"))
    ok = timed(ax, *P(47, 10), n("Pass"), side="below", w=w, h=h, fc=f("Pass"))
    rep = timed(ax, *P(82, 24), "", w=h, h=w, fc=f("Repair"))
    if names:
        text(ax, *P(88, 24), "Repair", fs=10.5, ha="left")
    for a, b in ((S["Run"], fail), (fail, S["Broken"]), (S["Run"], chk), (chk, S["Check"]), (S["Check"], ok), (ok, S["Run"]),
                 (S["Broken"], rep), (rep, S["Check"])):
        arc(ax, a, b)
    return P


@fig("net", size=(8, 4.2))
def fig_net(ax):
    net(ax, "Run", oy=2)
    note(ax, 57, 45.5, "평균 400시간", fs=10); note(ax, 58, 30, "평균 100시간", fs=10)
    note(ax, 58, 6.5, "평균 2시간", fs=10); note(ax, 88, 21.8, "평균 20시간", fs=10, ha="left")


@fig("tokengame", size=(8, 5.8))
def tokengame(ax):
    for i, (wh, hot, t) in enumerate((("Run", "Fail", "① 돌다가 고장 난다"), ("Broken", "Repair", "② 수리한다"), ("Check", "Pass", "③ 안전 점검을 받는다"), ("Run", None, "④ 다시 돈다"))):
        ox, oy = 3 + 50 * (i % 2), 40 - 34 * (i // 2)
        net(ax, wh, ox, oy, k=.48, hot=hot, names=False, r=3)
        text(ax, ox + 22, oy + 26.5, t, fs=11, bold=True)
        text(ax, ox + 2, oy + 19, KO["Run"], fs=9.5, color=COL["Run"]); text(ax, ox + 45, oy + 18.2, KO["Broken"], fs=9.5, color=COL["Broken"])
        text(ax, ox + 45, oy + 4.8, KO["Check"], fs=9.5, color=COL["Check"])
    note(ax, 50, 2.5, "주황색 막대가 다음에 발화한다. 토큰은 늘 하나이고, 있는 자리가 곧 상태다.", fs=10)


@fig("timeline", kind="plot", size=(8, 3.1))
def timeline(ax):
    rng, s, t, end = L.random.Random(12), "Run", 0.0, 1500.0
    rows = {k: [] for k in L.PLACES}
    while t < end:
        out = [(b, 1 / d) for _, a, b, d in L.net if a == s]
        u = min(end, t + rng.expovariate(sum(r for _, r in out)))
        rows[s].append((t, u, s)); t = u
        s = rng.choices([b for b, _ in out], [r for _, r in out])[0]
    for i, (k, v) in enumerate(rows.items()):
        ax.barh([-i] * len(v), [b - a for a, b, _ in v], left=[a for a, _, _ in v], height=.6, color=COL[k], edgecolor=COL[k], linewidth=.9 if i else 0)
    ax.set_yticks([0, -1, -2], [f"{KO[k]} ({sum(b - a for a, b, _ in v) / end:.0%})" for k, v in rows.items()])
    ax.set_xlabel("운행 시간 (h)"); ax.set_xlim(-10, end + 10)


def tri(ax, labels, big=False):
    pos = {"Run": (17, 26), "Broken": (83, 42), "Check": (83, 10)}
    return {k: box(ax, x, y, 22, 11, labels(k), fc=SOFT[k], ec=COL[k], fs=11.5) for k, (x, y) in pos.items()}


@fig("states", size=(8, 4.2))
def states(ax):
    S = tri(ax, lambda k: f"{KO[k]}\nπ = {L.pi[L.PLACES.index(k)]:.4f}")
    arrow(ax, (28.6, 30), (71.4, 41), "1/400", color=RED, off=2.6)
    arrow(ax, (28.6, 24.5), (71.4, 13.5), "1/100", color="#d98a00", off=2.6)
    arrow(ax, (71.4, 8.5), (22, 20), "1/2", color=GREEN, off=-3, pos=.45)
    arrow(ax, S["Broken"], S["Check"], color=GREEN); text(ax, 87.5, 26, "1/20", fs=9.5, color=GREEN)


@fig("balance", size=(8, 4.4))
def balance(ax):
    S = tri(ax, lambda k: KO[k])
    f = L.flow
    w = lambda v: 1 + .6 * v
    lab_ = lambda n: f"{n} {f[n]:.2f}회"
    arrow(ax, (28.6, 30), (71.4, 41), lab_("Fail"), color=RED, lw=w(f["Fail"]), off=3)
    arrow(ax, (28.6, 25.5), (71, 14.5), lab_("ToCheck"), color="#d98a00", lw=w(f["ToCheck"]), off=4.4, pos=.55)
    arrow(ax, (71, 7), (20, 19.6), lab_("Pass"), color=GREEN, lw=w(f["Pass"]), off=-4.2, pos=.5)
    arrow(ax, S["Broken"], S["Check"], color=GREEN, lw=w(f["Repair"])); text(ax, 80.5, 26, lab_("Repair"), fs=9.5, color=GREEN, ha="right")
    note(ax, 50, 52, "한 달 600시간 동안 일어나는 평균 횟수. 화살표의 굵기가 횟수다.", fs=10)


@fig("converge", panels=("plot", "plot"), size=(8.4, 3.6))
def converge(axes):
    t = np.linspace(0, 100, 301)
    for k, s in enumerate(L.PLACES):
        p = at(Q, np.eye(3)[k], t)
        axes[0].plot(t, p[:, 0], color=COL[s], lw=2, label=f"{KO[s]}에서 출발")
        axes[1].semilogy(t, abs(p[:, 0] - L.pi[0]), color=COL[s], lw=2)
    axes[0].axhline(L.pi[0], color=MUTED, ls=":", lw=1.2); axes[0].legend(loc="lower right")
    style(axes[0], "지난 시간 (h)", None, "정상일 확률"); style(axes[1], "지난 시간 (h)", None, "장기 값과의 차이 (로그 눈금)")
    axes[1].set_ylim(1e-4, 1.5); axes[1].set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1], ["0.0001", "0.001", "0.01", "0.1", "1"])


@fig("methods", panels=("plot", "plot"), size=(8.4, 3.6))
def methods(axes):
    p, err, h = [0, 0, 1.0], [], 1 / max(-Q.diagonal())
    for _ in range(300):
        p = L.step(p, L.q, h); err.append(max(abs(a - b) for a, b in zip(p, L.pi)))
    axes[0].semilogy(range(1, 301), err, color=INDIGO, lw=2); axes[0].set_ylim(1e-15, 2)
    axes[0].set_yticks([1e-15, 1e-10, 1e-5, 1], ["10⁻¹⁵", "10⁻¹⁰", "10⁻⁵", "1"])
    style(axes[0], "되풀이한 횟수", "π 와의 차이", "반복법 (고장에서 출발)")
    hours = [300, 1000, 3000, 10_000, 30_000, 100_000]
    rng = L.random.Random(1)
    for i, H in enumerate(hours):
        v = [L.simulate(L.net, H, rng)[0][0] for _ in range(14)]
        axes[1].plot([H] * len(v), v, "o", color="#d98a00", ms=4, alpha=.6)
    axes[1].axhline(L.pi[0], color=INDIGO, lw=1.6); axes[1].set_xscale("log"); axes[1].set_xticks([1000, 10_000, 100_000], ["1천", "1만", "10만"])
    style(axes[1], "지켜본 운행 시간 (h)", None, "토큰 게임이 잰 정상 비율")


@fig("visits", kind="plot", size=(8, 2.9))
def visits(ax):
    v = [L.flow["Pass"], L.flow["Pass"], L.flow["Fail"]]
    rows = (("들른 횟수의 비율", [x / sum(v) for x in v]), ("머문 시간의 비율 π", L.pi))
    for y, (n, vals) in enumerate(rows):
        left = 0
        for k, x in zip(L.PLACES, vals):
            ax.barh(n, x, left=left, color=COL[k], height=.55, label=KO[k] if not y else None)
            if x > .06:
                ax.text(left + x / 2, y, f"{x:.3f}", ha="center", va="center", color=WHITE, fontsize=10.5)
            left += x
        if y:
            ax.text(1.01, y, f"점검 {vals[1]:.3f}\n고장 {vals[2]:.3f}", va="center", fontsize=10)
    ax.invert_yaxis(); ax.set_xlim(0, 1.13); ax.set_xticks([0, .2, .4, .6, .8, 1]); ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.45, 1.24), frameon=False)


@fig("design", kind="plot", size=(8, 3.7))
def design(ax):
    x = np.linspace(.2, 30, 80)
    up = lambda **k: L.direct(L.generator(L.model(**k)))[0]
    for c, col in ((2.0, INDIGO), (1.0, GREEN)):
        ax.plot(x, [up(repair=r, check=c) for r in x], color=col, lw=2, label=f"점검 평균 {c:.0f}시간")
    ax.axhline(L.GOAL, color=RED, ls="--", lw=1.4); ax.text(30, L.GOAL + .0015, "목표 0.95", color=RED, ha="right", fontsize=10)
    for r, s, off in ((20, "지금", (6, 6)), (10, "빠른 수리", (6, 6))):
        y = up(repair=r); ax.plot([r], [y], "o", color=INDIGO, ms=8); ax.annotate(f"{s} {y:.4f}", (r, y), textcoords="offset points", xytext=(-8, -16), ha="right", fontsize=10)
    ax.set_xlabel("수리 한 건의 평균 시간 (h)"); ax.set_ylabel("정상 비율"); ax.legend(loc="lower left"); ax.set_ylim(.895, 1)


@fig("simplex", panels=("canvas", "canvas"), size=(8.4, 4.3))
def simplex(axes):
    V = np.array([[50, 84], [12, 18], [88, 18]], float)
    old = np.array([[-4 / 1600, 1 / 1600, 3 / 1600], [0, 0, 0], [0, 0, 0]])
    ts = np.concatenate([[0], np.logspace(-1, 4, 200)])
    for ax, q, names, title in ((axes[0], Q[np.ix_([0, 1, 2], [0, 1, 2])], ("정상", "점검", "고장"), "지금의 모델: 모두 한 점으로"),
                                (axes[1], old, ("운행", "폐쇄", "교체"), "돌아오지 않는 모델: 제각각")):
        text(ax, 50, 97, title, fs=11.5, bold=True)
        ax.add_patch(nf.Polygon(V, closed=True, facecolor=WHITE, edgecolor=INK, lw=1.5, zorder=1))
        for (x, y), n, d in zip(V, names, (4.5, -5, -5)):
            text(ax, x, y + d, n, fs=10.5)
        for p0, c in (((0, 1, 0), "#d98a00"), ((0, 0, 1), RED), ((.2, .2, .6), GREEN), ((.35, .6, .05), BLUE), ((1, 0, 0), INDIGO)):
            xy = at(q, p0, ts) @ V if q is not old else np.array([[p0[0] * math.exp(-t / 400), p0[1] + p0[0] * (1 - math.exp(-t / 400)) / 4, p0[2] + p0[0] * (1 - math.exp(-t / 400)) * 3 / 4] for t in ts]) @ V
            ax.plot(*xy.T, color=c, lw=2, zorder=3); ax.plot(*xy[0], "o", color=c, ms=5, zorder=4)
            ax.plot(*xy[-1], "s" if q is old else "*", color=c if q is old else INK, ms=8 if q is old else 13, zorder=6)
    end = np.array(L.pi) @ V
    text(axes[0], end[0] + 6, end[1] + 1, "π", fs=13, bold=True, ha="left")
    axes[1].plot([V[1][0], V[2][0]], [18, 18], color=MUTED, lw=5, alpha=.35, zorder=2)
    text(axes[1], 50, 7, "굵은 변의 모든 점이 πQ = 0 을 만족한다", fs=10, color=MUTED)
    text(axes[0], 50, 7, "동그라미에서 출발해 별에서 만난다", fs=10, color=MUTED)


@fig("skip", kind="plot", size=(8, 3.6))
def skip(ax):
    x = np.linspace(150, 600, 91)
    y = [L.direct(L.generator(L.model(check_every=1e12, fail_every=f)))[0] for f in x]
    ax.plot(x, y, color=RED, lw=2, label="정기 점검을 없앤 경우")
    ax.axhline(L.pi[0], color=INDIGO, lw=2, label=f"지금: 점검하고 400시간마다 고장 ({L.pi[0]:.4f})")
    cut = float(np.interp(L.pi[0], y, x))
    ax.axvline(cut, color=MUTED, ls=":", lw=1.3); ax.text(cut + 6, .875, f"경계 {cut:.0f}시간", fontsize=10, color=MUTED)
    ax.plot([400], [L.rows["정기 점검을 없앰"]], "o", color=RED, ms=8); ax.annotate(f"점검이 고장과 무관하다면 {L.rows['정기 점검을 없앰']:.4f}", (400, L.rows["정기 점검을 없앰"]), textcoords="offset points", xytext=(12, -14), fontsize=10)
    ax.set_xlabel("점검을 없앤 뒤 고장까지의 평균 시간 (h)"); ax.set_ylabel("정상 비율"); ax.set_ylim(.865, .985); ax.set_yticks([.88, .9, .92, .94, .96, .98]); ax.set_xlim(140, 610); ax.legend(loc="lower right")


run(__file__)
