"""12회차 그림 — 백신 냉장고의 하룻밤."""
import random

from matplotlib.patches import Polygon

from srnfig import *

L = lab(12)
P, TEMP = L.truth, lambda h: 2 + 2 * h


def pmf(k, n, q):
    return math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(q) + (n - k) * math.log(1 - q))


@fig("scene", size=(8, 4.2))
def scene(ax):
    ax.add_patch(Rectangle((0, 0), 100, 7, color=GRAY_SOFT, zorder=0))
    ax.add_patch(Rectangle((4, 26), 17, 17, facecolor=INK, edgecolor=MUTED, lw=2, zorder=1))
    ax.add_patch(Circle((15.5, 38), 2.6, color=AMBER_SOFT, zorder=2)); ax.add_patch(Circle((16.7, 38.8), 2.3, color=INK, zorder=2))
    ax.add_patch(Polygon([(10.5, 41), (7, 34.5), (9.8, 34.5), (8, 29), (13, 36.2), (10.2, 36.2), (12.3, 41)], color=AMBER, zorder=3))
    text(ax, 12.5, 22.5, "정전이 잦은 밤", fs=10)
    ax.add_patch(Rectangle((29, 7), 22, 33, facecolor=WHITE, edgecolor=INDIGO, lw=2.2, zorder=2))
    ax.add_patch(Rectangle((31, 10), 18, 20, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.4, zorder=3))
    for y in (11, 17.5, 24):
        ax.plot([31.5, 48.5], [y, y], color=BLUE, lw=1.2, zorder=4)
        for x in (33.5, 37.5, 41.5, 45.5):
            ax.add_patch(Rectangle((x - 1, y), 2, 3.4, facecolor=GREEN_SOFT, edgecolor=GREEN, lw=1, zorder=4))
    box(ax, 40, 35, 14, 5.4, "6 ℃", fc=RED_SOFT, ec=RED, fs=12, bold=True)
    text(ax, 40, 43.5, "백신 냉장고", fs=11, bold=True)
    person(ax, 60, 7, s=14, color=GREEN)
    text(ax, 60, 24, "보건소 약사", fs=10, color=GREEN)
    box(ax, 83, 43, 30, 10, "2 ℃ 에서 시작해\n8 ℃ 에 닿으면 모두 버린다", fc=RED_SOFT, ec=RED, fs=10.5)
    box(ax, 83, 30, 30, 10, "그럴 확률이 5% 를 넘으면\n야간 당직을 세운다", fc=AMBER_SOFT, ec=AMBER, fs=10.5)
    box(ax, 83, 17, 30, 10, "밤을 몇 번 흉내 내야\n답을 믿을 수 있나?", fc=INDIGO_SOFT, ec=INDIGO, fs=10.5)


@fig("net", size=(8, 4.2))
def net(ax):
    on, off = place(ax, 14, 26, "On", 1, side="left"), place(ax, 50, 26, "Off", side="below")
    heat = place(ax, 86, 26, "Heat", side="right")
    cut, res = timed(ax, 32, 41, "Cut"), timed(ax, 32, 25, "", w=3.2, h=7)
    text(ax, 32, 31, "Restore", fs=10.5)
    warm, cool = timed(ax, 68, 38, "Warm"), timed(ax, 50, 9, "Cool", side="below")
    arc(ax, on, cut); arc(ax, cut, off); arc(ax, (45.6, 25), (34, 25)); arc(ax, (30, 25), (18.6, 25))
    arc(ax, off, warm, rad=.16); arc(ax, warm, off, rad=.16); arc(ax, warm, heat)
    arc(ax, heat, cool); arc(ax, on, cool, rad=.14); arc(ax, cool, on, rad=.14)
    note(ax, 32, 50.5, f"평균 {L.POWER_ON:.0f}분", fs=10); note(ax, 32, 34, f"평균 {L.OUTAGE:.0f}분", fs=10)
    note(ax, 68, 47.5, f"평균 {L.WARM:.0f}분, 2도씩", fs=10); note(ax, 63, 5, f"평균 {L.COOL:.0f}분, 2도씩", fs=10)
    note(ax, 86, 41, "토큰 셋 = 8 ℃\n(모든 전이를 막는다)", fs=10, color=RED)


