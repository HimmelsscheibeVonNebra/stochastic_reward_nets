"""2회차 그림 — 심야 정류장의 버스와 택시."""
import random

from srnfig import *

L = lab(2)
(_, BUS, BUS_RIDE, BUS_FARE), (_, TAXI, TAXI_RIDE, TAXI_FARE) = L.RIDES
LB, LT, LAM = 1 / BUS, 1 / TAXI, L.TOTAL
ORANGE = "#d98a00"


def bus(ax, x, y, s=1.0, c=INDIGO):
    ax.add_patch(Rectangle((x - 9 * s, y + 1.6 * s), 18 * s, 9 * s, facecolor=INDIGO_SOFT, edgecolor=c, lw=2, zorder=3))
    for k in range(4):
        ax.add_patch(Rectangle((x + (-7.8 + 4 * k) * s, y + 6 * s), 3 * s, 3 * s, facecolor=WHITE, edgecolor=c, lw=1.2, zorder=4))
    for dx in (-5.5, 5.5):
        ax.add_patch(Circle((x + dx * s, y + 1.6 * s), 1.7 * s, color=INK, zorder=5))


def taxi(ax, x, y, s=1.0, c=ORANGE):
    ax.add_patch(Rectangle((x - 6.5 * s, y + 1.5 * s), 13 * s, 3.8 * s, facecolor=AMBER_SOFT, edgecolor=c, lw=2, zorder=3))
    ax.fill([x - 4.2 * s, x + 4.2 * s, x + 2.6 * s, x - 2.6 * s], [y + 5.3 * s, y + 5.3 * s, y + 8.6 * s, y + 8.6 * s],
            facecolor=WHITE, edgecolor=c, lw=2, zorder=3)
    ax.add_patch(Rectangle((x - 1.4 * s, y + 8.6 * s), 2.8 * s, 1.3 * s, color=c, zorder=4))
    for dx in (-3.8, 3.8):
        ax.add_patch(Circle((x + dx * s, y + 1.5 * s), 1.4 * s, color=INK, zorder=5))


@fig("scene", size=(8, 4))
def scene(ax):
    ax.add_patch(Rectangle((0, 0), 100, 12, color=GRAY_SOFT, zorder=0))
    text(ax, 50, 46.5, "밤 11시 40분, 병원 앞 정류장", fs=13, bold=True)
    ax.plot([42, 42], [12, 31], color=MUTED, lw=3); box(ax, 42, 33, 10, 5, "정류장", fc=GREEN_SOFT, ec=GREEN, fs=10)
    person(ax, 51, 12, s=12, color=GREEN)
    text(ax, 48, 7, "퇴근하는 간호사", fs=10.5)
    bubble(ax, 69, 34, 32, 9, "먼저 오는 걸 탈까?\n택시만 기다릴까?", fc=AMBER_SOFT, ec=AMBER, fs=11)
    bus(ax, 15, 12); taxi(ax, 86, 12)
    text(ax, 15, 7, f"버스: 평균 {BUS:.0f}분 뒤에 온다", fs=10.5); text(ax, 15, 3, f"타면 {BUS_RIDE:.0f}분, {BUS_FARE:,}원", fs=10, color=MUTED)
    text(ax, 85, 7, f"택시: 평균 {TAXI:.0f}분 뒤에 온다", fs=10.5); text(ax, 85, 3, f"타면 {TAXI_RIDE:.0f}분, {TAXI_FARE:,}원", fs=10, color=MUTED)


def fork(ax, x=50, y=25, dx=26, dy=11, toks=(1, 0, 0), hot=None, dim=None, r=4.4, names=True):
    s = place(ax, x - dx, y, "Stop" if names else "", toks[0], r=r)
    out = []
    for k, (n, sg) in enumerate((("Bus", 1), ("Taxi", -1))):
        t = timed(ax, x, y + sg * dy, n if names else "", side="above" if sg > 0 else "below", w=r * .72, h=r * 2,
                  fc=AMBER if hot == n else (GRAY_SOFT if dim == n else WHITE), ec=MUTED if dim == n else INK)
        p = place(ax, x + dx, y + sg * dy, "On" + n if names else "", toks[k + 1], r=r, side="right")
        arc(ax, s, t); arc(ax, t, p); out.append(t)
    return out


