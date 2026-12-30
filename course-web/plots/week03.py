"""3회차 그림 — 택배 분류장의 갈림길."""
import random

from srnfig import *

L = lab(3)
ORANGE = "#d98a00"
W = L.WEIGHTS
TOT = sum(W.values())
SHARE = {k: v / TOT for k, v in W.items()}
KO = {"North": "북부", "South": "남부", "East": "동부", "Bin": "남부 함", "Manual": "수작업대"}
COL = {"North": INDIGO, "South": GREEN, "East": BLUE, "Bin": GREEN, "Manual": RED}


def parcel(ax, x, y, s=5, urgent=False, z=4):
    ax.add_patch(Rectangle((x - s / 2, y), s, s * .8, facecolor=RED_SOFT if urgent else AMBER_SOFT, edgecolor=RED if urgent else ORANGE, lw=1.6, zorder=z))
    ax.plot([x, x], [y, y + s * .8], color=RED if urgent else ORANGE, lw=1.4, zorder=z + .1)


@fig("scene", size=(8, 4.3))
def scene(ax):
    text(ax, 50, 50.5, "새벽 2시, 택배 분류장의 갈림길", fs=13, bold=True)
    ax.add_patch(Rectangle((2, 24), 36, 2.5, color=MUTED, zorder=2))
    for x, u in ((7, False), (15, False), (23, True), (31, False)):
        parcel(ax, x, 26.5, urgent=u)
    text(ax, 20, 34, f"평균 {L.SCAN:.0f}초에 한 상자", fs=10.5); text(ax, 23, 20.5, "빨간 상자는 긴급", fs=10, color=RED)
    f = node(ax, 43, 27, "갈림\n길", r=5, fc=AMBER, tc=INK, fs=10.5)
    for y, k in ((41, "North"), (27, "South"), (13, "East")):
        b = box(ax, 69, y, 17, 8, f"{KO[k]} {W[k]}/{TOT}", fc=WHITE, ec=COL[k], fs=11)
        arrow(ax, f, b, color=COL[k], lw=2)
    for i in range(L.SLOTS):
        ax.add_patch(Rectangle((80 + 5.5 * i, 24), 5.5, 6, facecolor=WHITE, edgecolor=GREEN, lw=1.6, zorder=2)); parcel(ax, 82.75 + 5.5 * i, 24.4, 4.2)
    text(ax, 88.3, 33, f"남부 함은 {L.SLOTS}칸", fs=10.5, color=GREEN)
    person(ax, 88, 10, s=9, color=GREEN); text(ax, 88, 7, f"한 상자 치우는 데 평균 {L.EMPTY:.0f}초", fs=10)
    box(ax, 32, 7, 40, 9, "함이 꽉 차면 남부 상자는 어디로?", fc=AMBER_SOFT, ec=AMBER, fs=11)


@fig("symbols", size=(8, 3.6))
def symbols(ax):
    for x in (18, 50, 82):
        box(ax, x, 22, 29, 40, fc=WHITE, ec=LINE)
    timed(ax, 18, 32, h=11, w=3.6); immediate(ax, 50, 32, h=11)
    p = place(ax, 73, 32, tokens=0, r=3.4); t = immediate(ax, 90, 32, h=11); arc(ax, p, t, inhibitor=True, mult=3)
    for x, n, a, b in ((18, "시간 전이", "지연이 지나야 발화", "상자가 온다, 치운다"), (50, "즉시 전이", "활성이 되는 순간 발화", "어디로 갈지 정한다"),
                       (82, "억제 arc", "토큰이 3개 이상이면 막음", "함이 꽉 찼는지 본다")):
        text(ax, x, 19, n, fs=12, bold=True, color=INDIGO); text(ax, x, 13, a, fs=10.5); text(ax, x, 7.5, b, fs=10, color=MUTED)


@fig("net", size=(8, 4.2))
def fig_net(ax):
    b = place(ax, 8, 26, "Belt", 1); a = timed(ax, 24, 26, "Arrive"); f = place(ax, 40, 26, "Fork", 0)
    arc(ax, b, a); arc(ax, a, f)
    for y, k, n, c in ((43, "North", "GoN", COL["North"]), (26, "South", "GoS", GREEN), (9, "East", "GoE", BLUE)):
        t = immediate(ax, 63, y, n); q = place(ax, 84, y, k if k != "South" else "South", 0, side="right")
        arc(ax, f, t); arc(ax, t, q); text(ax, 66, y - 3, f"가중치 {W[k]}", fs=10, ha="left", color=c)
    note(ax, 24, 15, f"평균 {L.SCAN:.0f}초", fs=10.5)