@fig("states", size=(8, 3.5))
def states(ax):
    xs = (13, 38, 63)
    up = [state(ax, x, 36, f"전기 있음, {TEMP(h)}℃", w=17, h=8, fs=10, fc=GREEN_SOFT, ec=GREEN) for h, x in enumerate(xs)]
    dn = [state(ax, x, 14, f"정전, {TEMP(h)}℃", w=17, h=8, fs=10, fc=AMBER_SOFT, ec=AMBER) for h, x in enumerate(xs)]
    end = state(ax, 89, 14, f"{TEMP(L.LIMIT)}℃ 닿음", w=15, h=8, fs=10, fc=RED_SOFT, ec=RED)
    box(ax, 89, 14, 17, 10, "", fc="none", ec=RED)
    for a, b in zip(up, dn):
        arrow(ax, (a.x - 2, 31.6), (a.x - 2, 18.4), "1/300", off=4.6, color=RED, tc=RED); arrow(ax, (a.x + 2, 18.4), (a.x + 2, 31.6), "1/20", off=-3.8, color=GREEN, tc=GREEN)
    for a, b in zip(up, up[1:]):
        arrow(ax, b, a, "1/20", color=GREEN, tc=GREEN, off=-2)
    for a, b in zip(dn, dn[1:]):
        arrow(ax, a, b, "1/40", color=RED, tc=RED, off=2)
    arrow(ax, dn[2], (80.2, 14), "1/40", color=RED, tc=RED, off=2)
    note(ax, 89, 6, "흡수 상태", fs=10, color=RED)
    note(ax, 38, 4, "정전 한 번이 8℃ 까지 가려면 아래 줄을 오른쪽으로 끝까지 건너야 한다", fs=10)


@fig("night", panels=("plot", "plot", "plot"), size=(9, 3.3))
def night(axes):
    rng, picked = random.Random(4), {}
    while len(picked) < 3:
        log = []
        bad = L.night(rng, log)
        cuts = sum(1 for a, b in zip([(0, True, 0)] + log, log) if a[1] and not b[1])
        kind = "넘은 밤" if bad else ("정전 두 번, 무사한 밤" if cuts == 2 and max(x[2] for x in log) == 2 else ("정전 한 번, 무사한 밤" if cuts == 1 and max(x[2] for x in log) == 1 else None))
        if kind and kind not in picked:
            picked[kind] = log
    for ax, kind in zip(axes, ("정전 한 번, 무사한 밤", "정전 두 번, 무사한 밤", "넘은 밤")):
        log = picked[kind]; end = log[-1][0] if kind == "넘은 밤" else L.NIGHT
        ts, hs = [0] + [t for t, _, _ in log], [2] + [TEMP(h) for _, _, h in log]
        path(ax, [t / 60 for t in ts], hs, end / 60, color=RED if kind == "넘은 밤" else INDIGO)
        seq = [(0, True)] + [(t, o) for t, o, _ in log] + [(end, True)]
        for (a, o), (b, _) in zip(seq, seq[1:]):
            if not o:
                ax.axvspan(a / 60, b / 60, color=AMBER, alpha=.35, lw=0)
        ax.axhline(8, color=RED, ls=":", lw=1.3); style(ax, "밤이 시작되고 지난 시간", None, kind)
        ax.set_xlim(0, 10); ax.set_ylim(1.4, 8.6); ax.set_yticks([2, 4, 6, 8])
    axes[0].set_ylabel("온도 (℃)")


@fig("converge", kind="plot", size=(8, 3.7))
def converge(ax):
    cum = np.cumsum(L.bad); ns = np.unique(np.logspace(1.3, math.log10(len(L.bad)), 140).astype(int))
    ci = np.array([L.wilson(int(cum[n - 1]), int(n)) for n in ns])
    ax.fill_between(ns, ci[:, 0], ci[:, 1], color=INDIGO, alpha=.18, label="Wilson 95% 구간")
    ax.plot(ns, cum[ns - 1] / ns, color=INDIGO, lw=2, label="추정값")
    ax.axhline(P, color=GREEN, lw=1.6, label=f"참값 {P:.4f}"); ax.axhline(L.SHIFT, color=RED, ls="--", lw=1.5, label="당직 기준 0.05")
    ax.set_xscale("log"); ax.set_xticks([20, 100, 400, 1600, 6400, 20000], ["20", "100", "400", "1600", "6400", "20000"]); ax.minorticks_off()
    ax.set_xlabel("흉내 낸 밤 수 (로그 눈금)"); ax.set_ylabel("8도를 넘을 확률"); ax.set_ylim(0, .26); ax.set_xlim(20, 20000); ax.legend(ncol=2)