@fig("net", size=(8, 3.8))
def fig_net(ax):
    fork(ax, x=44, y=24)
    note(ax, 44, 45.5, f"평균 지연 {BUS:.0f}분", fs=10.5); note(ax, 44, 2.2, f"평균 지연 {TAXI:.0f}분", fs=10.5)
    note(ax, 18, 12, "토큰 하나를 놓고\n두 전이가 다툰다", fs=10.5)


@fig("rates", panels=("canvas", "plot"), size=(8.4, 3.5), widths=[1, 1.25])
def rates(axes):
    ax = axes[0]; h = height(ax)
    text(ax, 50, h - 8, "지연을 뒤집으면 율", fs=12, bold=True)
    grid(ax, 4, h - 25, [["버스", f"{BUS:.0f}분", f"1/{BUS:.0f}"], ["택시", f"{TAXI:.0f}분", f"1/{TAXI:.0f}"], ["둘 중 먼저", f"{1 / LAM:.0f}분", f"1/{1 / LAM:.0f}"]],
         cell=31, cell_h=14, cols=["", "평균 지연", "분당 율"], fs=11, colors=lambda i, j, v: AMBER_SOFT if i == 2 else None)
    note(ax, 50, 7, "더하는 것은 율이다", fs=10)
    ax = axes[1]; t = np.linspace(0, 80, 300)
    for r, c, s in ((LB, INDIGO, "버스가 안 왔다"), (LT, ORANGE, "택시가 안 왔다"), (LAM, RED, "둘 다 안 왔다")):
        ax.plot(t, np.exp(-r * t), color=c, lw=2.2, label=s)
    style(ax, "기다린 시간 (분)", "아직 안 왔을 확률"); ax.set_ylim(0, 1.03); ax.set_xlim(0, 80); ax.legend()


@fig("tokengame", size=(8, 3.7))
def tokengame(ax):
    i, t, clocks = L.games[3]
    names = ("Bus", "Taxi")
    for k, x in enumerate((17, 50, 83)):
        text(ax, x, 43, ("① 0분: 시계 둘을 맞춘다", f"② {t:.1f}분: 짧은 쪽이 울린다", "③ 진 시계는 버린다")[k], fs=11, bold=True)
        toks = (1, 0, 0) if k < 2 else (0, int(i == 0), int(i == 1))
        fork(ax, x=x, y=24, dx=11.5, dy=8, r=3.2, toks=toks, names=False, hot=names[i] if k == 1 else None, dim=names[1 - i] if k == 2 else None)
        for j, sg in ((0, 1), (1, -1)):
            left = clocks[j] - (t if k == 1 else 0)
            lab_ = f"{names[j]} {left:.1f}분" if k == 0 else (f"{names[j]} 남은 {abs(left):.1f}분" if k == 1 else (names[j] if j == i else f"{names[j]} 비활성"))
            text(ax, x, 24 + sg * 14.5, lab_, fs=10, color=MUTED if k == 2 and j != i else INK)
    note(ax, 50, 3, "실습 기록의 넷째 밤. 왼쪽 원이 정류장, 오른쪽 위가 버스 안, 아래가 택시 안이다.", fs=10)


@fig("nights", kind="plot", size=(8, 4.3))
def nights(ax):
    for k, (i, t, clocks) in enumerate(L.games[:14]):
        for j, c in ((0, INDIGO), (1, ORANGE)):
            y = -k + (.19 if j == 0 else -.19)
            ax.barh(y, clocks[j], height=.34, color=c, alpha=1 if j == i else .22)
        ax.plot([t], [-k + (.19 if i == 0 else -.19)], "o", color=INK, ms=5)
    ax.set_yticks([-k for k in range(14)], [f"밤 {k + 1}" for k in range(14)], fontsize=9)
    ax.bar(0, 0, color=INDIGO, label="버스의 시계"); ax.bar(0, 0, color=ORANGE, label="택시의 시계")
    w = sum(i == 0 for i, _, _ in L.games[:14])
    ax.legend(loc="lower right", title=f"버스 {w}승, 택시 {14 - w}승"); ax.set_xlabel("올 때까지의 시간 (분). 점이 탄 순간"); ax.set_xlim(0, None)