@fig("choose", size=(8, 4.2))
def choose(ax):
    text(ax, 17, 49, "활성인 즉시 전이", fs=11, bold=True); text(ax, 51, 49, "① 우선순위로 거른다", fs=11, bold=True); text(ax, 84, 49, "② 가중치로 뽑는다", fs=11, bold=True)
    rows = [("GoN", 1, 5), ("GoS", 1, 3), ("GoE", 1, 2)]
    for y0, rs, cap in ((43, rows, "모두 1이면 모두 남는다"), (17, [("TakeU", 2, 1), ("TakeN", 1, 1)], "2가 있으면 1은 빠진다")):
        top = max(p for _, p, _ in rs); keep = [r for r in rs if r[1] == top]; s = sum(r[2] for r in keep)
        for i, (n, p, w) in enumerate(rs):
            y = y0 - 6.2 * i; ok = p == top
            box(ax, 17, y, 28, 5, f"{n}: 우선 {p}, 가중 {w}", fc=WHITE, ec=LINE, fs=10)
            box(ax, 51, y, 18, 5, n if ok else "탈락", fc=AMBER_SOFT if ok else GRAY_SOFT, ec=AMBER if ok else LINE, tc=INK if ok else MUTED, fs=10)
            arrow(ax, (31.8, y), (41.2, y), color=MUTED)
            v = w / s if ok else 0
            ax.add_patch(Rectangle((67, y - 2), 22 * v, 4, color=INDIGO if ok else LINE, zorder=2))
            text(ax, 68 + 22 * v, y, f"{v:.1f}" if ok else "0", fs=10.5, ha="left")
        note(ax, 51, y0 - 6.2 * len(rs) + 1.2, cap, fs=10)
    line(ax, (3, 21.5), (97, 21.5), color=LINE)


@fig("branch", kind="plot", size=(8, 3.6))
def branch(ax):
    t = np.linspace(0, 24, 200); q = 1 - np.exp(-t / L.SCAN)
    for k in ("North", "South", "East"):
        ax.plot(t, SHARE[k] * q, color=COL[k], lw=2.2); ax.plot([0, 24], [SHARE[k]] * 2, color=COL[k], ls=":", lw=1.1)
        ax.text(24.2, SHARE[k], f"{KO[k]} {SHARE[k]:.1f}", color=COL[k], va="center", fontsize=10.5)
        v = SHARE[k] * (1 - math.exp(-1)); ax.plot([L.SCAN], [v], "o", color=COL[k]); ax.text(L.SCAN + .4, v - .035, f"{v:.3f}", fontsize=9.5, color=COL[k])
    ax.axvline(L.SCAN, color=INK, ls=":", lw=1.2); ax.set_xlim(0, 27); ax.set_ylim(0, .58); ax.set_xticks(range(0, 25, 4))
    ax.set_xlabel("상자 하나를 기다리기 시작한 뒤 지난 시간 (초)"); ax.set_ylabel("그쪽으로 갔을 확률")


@fig("urgent", panels=("canvas", "plot"), size=(8.4, 3.7), widths=[1, 1.2])
def urgent(axes):
    ax = axes[0]; h = height(ax)
    text(ax, 50, h - 6, "문 하나를 두고 다투는 두 줄", fs=11.5, bold=True)
    n = place(ax, 18, h * .7, "Normal", 3, r=7); u = place(ax, 18, h * .26, "Urgent", 1, r=7); g = place(ax, 88, h * .48, "Gate", 1, r=7)
    a = immediate(ax, 54, h * .7, "TakeN", w=2.4, h=15); b = immediate(ax, 54, h * .26, "TakeU", side="below", w=2.4, h=15)
    arc(ax, n, a); arc(ax, u, b); arc(ax, g, a); arc(ax, g, b)
    ax = axes[1]
    for i, (p, s, c) in enumerate(((0, "우선순위 2", RED), (1 / 10, "가중치 9:1", ORANGE), (1 / 2, "가중치 1:1", INDIGO))):
        v = [p**k * (1 - p) for k in range(3)] + [p**3]
        b_ = ax.bar(np.arange(4) + (i - 1) * .28, v, .26, color=c, label=s); ax.bar_label(b_, [f"{x:.3f}".rstrip("0").rstrip(".") if x else "" for x in v], fontsize=8.5, padding=2)
    ax.set_xticks(range(4), ["첫째", "둘째", "셋째", "넷째"]); style(ax, "긴급 상자가 나가는 순서", "확률"); ax.legend(); ax.set_ylim(0, 1.12)


