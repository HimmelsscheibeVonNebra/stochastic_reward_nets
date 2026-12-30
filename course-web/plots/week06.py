"""6회차 그림 — 카페의 주문서: SPN 에서 CTMC 로."""
from srnfig import *

L = lab(6)
SHORT = [f"{m[0]} {m[2]} {m[3]}" for m in L.tan]


def cup(ax, x, y, s=1.0, color=BLUE):
    ax.add_patch(nf.Polygon([(x - 3 * s, y + 6 * s), (x + 3 * s, y + 6 * s), (x + 2.2 * s, y), (x - 2.2 * s, y)], closed=True,
                            facecolor=BLUE_SOFT, edgecolor=color, lw=1.8, zorder=3))
    ax.plot([x + .5 * s, x + 2 * s], [y + 6 * s, y + 9.5 * s], color=color, lw=1.8, zorder=2)


def cake(ax, x, y, s=1.0, color=AMBER):
    ax.add_patch(nf.Polygon([(x - 4 * s, y), (x + 4 * s, y), (x + 4 * s, y + 4 * s), (x - 4 * s, y + 4 * s)], closed=True,
                            facecolor=AMBER_SOFT, edgecolor=color, lw=1.8, zorder=3))
    ax.plot([x - 4 * s, x + 4 * s], [y + 2 * s, y + 2 * s], color=color, lw=1.6, zorder=4)
    ax.add_patch(Circle((x, y + 5 * s), 1.1 * s, facecolor=RED, edgecolor="none", zorder=4))


@fig("scene", size=(8, 4))
def scene(ax):
    text(ax, 50, 47, "점심시간의 골목 카페", fs=13, bold=True)
    ax.add_patch(Rectangle((0, 0), 100, 5, color=GRAY_SOFT, zorder=0))
    for i, x in enumerate((6, 15)):
        person(ax, x, 5, s=11, color=INDIGO if i else MUTED)
    box(ax, 28, 12.5, 10, 15, "주문\n기계", fc=INDIGO_SOFT)
    ax.add_patch(Rectangle((40, 36), 24, 1.6, color=INK, zorder=3))
    for x in (46, 58):
        ax.add_patch(Rectangle((x - 1, 33.8), 2, 3.4, color=AMBER, zorder=4))
    doc(ax, 46, 29, w=8, h=10, lines=3)
    text(ax, 52, 40.5, "주문서 집게 두 개", fs=10.5)
    note(ax, 60.3, 34.2, "빈 집게", fs=9.5, ha="left")
    arrow(ax, (31, 21.5), (40.5, 29), color=MUTED)
    ax.add_patch(Rectangle((66, 25), 32, 1.4, color=INK, zorder=2)); ax.add_patch(Rectangle((66, 5), 32, 1.4, color=INK, zorder=2))
    person(ax, 72, 26.4, s=9.5, color=BLUE); cup(ax, 82, 26.6, .9)
    text(ax, 87, 31, "음료\n2분", fs=10.5, ha="left")
    person(ax, 72, 6.4, s=9.5, color="#d98a00"); cake(ax, 82, 6.8, .9)
    text(ax, 87.5, 10.5, "디저트\n4분", fs=10.5, ha="left")
    arrow(ax, (51, 27.5), (65, 30), "3/4", color=BLUE, off=-2.4); arrow(ax, (50.5, 25), (65, 13), "1/4", color="#d98a00", off=-3)