@fig("states", size=(8, 3.2))
def states(ax):
    a = state(ax, 22, 20, "정류장", f"떠나는 율 1/20 + 1/30 = 1/{1 / LAM:.0f}", w=22, h=10)
    b = state(ax, 78, 31, f"버스 안\n결국 {L.win(0):.4f}", w=24, h=11, fc=GREEN_SOFT, ec=GREEN)
    c = state(ax, 78, 9, f"택시 안\n결국 {L.win(1):.4f}", w=24, h=11, fc=GREEN_SOFT, ec=GREEN)
    arrow(ax, a, b, f"1/{BUS:.0f}", fs=11, off=3); arrow(ax, a, c, f"1/{TAXI:.0f}", fs=11, off=-3.2)


@fig("when", kind="plot", size=(8, 3.7))
def when(ax):
    t = np.linspace(0, 60, 300)
    b, x = [L.at(0, u) for u in t], [L.at(1, u) for u in t]
    ax.stackplot(t, b, x, 1 - np.array(b) - np.array(x), colors=[INDIGO_SOFT, AMBER_SOFT, GRAY_SOFT])
    ax.plot(t, b, color=INDIGO, lw=2); ax.plot(t, np.array(b) + np.array(x), color=ORANGE, lw=2)
    ax.text(45, .28, "버스를 타고 떠났다", ha="center", fontsize=11); ax.text(45, .77, "택시를 타고 떠났다", ha="center", fontsize=11)
    ax.text(5, .82, "아직 정류장", ha="center", fontsize=11)
    ax.axvline(10, color=INK, ls=":", lw=1.3)
    ax.text(10.6, .06, f"10분: 버스 {L.at(0, 10):.3f}, 택시 {L.at(1, 10):.3f}, 정류장 {math.exp(-LAM * 10):.3f}", fontsize=9.5)
    ax.set_xlim(0, 60); ax.set_ylim(0, 1); ax.set_xlabel("기다리기 시작한 뒤 지난 시간 (분)"); ax.set_ylabel("확률 (세로로 쌓은 몫)")


@fig("memoryless", panels=("plot", "plot"), size=(8.4, 3.5))
def memoryless(axes):
    ts = [t for _, t, _ in L.games]
    for ax, xs, c, s in ((axes[0], ts, INDIGO, f"처음부터 잰 {len(ts):,}밤"), (axes[1], [u for _, u in L.late], GREEN, f"10분을 넘긴 {len(L.late):,}밤, 그 뒤부터")):
        ax.hist(xs, bins=np.arange(0, 61, 2.5), density=True, color=c, alpha=.35, edgecolor=WHITE)
        u = np.linspace(0, 60, 200); ax.plot(u, LAM * np.exp(-LAM * u), color=c, lw=2)
        ax.axvline(L.mean(xs), color=INK, ls=":", lw=1.4); ax.text(L.mean(xs) + 1.5, .066, f"평균 {L.mean(xs):.2f}분", fontsize=10.5)
        style(ax, "더 기다린 시간 (분)", None, s); ax.set_ylim(0, .088); ax.set_yticks([]); ax.set_xlim(0, 60)


@fig("winner", kind="plot", size=(8, 3.6))
def winner(ax):
    bins = np.arange(0, 61, 5)
    x = (bins[:-1] + bins[1:]) / 2
    for i, c, s, dx in ((0, INDIGO, "버스가 이긴 밤", -.95), (1, ORANGE, "택시가 이긴 밤", .95)):
        h, _ = np.histogram([t for w, t, _ in L.games if w == i], bins)
        ax.bar(x + dx, h / sum(w == i for w, _, _ in L.games), 1.9, color=c, label=f"{s}: 평균 {L.waits[i]:.2f}분")
    ax.plot(x, np.exp(-LAM * bins[:-1]) - np.exp(-LAM * bins[1:]), "o--", color=INK, ms=4, lw=1.2, label="평균 12분 지수분포의 값")
    ax.set_xticks(bins); ax.set_xlabel("탄 시각 (분)"); ax.set_ylabel("그 구간에 탄 밤의 비율"); ax.legend()