def second(ax, x, y, k, want=1, r=3.6, names=True, hot=None, manual=0, dx=17, dy=9):
    """WantS 에서 Drop(위), Hand(아래)로 갈라지는 둘째 갈림길. Bin 에 토큰 k 개."""
    w = place(ax, x, y, "WantS" if names else "", want, r=r)
    d = immediate(ax, x + dx, y + dy, "Drop" if names else "", h=2.1 * r, color=AMBER if hot == "Drop" else INK)
    g = immediate(ax, x + dx, y - dy, "Hand" if names else "", side="below", h=2.1 * r, color=AMBER if hot == "Hand" else INK)
    b = place(ax, x + 2 * dx, y + dy, "Bin" if names else "", k, r=r, side="right"); m = place(ax, x + 2 * dx, y - dy, "Manual" if names else "", manual, r=r, side="right")
    arc(ax, w, d); arc(ax, w, g); arc(ax, d, b); arc(ax, g, m)
    e, s = (x + 2 * dx - r * .5, y + dy - r - .4), (x + dx + 1.6, y + dy - r * .75)      # 억제 arc: Bin → Drop
    ax.add_patch(Circle(s, .9, facecolor=PAPER, edgecolor=RED, lw=1.6, zorder=5)); arrow(ax, e, (s[0] + .8, s[1] - .2), color=RED, head=False, rad=-.25, gap=0)
    return w, d, g, b, m


@fig("inhibit", size=(8, 4))
def inhibit(ax):
    f = place(ax, 8, 25, "Fork", 0); s = immediate(ax, 24, 25, "GoS"); arc(ax, f, s)
    w, d, g, b, m = second(ax, 40, 25, 3, want=0, r=4.2, dx=20, dy=11); arc(ax, s, w)
    text(ax, 71.5, 27.3, f"{L.SLOTS}", fs=11, color=RED, bold=True)
    note(ax, 60, 47, "우선순위 2", fs=10.5); note(ax, 60, 2, "우선순위 1", fs=10.5)
    c = timed(ax, 97, 47, "", w=2.6, h=5.4); arc(ax, b, c); text(ax, 94.5, 47, "Clear", fs=10.5, ha="right")
    note(ax, 17, 8, "북부·동부로 가는\n전이는 생략했다", fs=10)


@fig("tokengame", size=(8, 6))
def tokengame(ax):
    rows = [("함에 두 개: 자리가 있다", 2, "Drop"), (f"함에 {L.SLOTS}개: 가득 찼다", 3, "Hand")]
    for i, (title, k, hot) in enumerate(rows):
        y = 55 - 33.5 * i
        text(ax, 50, y + 17.5, title, fs=12, bold=True)
        for j, x in enumerate((8, 58)):
            after = j == 1
            kk = k + (after and hot == "Drop"); mm = int(after and hot == "Hand")
            second(ax, x, y, kk, want=0 if after else 1, names=False, hot=None if after else hot, manual=mm, dx=14, dy=7.5, r=3.4)
            text(ax, x + 32.8, y + 7.5, "Bin", fs=10, ha="left"); text(ax, x + 32.8, y - 7.5, "Manual", fs=9, ha="left"); text(ax, x, y - 5.6, "WantS", fs=10)
            text(ax, x + 14, y - 14, f"{hot} 만 후보로 남는다" if not after else "그 순간의 결과", fs=10.5, color="#9a6200" if not after else INDIGO)
        arrow(ax, (47.5, y), (52.5, y), lw=2.4, color=MUTED)
    note(ax, 50, 2, "왼쪽 marking 에 머무는 시간은 0 이다. 빨간 선이 억제 arc, 주황색 막대가 발화할 전이다.", fs=10)


@fig("states", size=(8, 2.9))
def states(ax):
    w = [L.rho**k for k in range(L.SLOTS + 1)]
    st = [state(ax, 13 + 24.6 * k, 20, f"함에 {k}개", f"{x / sum(w):.4f}", w=15, fc=RED_SOFT if k == L.SLOTS else INDIGO_SOFT, ec=RED if k == L.SLOTS else INDIGO) for k, x in enumerate(w)]
    for k in range(L.SLOTS):
        both(ax, st[k], st[k + 1], "0.3/4", f"1/{L.EMPTY:.0f}", rad=.35)
    note(ax, 50, 4.5, "가득 찬 상태에 도착한 남부 상자는 함이 아니라 수작업대로 간다.", fs=10.5)