@fig("binomial", kind="plot", size=(8, 3.5))
def binomial(ax):
    ks = range(17); th = [pmf(k, L.N, P) for k in ks]
    fr = [L.counts.count(k) / L.REPEAT for k in ks]
    ax.bar([k - .2 for k in ks], fr, .4, color=AMBER, label=f"실험 {L.REPEAT}번의 기록"); ax.bar([k + .2 for k in ks], th, .4, color=INDIGO, label="이항분포")
    ax.axvline(L.N * P, color=GREEN, lw=1.6, label=f"평균 {L.N * P:.2f}"); ax.axvline(L.N * L.SHIFT, color=RED, ls="--", lw=1.4, label="기준 5")
    ax.set_xticks(list(ks)); ax.set_xlabel("밤 100번 가운데 8도를 넘은 밤의 수"); ax.set_ylabel("비율"); ax.legend(); ax.set_ylim(0, .215)


@fig("intervals", kind="plot", size=(8, 4.2))
def intervals(ax):
    shown = L.counts[:60]; miss = 0
    for i, k in enumerate(shown):
        lo, hi = L.wilson(k, L.N); ok = lo <= P <= hi; miss += not ok
        ax.plot([i, i], [lo, hi], color=INDIGO if ok else RED, lw=2.4 if not ok else 1.6); ax.plot(i, k / L.N, "o", ms=3.5, color=INDIGO if ok else RED)
    ax.axhline(P, color=GREEN, lw=1.6); ax.text(60.3, P, "참값", color=GREEN, fontsize=10, va="center")
    ax.axhline(L.SHIFT, color=MUTED, lw=1.2, ls="--"); ax.text(60.3, L.SHIFT - .005, "기준", color=MUTED, fontsize=10, va="center")
    ax.set_xlim(-1, 60); ax.set_xlabel("실험 번호 (한 번에 밤 100번)"); ax.set_ylabel("Wilson 95% 구간")
    ax.set_title(f"처음 60번의 실험: {miss}번이 참값을 놓쳤다", fontsize=11.5, fontweight="bold")


@fig("coverage", kind="plot", size=(8, 3.6))
def coverage(ax):
    ns = list(range(20, 401, 4))
    ax.plot(ns, [L.coverage(L.wald, P, n) for n in ns], color=RED, lw=1.8, label="Wald"); ax.plot(ns, [L.coverage(L.wilson, P, n) for n in ns], color=INDIGO, lw=1.8, label="Wilson")
    ax.axhline(.95, color=INK, ls="--", lw=1.2, label="약속한 95%")
    ax.plot([20, 100], [L.hit20["Wald"], L.hit["Wald"]], "s", color=RED, ms=7); ax.plot([20, 100], [L.hit20["Wilson"], L.hit["Wilson"]], "s", color=INDIGO, ms=7, label="점: 되풀이한 실험의 기록")
    ax.set_xlabel("한 실험의 밤 수 N"); ax.set_ylabel("참값을 덮는 비율"); ax.set_ylim(.7, 1.02); ax.set_xlim(10, 405); ax.legend(loc="lower right")


L.hit20 = {}
_c = [sum(L.bad[i * 20:(i + 1) * 20]) for i in range(1000)]          # 같은 2만 밤을 20번씩 나눈 실험 1000번
for _n, _f in (("Wald", L.wald), ("Wilson", L.wilson)):
    L.hit20[_n] = sum(_f(k, 20)[0] <= P <= _f(k, 20)[1] for k in _c) / 1000