def net(ax, tokens, ox=0, oy=0, k=1.0, hot=None, names=True, r=4.2):
    P = lambda x, y: (ox + x * k, oy + y * k)
    n = lambda s: s if names else ""
    f = lambda t: AMBER if hot == t else WHITE
    clip = place(ax, *P(8, 24), n("Clip"), tokens[0], r=r, side="above", fs=10.5)
    slip = place(ax, *P(40, 24), n("Slip"), tokens[1], r=r, side="above", ec=RED if tokens[1] else INDIGO)
    dr = place(ax, *P(72, 36), n("Drink"), tokens[2], r=r, side="above")
    de = place(ax, *P(72, 12), n("Dessert"), tokens[3], r=r, side="below")
    h, w = 9 * k, 3.2 * k ** .5
    pay = timed(ax, *P(24, 24), n("Pay"), w=w, h=h, fc=f("Pay"))
    a = immediate(ax, *P(56, 36), n("ToDrink"), h=h, color="#d98a00" if hot == "ToDrink" else INK)
    b = immediate(ax, *P(56, 12), n("ToDessert"), side="below", h=h, color="#d98a00" if hot == "ToDessert" else INK)
    br = timed(ax, *P(89, 36), n("Brew"), w=w, h=h, fc=f("Brew"))
    pl = timed(ax, *P(89, 12), n("Plate"), side="below", w=w, h=h, fc=f("Plate"))
    for p, q in ((clip, pay), (pay, slip), (slip, a), (slip, b), (a, dr), (b, de), (dr, br), (de, pl)):
        arc(ax, p, q)
    top, bot = P(0, 48)[1], P(0, 0)[1]
    for t, y, end in ((br, top, None), (pl, bot, None)):
        x = P(97, 0)[0]
        line(ax, t.R, (x, t.y), lw=1.5); line(ax, (x, t.y), (x, y), lw=1.5); line(ax, (x, y), (clip.x, y), lw=1.5)
    gap = 4.2 if names else .6
    arrow(ax, (clip.x, top), (clip.x, clip.T[1] + gap), lw=1.5); arrow(ax, (clip.x, bot), (clip.x, clip.B[1] - .6), lw=1.5)
    return P


@fig("net", size=(8, 4.8))
def fig_net(ax):
    net(ax, (2, 0, 0, 0), oy=6)
    note(ax, 24, 21.5, "평균 3분", fs=10); note(ax, 44.5, 44, "가중치 3", fs=10, color=RED);
    note(ax, 47, 15, "가중치 1", fs=10, color=RED); note(ax, 89, 34.5, "평균 2분", fs=10); note(ax, 89, 26, "평균 4분", fs=10)