@fig("timeline", kind="plot", size=(8, 3.6))
def timeline(ax):
    rng, t, n, end = random.Random(8), 0.0, 0, 300
    T, V, lost = [0.0], [0], []
    while True:
        r = [SHARE["South"] / L.SCAN, 1 / L.EMPTY if n else 0]; t += rng.expovariate(sum(r))
        if t > end: break
        if rng.random() < r[0] / sum(r):
            if n == L.SLOTS: lost.append(t); continue
            n += 1
        else: n -= 1
        T.append(t); V.append(n)
    path(ax, T, V, end, color=GREEN)
    ax.fill_between(T + [end], V + [V[-1]], step="post", color=GREEN_SOFT)
    ax.plot(lost, [L.SLOTS + .3] * len(lost), "v", color=RED, ms=8, label=f"수작업대로 넘친 상자 {len(lost)}개")
    ax.axhline(L.SLOTS, color=RED, ls="--", lw=1.1); ax.set_yticks(range(L.SLOTS + 1)); ax.set_ylim(0, L.SLOTS + 1.1); ax.set_xlim(0, end)
    ax.set_xlabel("시간 (초)"); ax.set_ylabel("남부 함에 든 상자"); ax.legend(loc="upper left", frameon=False)


@fig("wrong", kind="plot", size=(8, 3.6))
def wrong(ax):
    keys = ("North", "East", "Bin", "Manual")
    sets = ((L.split(0, L.right), "자리 있음", GRAY_SOFT), (L.split(L.SLOTS, L.right), "가득 참, 두 번 가르기", INDIGO), (L.split(L.SLOTS, L.wrong), "가득 참, 한 번에 막기", RED))
    for i, (d, s, c) in enumerate(sets):
        v = [d.get(k, 0) for k in keys]
        b = ax.bar(np.arange(4) + (i - 1) * .28, v, .26, color=c, edgecolor=MUTED if i == 0 else c, label=s); ax.bar_label(b, [f"{x:.3f}" for x in v], fontsize=9, padding=2)
    ax.set_xticks(range(4), [KO[k] for k in keys]); ax.set_ylabel("상자 하나가 갈 확률"); ax.set_ylim(0, .85); ax.legend(loc="upper right")


@fig("limit", kind="plot", size=(8, 3.5))
def limit(ax):
    m = np.linspace(.02, 4, 200) + 1e-9; a, T = 1 / L.SCAN, 4.0
    b = 1 / m
    with np.errstate(all="ignore"):
        fork = np.where(abs(a - b) < 1e-6, a * T * np.exp(-a * T), a / (b - a) * (np.exp(-a * T) - np.exp(-b * T)))
    done = 1 - math.exp(-a * T) - fork
    ax.plot(m, fork, color=RED, lw=2.2, label="4초에 갈림길에 머물 확률"); ax.plot(m, SHARE["North"] * done, color=INDIGO, lw=2.2, label="4초까지 북부로 갔을 확률")
    v = SHARE["North"] * (1 - math.exp(-1)); ax.plot([0, 0], [0, v], "o", color=INK, clip_on=False, zorder=6)
    ax.text(.08, v + .018, f"즉시 전이: {v:.4f}", fontsize=10); ax.text(.5, .008, "왼쪽 끝이 즉시 전이: 0", fontsize=10)
    ax.set_xlim(0, 4); ax.set_ylim(0, .42); ax.set_xlabel("갈림길에서 걸리는 평균 시간 (초). 0 으로 갈수록 즉시 전이"); ax.set_ylabel("확률"); ax.legend(loc="center right", bbox_to_anchor=(1, .6))


@fig("slots", kind="plot", size=(8, 3.8))
def slots(ax):
    k = np.arange(1, 13)
    for e, c in ((L.EMPTY, INDIGO), (8.0, GREEN)):
        r = SHARE["South"] * e / L.SCAN; v = [r**i / sum(r**j for j in range(i + 1)) for i in k]
        best = next(i for i, x in zip(k, v) if x <= L.TARGET)
        ax.plot(k, v, "o-", color=c, lw=2, label=f"한 상자 치우는 데 평균 {e:.0f}초: {best}칸이면 충분"); ax.plot([best], [v[best - 1]], "o", ms=13, mfc="none", mec=c, mew=2)
    v3 = L.table[L.SLOTS]; ax.annotate(f"지금 {L.SLOTS}칸: {v3:.4f}", (L.SLOTS, v3), (L.SLOTS + .5, v3 + .06), fontsize=10.5, arrowprops=dict(arrowstyle="->", color=INK))
    ax.axhline(L.TARGET, color=RED, lw=1.4); ax.text(12.3, L.TARGET + .008, "기준 0.05", ha="right", fontsize=10, color=RED)
    ax.set_xticks(k); ax.set_xlabel("남부 함의 칸 수"); ax.set_ylabel("남부 상자가 넘치는 비율"); ax.set_ylim(0, .46); ax.legend()


run(__file__)
