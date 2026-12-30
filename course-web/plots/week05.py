"""5회차 그림 — 사라진 공유 자전거: 도달 가능 marking 과 불변량."""
from srnfig import *

L = lab(5)
NAMES = [t[0] for t in L.NET]


def bike(ax, x, y, s=1.0, color=INDIGO):
    for dx in (-3.2, 3.2):
        ax.add_patch(Circle((x + dx * s, y), 2 * s, facecolor=WHITE, edgecolor=color, lw=1.8, zorder=3))
    for a, b in (((-3.2, 0), (-1, 3)), ((-1, 3), (2.4, 3)), ((2.4, 3), (0, 0)), ((0, 0), (-3.2, 0)), ((0, 0), (-1, 3)),
                 ((3.2, 0), (2, 4.4)), ((2, 4.4), (3.6, 4.6)), ((-1, 3), (-1.3, 4)), ((-2.2, 4), (-.4, 4))):
        ax.plot([x + a[0] * s, x + b[0] * s], [y + a[1] * s, y + b[1] * s], color=color, lw=1.8, zorder=4)


@fig("scene", size=(8, 4))
def scene(ax):
    text(ax, 50, 47, "일요일 저녁, 호수 공원 대여소", fs=13, bold=True)
    ax.add_patch(Rectangle((0, 0), 100, 7, color=GREEN_SOFT, zorder=0))
    ax.add_patch(Rectangle((3, 30), 54, 2.5, color=INDIGO, zorder=2))
    for x in (4.5, 55.5):
        ax.plot([x, x], [7, 30], color=INDIGO, lw=3, zorder=1)
    ax.plot([4.5, 55.5], [17.4, 17.4], color=INDIGO, lw=2, zorder=1)
    for k in range(L.real[0]):
        bike(ax, 11 + 9.6 * (k % 5), 19.5 if k < 5 else 9.2, s=.82)
    text(ax, 30, 35.5, f"거치대에 서 있는 자전거 {L.real[0]}대", fs=10.5)
    person(ax, 64.5, 7, s=12, color=AMBER, label="")
    text(ax, 64.5, 3.4, "관리인", fs=10)
    doc(ax, 84, 31, w=26, h=20, lines=0)
    for i, (a, b) in enumerate((("장부", ""), ("대여소", f"{L.book[0]}대"), ("이용 중", f"{L.book[1]}대"),
                                ("정비소", f"{L.book[2]}대"))):
        text(ax, 74, 37.5 - i * 4.3, a, fs=10.5, ha="left", bold=not i)
        text(ax, 92, 37.5 - i * 4.3, b, fs=10.5, ha="right", color=RED if i == 1 else INK)
    box(ax, 84, 13, 28, 9, f"{12 - sum(L.book[:3])}대는 어디로 갔나?", fc=AMBER_SOFT, ec=AMBER)


def net(ax, tokens, ox=0, oy=0, k=1.0, hot=None, names=True, dash=True, r=4.2):
    P = lambda x, y: (ox + x * k, oy + y * k)
    n = lambda s: s if names else ""
    h = lambda t: AMBER if hot == t else WHITE
    rack = place(ax, *P(12, 28), n("Rack\n대여소"), tokens[0], r=r, side="above")
    ride = place(ax, *P(56, 28), "", tokens[1], r=r)
    shop = place(ax, *P(88, 28), "", tokens[2], r=r)
    bench = place(ax, *P(88, 6), "", tokens[3], r=r)
    if names:
        text(ax, *P(56, 35.2), "Ride 이용 중", fs=10.5)
        text(ax, *P(88, 35.2), "Shop 정비소", fs=10.5)
        text(ax, *P(88, -1), "Bench 수리대", fs=10.5, va="center")
    w, hh = 3.2 * k ** .5, 9 * k
    rent = timed(ax, *P(34, 38), n("Rent"), w=w, h=hh, fc=h("Rent"))
    ret = timed(ax, *P(34, 20), n("Return"), w=w, h=hh, fc=h("Return"), side="below")
    brk = timed(ax, *P(72, 28), n("Break"), w=w, h=hh, fc=h("Break"))
    fix = timed(ax, *P(56, 6), n("Fix"), w=w, h=hh, fc=h("Fix"), side="below")
    for a, b in ((rack, rent), (rent, ride), (ride, ret), (ret, rack), (ride, brk), (brk, shop), (shop, fix)):
        arc(ax, a, b)
    arc(ax, bench, fix, rad=.16); arc(ax, fix, bench, rad=.16)
    if dash:
        line(ax, (fix.L[0] - .6, fix.y), (rack.x, fix.y), color=RED, dashed=True, lw=1.8)
        arrow(ax, (rack.x, fix.y), (rack.x, rack.B[1] - .6), color=RED, dashed=True, lw=1.8)
    return P