@fig("width", panels=("plot", "plot"), size=(8.4, 3.6))
def width(axes):
    ns = np.logspace(1.7, 4.3, 60)
    axes[0].plot(ns, 1.96 * np.sqrt(P * (1 - P) / ns), color=INDIGO, lw=2); axes[0].set_xscale("log"); axes[0].set_yscale("log")
    axes[0].axhline(P - L.SHIFT, color=RED, ls="--", lw=1.4); axes[0].plot(L.need, P - L.SHIFT, "o", color=RED)
    axes[0].text(L.need * 1.15, (P - L.SHIFT) * 1.12, f"참값과 기준의 거리 → 약 {L.need}번", fontsize=9.5, color=RED)
    axes[0].set_xticks([100, 1000, 10000], ["100", "1000", "10000"]); axes[0].set_yticks([.005, .01, .02, .05], ["0.005", "0.01", "0.02", "0.05"]); axes[0].minorticks_off()
    style(axes[0], "밤 수 N", None, "95% 구간의 반폭"); axes[0].set_ylim(.003, .09)
    ns = np.unique(np.linspace(50, 4000, 60).astype(int))
    axes[1].plot(ns, [decide(int(n)) for n in ns], color=GREEN, lw=2); axes[1].plot(L.need, decide(L.need), "o", color=RED)
    axes[1].text(L.need + 120, decide(L.need) - .05, f"{L.need}번: {decide(L.need):.2f}", fontsize=10, color=RED)
    style(axes[1], "밤 수 N", None, "'당직을 세운다'로 결론 날 확률"); axes[1].set_ylim(0, 1.05); axes[1].set_xlim(0, 4000)


def decide(n, q=P):
    return sum(pmf(k, n, q) for k in range(n + 1) if L.wilson(k, n)[0] > L.SHIFT)


def peek(q, every, last):
    """every 밤마다 들여다보다가 Wilson 구간이 기준을 벗어나면 멈춘다. 그때까지 멈춘 확률의 목록."""
    base = np.array([pmf(k, every, q) for k in range(every + 1)])
    d, gone, out = np.array([1.0]), 0.0, []
    for n in range(every, last + 1, every):
        d = np.convolve(d, base)
        for k in range(len(d)):
            lo, hi = L.wilson(k, n)
            if lo > L.SHIFT or hi < L.SHIFT:
                gone += d[k]; d[k] = 0
        out.append((n, gone))
    return out


@fig("peeking", kind="plot", size=(8, 3.6))
def peeking(ax):
    a = peek(L.SHIFT, 50, 4000)
    ax.plot(*zip(*a), color=RED, lw=2, label="50밤마다 들여다보고 벗어나면 멈춤")
    ns = range(100, 4001, 100)
    ax.plot(ns, [1 - L.coverage(L.wilson, L.SHIFT, n) for n in ns], color=INDIGO, lw=2, label="밤 수를 정해 두고 마지막에 한 번만 봄")
    v = dict(a)[1000]; ax.plot(1000, v, "o", color=RED); ax.text(1060, v - .025, f"1000밤까지: {v:.3f}", fontsize=10, color=RED)
    ax.set_xlabel("허용한 가장 많은 밤 수"); ax.set_ylabel("틀린 결론을 낼 확률"); ax.set_ylim(0, .48); ax.set_xlim(0, 4000); ax.legend(loc="upper left")


@fig("shape", panels=("plot", "plot"), size=(8.4, 3.5))
def shape(axes):
    x = np.linspace(0, 120, 200)
    axes[0].fill_between(x, np.exp(-x / 20) / 20, color=INDIGO, alpha=.3, label="지수분포, 평균 20분"); axes[0].axvline(20, color=RED, lw=2.4, label="늘 정확히 20분")
    style(axes[0], "정전 한 번의 길이 (분)", None, "평균이 같은 두 가정"); axes[0].legend(); axes[0].set_yticks([]); axes[0].set_xlim(0, 120); axes[0].set_ylim(0, .055)
    rng, keep = random.Random(L.SEED), L.outage
    L.outage = lambda r: L.OUTAGE
    k = sum(L.night(rng) for _ in range(20000)); L.outage = keep
    rows = [("지수분포", sum(L.bad), INDIGO), ("늘 20분", k, RED)]
    for i, (n, c, col) in enumerate(rows):
        lo, hi = L.wilson(c, 20000); axes[1].bar(i, c / 20000, .5, color=col, alpha=.75); axes[1].plot([i, i], [lo, hi], color=INK, lw=2.5)
        axes[1].text(i, hi + .003, f"{c / 20000:.4f}", ha="center", fontsize=10.5)
    axes[1].axhline(L.SHIFT, color=INK, ls="--", lw=1.2); axes[1].text(1.42, L.SHIFT + .002, "당직 기준", ha="right", fontsize=9.5)
    axes[1].set_xticks([0, 1], [r[0] for r in rows]); style(axes[1], None, None, "8도를 넘을 확률 (밤 2만 번)"); axes[1].set_ylim(0, .09); axes[1].set_xlim(-.5, 1.5)


run(__file__)