@fig("timetable", panels=("plot", "plot"), size=(8.4, 3.6))
def timetable(axes):
    w = np.linspace(0, 38, 200); left = 2 * BUS - w
    ax = axes[0]
    ax.plot(w, np.full_like(w, BUS), color=INDIGO, lw=2.2, label="지수분포, 평균 20분")
    ax.plot(w, left / 2, color=GREEN, lw=2.2, label="40분 간격 시간표")
    style(ax, "지금까지 기다린 시간 (분)", "분", "버스가 올 때까지 남은 평균"); ax.set_ylim(0, 30); ax.legend(loc="upper right")
    ax = axes[1]
    ax.plot(w, np.full_like(w, L.win(0)), color=INDIGO, lw=2.2); ax.plot(w, TAXI / left * (1 - np.exp(-left / TAXI)), color=GREEN, lw=2.2)
    v0 = TAXI / 40 * (1 - math.exp(-40 / TAXI))
    ax.plot([0], [v0], "o", color=GREEN, clip_on=False); ax.text(1.2, v0 - .055, f"{v0:.4f}", fontsize=10, color=GREEN)
    ax.text(25, L.win(0) - .055, f"{L.win(0):.4f}", fontsize=10, color=INDIGO)
    style(ax, "지금까지 기다린 시간 (분)", None, "버스가 택시를 이길 확률"); ax.set_ylim(.4, 1.02)


def home(t, plan):
    """집에 t 분 안에 닿을 확률."""
    g = lambda rate, u: 1 - np.exp(-rate * np.maximum(u, 0))
    return {"first": L.win(0) * g(LAM, t - BUS_RIDE) + L.win(1) * g(LAM, t - TAXI_RIDE), "bus": g(LB, t - BUS_RIDE),
            "taxi": g(LT, t - TAXI_RIDE)}[plan]


PLANS = (("first", "먼저 오는 것", RED), ("taxi", "택시만", ORANGE), ("bus", "버스만", INDIGO))


@fig("plans", panels=("plot", "plot"), size=(8.4, 3.4))
def plans(axes):
    names = [s for _, s, _ in PLANS]
    m = [L.first[0], TAXI + TAXI_RIDE, BUS + BUS_RIDE]; f = [L.first[1], TAXI_FARE, BUS_FARE]
    wait = [1 / LAM, TAXI, BUS]
    axes[0].barh(names, wait, color=GRAY_SOFT, edgecolor=MUTED, height=.55, label="기다림")
    b = axes[0].barh(names, [a - c for a, c in zip(m, wait)], left=wait, color=[c for *_, c in PLANS], height=.55)
    axes[0].bar_label(b, [f"{x:.0f}분" for x in m], padding=4); axes[0].set_xlim(0, 72)
    b = axes[1].barh(names, f, color=[c for *_, c in PLANS], height=.55); axes[1].bar_label(b, [f"{x:,.0f}원" for x in f], padding=4)
    axes[1].set_xlim(0, 15500); axes[1].set_xticks([0, 4000, 8000, 12000])
    style(axes[0], "회색은 기다림, 색은 타는 시간 (분)", None, "집까지 평균 시간"); style(axes[1], "원", None, "평균 요금")
    for a in axes: a.invert_yaxis()


@fig("deadline", kind="plot", size=(8, 3.7))
def deadline(ax):
    t = np.linspace(10, 100, 500)
    for p, s, c in PLANS:
        ax.plot(t, home(t, p), color=c, lw=2.2, label=s)
    for x in (45, 60):
        ax.axvline(x, color=MUTED, ls=":", lw=1.3)
    for x, dx, ha in ((45, -1, "right"), (60, 1, "left")):
        y = .97 if ha == "right" else .3
        ax.text(x + dx, y, f"{x}분 안에\n" + "\n".join(f"{s} {float(home(np.array(x), p)):.3f}" for p, s, _ in PLANS), ha=ha, va="top", fontsize=9.5)
    ax.set_ylim(0, 1.03); ax.set_xlim(10, 100); ax.set_xlabel("정해 둔 시간 (분)"); ax.set_ylabel("그 안에 집에 닿을 확률"); ax.legend(loc="lower right")


run(__file__)