@fig("net", size=(8, 4.5))
def fig_net(ax):
    P = net(ax, (3, 0, 0, 1), oy=6)
    text(ax, 34, 8.4, "장부 프로그램에 빠진 화살표", fs=10, color=RED)


@fig("ledger", kind="plot", size=(8, 3.6))
def ledger(ax):
    cols = [("월요일 아침\n(둘 다 같음)", (12, 0, 0)), ("일요일 저녁\n실제", L.real[:3]), ("일요일 저녁\n장부", L.book[:3])]
    base = np.zeros(3)
    for i, (n, c) in enumerate((("대여소", INDIGO), ("이용 중", BLUE), ("정비소", AMBER))):
        v = np.array([m[i] for _, m in cols])
        b = ax.barh([k[0] for k in cols], v, left=base, color=c, height=.55, label=n)
        ax.bar_label(b, [f"{x}" if x else "" for x in v], label_type="center", color=WHITE if i < 2 else INK, fontsize=11)
        base += v
    gap = 12 - sum(L.book[:3])
    ax.barh([cols[2][0]], [gap], left=base[2], color=RED_SOFT, edgecolor=RED, ls="--", height=.55, label="사라진 자전거")
    ax.text(base[2] + gap / 2, 2, f"{gap}대 = 정비 완료 {L.LOG['Fix']}건", ha="center", va="center", color=RED, fontsize=10.5)
    ax.invert_yaxis(); ax.set_xlabel("자전거 (대)"); ax.set_xlim(0, 12.6)
    ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(.45, 1.2), frameon=False)