@fig("tokengame", size=(8, 6.2))
def tokengame(ax):
    m, now = L.START, 0
    for i, (ev, t) in enumerate((("Pay", "① 빈 카페, 0분"), ("ToDrink", "② 결제한 순간"), ("Brew", "③ 같은 순간, 음료 줄로"), (None, "④ 음료가 나온 뒤"))):
        ox, oy = 2 + 50 * (i % 2), 42 - 36 * (i // 2)
        van, out = L.moves(m, L.NET)
        net(ax, m, ox, oy, k=.46, hot=ev, names=False, r=2.7)
        text(ax, ox + 22, oy + 27.5, t, fs=11, bold=True, color=RED if van else INK)
        text(ax, ox + 36, oy + 11, "vanishing" if van else "tangible", fs=9.5, color=RED if van else GREEN)
        if ev:
            m = next(n for name, _, n in out if name == ev)
    note(ax, 50, 2, "주황색 전이가 다음에 발화한다. ②에서 ③까지는 시간이 전혀 흐르지 않는다.", fs=10)


POS = {(2, 0, 0): (12, 12), (1, 1, 0): (48, 12), (0, 2, 0): (84, 12), (1, 0, 1): (12, 32), (0, 1, 1): (48, 32), (0, 0, 2): (12, 52)}


@fig("reach", size=(8, 5.6))
def reach(ax):
    pos = {(c, 0, a, b): xy for (c, a, b), xy in POS.items()}
    pos.update({(1, 1, 0, 0): (30, 22), (0, 1, 1, 0): (66, 22), (0, 1, 0, 1): (30, 42)})
    S = {}
    for m, (x, y) in pos.items():
        v = m[1] > 0
        S[m] = box(ax, x, y + 6, 13, 6, " ".join(map(str, m)), fc=RED_SOFT if v else INDIGO_SOFT, ec=RED if v else INDIGO, dashed=v, fs=10.5)
    for m5 in L.explore(L.NET)[0] + L.explore(L.NET)[1]:
        for name, _, n in L.moves(m5, L.NET)[1]:
            a, b = S[m5[:4]], S[n[:4]]
            c = {"P": INDIGO, "T": RED, "B": GREEN}[name[0]] if name != "Plate" else GREEN
            arrow(ax, a, b, color=c, lw=1.5, dashed=name[0] == "T")
    for k, (c, s, d) in enumerate(((INDIGO, "Pay (시간)", False), (RED, "ToDrink, ToDessert (즉시)", True), (GREEN, "Brew, Plate (시간)", False))):
        line(ax, (58, 66 - 4.6 * k), (65, 66 - 4.6 * k), color=c, lw=2, dashed=d); text(ax, 67, 66 - 4.6 * k, s, fs=10, ha="left")
    note(ax, 50, 4, "칸의 숫자는 (Clip, Slip, Drink, Dessert). 붉은 칸이 머무는 시간 0인 vanishing 이다.", fs=10)


@fig("states", size=(8, 5.2))
def states(ax):
    pi = {(m[0], m[2], m[3]): p for m, p in zip(L.tan, L.pi)}
    S = {m: box(ax, x, y + 3, 16, 9.5, f"{m[0]} {m[1]} {m[2]}\nπ = {pi[m]:.4f}", fc=RED_SOFT if m[0] == 0 else INDIGO_SOFT, ec=RED if m[0] == 0 else INDIGO)
         for m, (x, y) in POS.items()}
    r = lambda i, j: f"{round(12 * L.q[i][j])}/12"
    ix = {(m[0], m[2], m[3]): i for i, m in enumerate(L.tan)}
    for a, sa in S.items():
        for b, sb in S.items():
            i, j = ix[a], ix[b]
            if i == j or L.q[i][j] < 1e-12:
                continue
            up = b[0] < a[0]
            if sa.y == sb.y:                                  # 음료 방향
                d = 1.3 if up else -1.3
                p, q = ((sa.R[0] + .6, sa.y + d), (sb.L[0] - .6, sb.y + d)) if up else ((sa.L[0] - .6, sa.y + d), (sb.R[0] + .6, sb.y + d))
                arrow(ax, p, q, r(i, j), color=INDIGO if up else GREEN, off=2.2 if up else -2.2)
            elif sa.x == sb.x:                                # 디저트 방향
                d = -5 if up else 5
                p, q = ((sa.x + d, sa.T[1] + .6), (sb.x + d, sb.B[1] - .6)) if up else ((sa.x + d, sa.B[1] - .6), (sb.x + d, sb.T[1] + .6))
                arrow(ax, p, q, color=INDIGO if up else GREEN)
                text(ax, sa.x + d + (-3.4 if up else 3.4), (p[1] + q[1]) / 2 + 1, r(i, j), fs=9.5, color=INDIGO if up else GREEN)
    note(ax, 30, 60, "숫자는 (빈 집게, 음료, 디저트)", fs=10, ha="left"); note(ax, 30, 56, "붉은 칸은 집게가 다 차서 손님이 돌아가는 상태", fs=10, ha="left")


@fig("matrix", size=(8, 4.5))
def matrix(ax):
    v = [[f"{12 * x:.0f}".replace("-0", "0").replace("-", "−") for x in r] for r in L.q]
    text(ax, 50, 53, "Q × 12  (단위: 1/분)", fs=12.5, bold=True)
    grid(ax, 22, 45, v, cell=10, cell_h=6, fs=11.5, rows=SHORT, cols=SHORT,
         colors=lambda i, j, s: GRAY_SOFT if i == j else (INDIGO_SOFT if j > i and s != "0" else (GREEN_SOFT if s != "0" else None)))
    text(ax, 88, 47.3, "행의 합", fs=10, color=MUTED)
    for i, r in enumerate(L.q):
        text(ax, 88, 42 - 6 * i, f"{abs(round(12 * sum(r), 9)):.0f}", fs=11.5, color=MUTED)
    note(ax, 50, 3.5, "보라색은 결제, 초록색은 완성, 회색 대각선은 떠나는 총율에 음의 부호를 붙인 것이다.", fs=10)


@fig("equiv", size=(8, 4.2))
def equiv(ax):
    text(ax, 25, 49, "즉시 분기", fs=12, bold=True); text(ax, 77, 49, "두 결제의 경쟁", fs=12, bold=True)
    c = place(ax, 6, 27, "Clip", 2, side="above"); p = timed(ax, 17, 27, "Pay"); s = place(ax, 28, 27, "Slip", side="above", ec=RED)
    a, b = immediate(ax, 37, 37, ""), immediate(ax, 37, 17, "")
    d, e = place(ax, 47, 37, "Drink"), place(ax, 47, 17, "Dessert")
    for x, y in ((c, p), (p, s), (s, a), (s, b), (a, d), (b, e)):
        arc(ax, x, y)
    note(ax, 17, 19.5, "1/3", fs=10); note(ax, 37, 43.5, "3", fs=10); note(ax, 37, 10.5, "1", fs=10)
    ax.plot([54.5, 54.5], [8, 50], color=LINE, lw=1.2)
    c = place(ax, 62, 27, "Clip", 2, side="above")
    a, b = timed(ax, 77, 37, "PayDrink"), timed(ax, 77, 17, "PayDessert", side="below")
    d, e = place(ax, 93, 37, "Drink"), place(ax, 93, 17, "Dessert")
    for x, y in ((c, a), (c, b), (a, d), (b, e)):
        arc(ax, x, y)
    note(ax, 84, 42, "1/4", fs=10); note(ax, 84, 12, "1/12", fs=10)
    note(ax, 50, 3, "Brew 와 Plate 는 양쪽이 같아 그리지 않았다. 두 모델의 Q 는 성분 하나까지 같다.", fs=10)


@fig("longrun", kind="plot", size=(8, 3.5))
def longrun(ax):
    rng, m, end, spent, visits = L.random.Random(6), L.tan[0], 60_000.0, dict.fromkeys(L.tan, 0.0), 0
    t, tab = 0.0, {x: L.moves(x, L.NET) for x in sum(L.explore(L.NET), [])}
    while t < end:
        van, out = tab[m]
        if not van:
            dt = rng.expovariate(sum(o[1] for o in out)); spent[m] += dt; t += dt
        m = rng.choices([o[2] for o in out], [o[1] for o in out])[0]
    x = np.arange(6)
    for k, (v, c, s) in enumerate(((L.pi, INDIGO, "πQ = 0 의 해"), ([spent[s] / t for s in L.tan], AMBER, "토큰 게임 6만 분"))):
        b = ax.bar(x + (k - .5) * .38, v, .36, color=c, label=s); ax.bar_label(b, [f"{y:.3f}" for y in v], fontsize=9, padding=2)
    ax.set_xticks(x, SHORT); ax.set_xlabel("상태 (빈 집게, 음료, 디저트)"); ax.set_ylabel("장기 확률"); ax.set_ylim(0, .48); ax.legend()


@fig("transient", kind="plot", size=(8, 3.5))
def transient(ax):
    t = np.linspace(0, 20, 81)
    p = np.array([L.transient(L.q, float(x)) for x in t])
    for v, c, s in ((p[:, 0], INDIGO, "주문 없음"), (p[:, 1] + p[:, 2], GREEN, "한 건"), (p[:, 3:].sum(1), RED, "두 건: 손님이 돌아감")):
        ax.plot(t, v, color=c, lw=2, label=s); ax.axhline(v[-1], color=c, ls=":", lw=1)
    ax.set_xlabel("문을 연 뒤 지난 시간 (분)"); ax.set_ylabel("확률"); ax.set_ylim(0, 1.02); ax.legend()


@fig("approx", kind="plot", size=(8, 3.5))
def approx(ax):
    ds = np.logspace(-3, 1, 25)
    ys = [L.full(L.TIMED + [("ToDrink", {"Slip": 1}, {"Drink": 1}, "T", d * 4 / 3), ("ToDessert", {"Slip": 1}, {"Dessert": 1}, "T", d * 4)]) for d in ds]
    ax.plot(ds, ys, "o-", color=RED, lw=1.8, ms=4, label="분류에 시간이 걸리는 모델 (상태 10개)")
    ax.axhline(L.full(L.NET), color=INDIGO, lw=2, label="즉시 전이 모델 (상태 6개)")
    ax.set_xscale("log"); ax.set_xticks([.001, .01, .1, 1, 10], ["0.001", "0.01", "0.1", "1", "10"])
    ax.set_xlabel("주문서 한 장을 분류하는 평균 시간 (분)"); ax.set_ylabel("돌아가는 손님의 비율"); ax.legend(loc="upper left")


@fig("loop", size=(8, 4.4))
def loop(ax):
    s = place(ax, 34, 38, "Slip", 1, side="above", ec=RED); c = place(ax, 34, 12, "Check", side="below", ec=RED)
    d = place(ax, 80, 42, "Drink", side="above"); e = place(ax, 80, 16, "Dessert", side="below")
    a, b = immediate(ax, 57, 42, "ToDrink"), immediate(ax, 57, 28, "ToDessert", side="below")
    k, g = immediate(ax, 42, 25, "", w=8, h=1.1), immediate(ax, 26, 25, "", w=8, h=1.1)
    h = immediate(ax, 57, 12, "Change", side="below")
    for x, y in ((s, a), (a, d), (s, b), (b, e), (s, k), (k, c), (c, g), (g, s), (c, h), (h, e)):
        arc(ax, x, y)
    text(ax, 20.6, 25, "Again", fs=10.5, ha="right"); text(ax, 47, 24, "Ask", fs=10.5, ha="left", bg=PAPER)
    note(ax, 46, 43.4, "3", fs=11, color=RED); note(ax, 47.5, 34.5, "1", fs=11, color=RED); note(ax, 41, 30, "2", fs=11, color=RED)
    note(ax, 27, 19, "1", fs=11, color=RED); note(ax, 47, 14, "1", fs=11, color=RED)
    r = L.generator(L.LOOP)[2][(1, 1, 0, 0, 0)]
    text(ax, 92.5, 42, f"{r[1]:.1f}", fs=13, bold=True, color=INDIGO); text(ax, 92.5, 16, f"{r[2]:.1f}", fs=13, bold=True, color=INDIGO)
    text(ax, 92.5, 29, "닿을\n확률", fs=10, color=MUTED)


@fig("decision", panels=("plot", "plot"), size=(8.4, 3.7), widths=(1.1, 1))
def decision(axes):
    ax = axes[0]
    lab_ = ["그대로", "음료 +1명", "디저트 +1명"]
    for k, (n, c, s) in enumerate(((L.NET, INDIGO, "되묻지 않음"), (L.LOOP, AMBER, "되물음"))):
        v = [L.full(n), L.full(L.change(n, Brew=1.0)), L.full(L.change(n, Plate=2.0))]
        b = ax.bar(np.arange(3) + (k - .5) * .38, v, .36, color=c, label=s); ax.bar_label(b, [f"{x:.3f}" for x in v], fontsize=9, padding=2)
    ax.set_xticks(range(3), lab_); ax.set_ylim(0, .34); ax.legend(ncol=2, loc="upper center"); ax.set_ylabel("돌아가는 손님의 비율")
    ax, share = axes[1], np.linspace(.02, .98, 49)
    f = lambda s, **kw: L.full(L.change(L.NET, ToDrink=s, ToDessert=1 - s, **kw))
    ax.plot(share, [f(s, Brew=1.0) for s in share], color=BLUE, lw=2, label="음료에 한 명")
    ax.plot(share, [f(s, Plate=2.0) for s in share], color="#d98a00", lw=2, label="디저트에 한 명")
    for x, s in ((.75, "되묻지\n않음"), (.6, "되물음")):
        ax.axvline(x, color=MUTED, ls=":", lw=1.2); ax.text(x + (.015 if x > .7 else -.015), .4, s, fontsize=9, color=MUTED, ha="left" if x > .7 else "right", va="center")
    ax.set_xlabel("음료로 가는 주문의 몫"); ax.legend(loc="lower left", fontsize=9); ax.set_ylim(0, .5); ax.set_xlim(0, 1); ax.set_xticks([0, .25, .5, .75, 1])


run(__file__)