@fig("tokengame", size=(8, 6.4))
def tokengame(ax):
    m, frames = L.START, []
    for ev, t in (("Rent", "① 처음: 장부 합 "), ("Break", "② 한 대를 빌려 감: 합 "), ("Fix", "③ 타다가 고장: 합 "), (None, "④ 정비 완료: 합 ")):
        frames.append((t + f"{sum(m[:3])}", m, ev))
        if ev:
            m = next(n for name, _, n in L.moves(m, L.BROKEN) if name == ev)
    for i, (t, mk, hot) in enumerate(frames):
        ox, oy = 2 + 50 * (i % 2), 46 - 39 * (i // 2)
        net(ax, mk, ox, oy, k=.5, hot=hot, names=False, r=3)
        text(ax, ox + 22, oy + 26.5, t, fs=11, bold=True, color=RED if hot is None else INK)
        text(ax, ox + 17, oy - .8, str(mk), fs=10.5, color=INDIGO)
    note(ax, 50, 1.8, "주황색 막대가 다음에 발화한다. 붉은 점선은 장부 프로그램에 없는 화살표다.", fs=10)


@fig("matrix", size=(8, 4.3))
def matrix(ax):
    for ox, net_, title in ((12, L.NET, "정상 모델"), (62, L.BROKEN, "장부 모델")):
        c = L.incidence(net_)
        text(ax, ox + 17, 50, title, fs=12.5, bold=True)
        grid(ax, ox, 43, [[f"{v:+d}".replace("-", "−") if v else "0" for v in r] for r in c], cell=8.5, cell_h=7.2, fs=11.5, rows=L.PLACES, cols=NAMES,
             colors=lambda i, j, v, c=c: INDIGO_SOFT if c[i][j] > 0 else (RED_SOFT if c[i][j] < 0 else None))
        s = [sum(col[:3]) for col in zip(*c)]
        grid(ax, ox, 10.6, [[str(v).replace("-", "−") for v in s]], cell=8.5, cell_h=6.4, fs=11.5, rows=["위 세 행"],
             colors=lambda i, j, v, s=s: RED_SOFT if s[j] else GREEN_SOFT, bold={(0, 3)})
        if any(s):
            ax.add_patch(Rectangle((ox + 25.5, 35.8), 8.5, 7.2, facecolor="none", edgecolor=RED, lw=2.4, zorder=6))
    note(ax, 50, 1.6, "맨 아랫줄은 자전거 세 행의 합이다. 0 이 아닌 칸이 자전거를 잃는 전이다.", fs=10)


def tri(ax, total, ox, oy, dx, dy, w, h, hi=None, fs=9.5):
    """합이 total 인 marking 을 정비소 대수(층)와 이용 중 대수(칸)로 놓는다."""
    out = {}
    for c in range(total + 1):
        for b in range(total - c + 1):
            m = (total - b - c, b, c)
            out[m] = box(ax, ox + dx * (b + c / 2), oy + dy * c, w, h, f"{m[0]} {m[1]} {m[2]}", fs=fs,
                         fc=(hi or {}).get(m, INDIGO_SOFT))
    return out


@fig("reach", size=(8, 5))
def reach(ax):
    b = tri(ax, 3, 15, 10, 23, 14.5, 12, 6, {(3, 0, 0): GREEN_SOFT}, fs=11)
    for (r, i, s), p in b.items():
        if r:
            q = b[(r - 1, i + 1, s)]
            arrow(ax, (p.R[0], p.y + 1.2), (q.L[0], q.y + 1.2), color=INDIGO, lw=1.4)
            arrow(ax, (q.L[0], q.y - 1.2), (p.R[0], p.y - 1.2), color=INDIGO, lw=1.4)
        if i:
            arrow(ax, p, b[(r, i - 1, s + 1)], color=RED, lw=1.5)
        if s:
            arrow(ax, p, b[(r + 1, i, s - 1)], color=GREEN, lw=1.5)
    text(ax, 15, 4, "출발", fs=10, color=GREEN)
    for k, (c, s) in enumerate(((INDIGO, "Rent 와 Return"), (RED, "Break"), (GREEN, "Fix"))):
        line(ax, (72, 57 - 4.5 * k), (78, 57 - 4.5 * k), color=c, lw=2)
        text(ax, 80, 57 - 4.5 * k, s, fs=10, ha="left")
    note(ax, 5, 57, "칸의 숫자는 (대여소, 이용 중, 정비소)", fs=10, ha="left")
    note(ax, 5, 52.5, "Bench 는 늘 1 이라 적지 않았다", fs=10, ha="left")


@fig("leak", size=(8, 4.6))
def leak(ax):
    ox = {3: 5.5, 2: 42.5, 1: 71, 0: 93.5}
    for t in (3, 2, 1, 0):
        b = tri(ax, t, ox[t], 14, 8.2, 9.6, 7.4, 5.4, {(0, 0, 0): RED_SOFT, (3, 0, 0): GREEN_SOFT}, fs=9)
        text(ax, ox[t] + 4.1 * t, 53, f"합 {t}", fs=12, bold=True, color=RED if t < 3 else INK)
        text(ax, ox[t] + 4.1 * t, 49, f"{len(b)}개", fs=10, color=MUTED)
        if t:
            nx = {3: (31.5, 41.5), 2: (60, 70), 1: (80.5, 90.5)}[t]
            arrow(ax, (nx[0], 23.6), (nx[1], 23.6), color=RED, lw=2.4)
            text(ax, sum(nx) / 2, 27, "Fix", fs=10, color=RED)
    text(ax, 93.5, 8.6, "멈춤", fs=10, color=RED)
    text(ax, 5.5, 8.6, "출발", fs=10, color=GREEN)
    note(ax, 50, 3, "정비가 끝날 때마다 오른쪽 덩어리로 넘어가고, 왼쪽으로 돌아오는 길은 없다.", fs=10)


@fig("arcs", size=(8, 5.6))
def arcs(ax):
    rows = []
    for name, side, p, n, stop, lk, inv in L.table:
        bikes, bench = (1, 1, 1, 0) in inv, (0, 0, 0, 1) in inv
        rows.append([f"{p} → {name}" if side == "in" else f"{name} → {p}", str(n) if n else "무한",
                     "없음" if stop is None else f"{stop}개", "보존" if bikes else "깨짐", "보존" if bench else "깨짐"])
    text(ax, 50, 66.5, "화살표 열 개를 하나씩 지웠을 때", fs=13, bold=True)
    grid(ax, 6, 59, rows, cell=17.6, cell_h=5.3, fs=10.5,
         cols=["지운 화살표", "marking 수", "멈추는 marking", "자전거 합", "수리대 수"],
         colors=lambda i, j, v: RED_SOFT if v in ("깨짐", "무한") else (AMBER_SOFT if v == "1개" else (GREEN_SOFT if v == "보존" else None)))
    note(ax, 50, 3, "정상 모델은 marking 10개, 멈춤 없음, 두 불변량 모두 보존이다.", fs=10)


@fig("growth", kind="plot", size=(8, 3.5))
def growth(ax):
    n = range(1, 9)
    for net_, c, s in ((L.NET, INDIGO, "정상 모델"), (L.BROKEN, RED, "장부 모델")):
        v = [len(L.explore((k, 0, 0, 1), net_)) for k in n]
        ax.plot(n, v, "o-", color=c, lw=2, label=s)
        for k in (3, 5, 8):
            ax.annotate(str(v[k - 1]), (k, v[k - 1]), textcoords="offset points", xytext=(0, 8 if c == RED else -17), ha="center", color=c, fontsize=10)
    ax.set_ylim(-14, 185)
    ax.set_xlabel("자전거 대수"); ax.set_ylabel("도달 가능 marking 수"); ax.legend()


@fig("fade", kind="plot", size=(8, 3.6))
def fade(ax):
    t = np.arange(0, 505, 21)
    ax.plot(t / 84, [3] * len(t), color=INDIGO, lw=2, label="실제 (정상 모델)")
    ax.plot(t / 84, [L.total(L.transient(L.START, L.BROKEN, float(h))) if h else 3 for h in t], color=RED, lw=2, label="장부 모델")
    rng, m, now, xs, ys = L.random.Random(9), L.START, 0.0, [0], [3]
    while o := list(L.moves(m, L.BROKEN)):
        now += rng.expovariate(sum(x[1] for x in o))
        m = rng.choices([x[2] for x in o], [x[1] for x in o])[0]
        if sum(m[:3]) != ys[-1]:
            xs.append(now / 84); ys.append(sum(m[:3]))
    path(ax, xs, ys, 6, color="#d98a00", lw=1.5, label="장부 모델의 한 예")
    ax.set_ylim(-.1, 3.3); ax.set_xlabel("지난 시간 (주, 한 주는 영업 84시간)"); ax.set_ylabel("장부의 자전거 합 (대)"); ax.legend(loc="upper right", bbox_to_anchor=(1, .92))


@fig("blind", kind="plot", size=(8, 3.6))
def blind(ax):
    t = np.arange(0, 505, 21)
    for b, c, s in ((1, INDIGO, "수리대 1개로 시작"), (0, RED, "수리대 0개로 시작")):
        ax.plot(t / 84, [L.transient((3, 0, 0, b), L.NET, float(h))[(0, 0, 3, b)] if h else 0 for h in t], color=c, lw=2, label=s)
    ax.set_xlabel("지난 시간 (주)"); ax.set_ylabel("세 대가 모두 정비소에 있을 확률"); ax.set_ylim(-.03, 1.03); ax.legend(loc="center right")


run(__file__)
