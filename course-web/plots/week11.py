"""11회차 그림 — 화성 탐사차의 바퀴."""
import random

from srnfig import *

L = lab(11)
BASE, STRONG, REVIVE = (L.PLANS[k] for k in ("그대로", "강화 바퀴", "원격 복구"))
COL = {"그대로": MUTED, "강화 바퀴": INDIGO, "원격 복구": GREEN}
MEAN = {k: r["mean"][0] for k, r in L.result.items()}


def curve(plan, ts, start=0):
    return [L.survival(t, *plan, start) for t in ts]


@fig("scene", size=(8, 4.2))
def scene(ax):
    ax.add_patch(Rectangle((0, 0), 100, 13, color="#f3d9c4", zorder=0))
    for x, w in ((8, 9), (58, 6), (93, 5)):
        ax.add_patch(matplotlib.patches.Ellipse((x, 13), w, 4, color="#e2b796", zorder=0))
    ax.add_patch(Rectangle((14, 21), 34, 6, facecolor=INDIGO_SOFT, edgecolor=INDIGO, lw=1.8, zorder=2))
    ax.add_patch(Rectangle((17, 28.5), 22, 1.8, facecolor=INDIGO, edgecolor=INDIGO, zorder=2))
    ax.plot([28, 28], [27, 28.5], color=INDIGO, lw=3)
    ax.plot([43, 43], [27, 36], color=INDIGO, lw=3)
    ax.add_patch(Rectangle((40.5, 36), 6, 3.6, facecolor=WHITE, edgecolor=INDIGO, lw=1.8, zorder=3))
    ax.add_patch(Circle((44.8, 37.8), 1, color=INDIGO, zorder=4))
    for k, x in enumerate((12, 19.6, 27.2, 34.8, 42.4, 50)):
        bad = k in (1, 4)
        ax.plot([x, x], [16, 21.5], color=INDIGO, lw=2.2, zorder=1)
        ax.add_patch(Circle((x, 15.5), 3, facecolor=RED_SOFT if bad else WHITE, edgecolor=RED if bad else INK, lw=2.6, zorder=3))
        text(ax, x, 15.5, "×" if bad else str(k + 1), fs=11, color=RED if bad else INK, bold=bad)
    text(ax, 31, 7, "바퀴 여섯 가운데 둘이 멈췄다", fs=11, color=RED)
    text(ax, 24, 47.5, "화성, 임무 700일째", fs=13, bold=True)
    ax.add_patch(Circle((63, 45), 3.6, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, zorder=2))
    text(ax, 63, 39.2, "지구", fs=10, color=BLUE)
    arrow(ax, (59, 43.4), (48, 38.6), dashed=True, color=BLUE)
    text(ax, 50.5, 45, "명령", fs=9.5, color=BLUE)
    box(ax, 85, 43, 26, 10, "하나 더 멈추면\n임무가 끝난다", fc=RED_SOFT, ec=RED)
    box(ax, 80, 31, 36, 8, "안 1: 더 튼튼한 바퀴", fc=INDIGO_SOFT, ec=INDIGO)
    box(ax, 80, 21, 36, 8, "안 2: 멈춘 바퀴를 원격으로 되살리기", fc=GREEN_SOFT, ec=GREEN, fs=10.5)


def inhibit(ax, pts):
    ax.plot(*zip(*pts), color=RED, lw=1.5, zorder=1)
    ax.add_patch(Circle(pts[-1], 0.9, facecolor=PAPER, edgecolor=RED, linewidth=1.5, zorder=4))


@fig("net", size=(8, 4.2))
def net(ax):
    run_, stop = place(ax, 17, 26, "Run", "6", side="left"), place(ax, 67, 26, "Stop", side="right")
    fail, rev = timed(ax, 42, 39, "Fail"), timed(ax, 42, 13, "Revive", side="below")
    arc(ax, run_, fail); arc(ax, fail, stop); arc(ax, stop, rev); arc(ax, rev, run_)
    inhibit(ax, [(67, 30.4), (67, 41), (44.6, 41)])
    inhibit(ax, [(67, 21.6), (67, 11), (44.6, 11)])
    text(ax, 69, 41, "3", fs=11, color=RED); text(ax, 69, 11, "3", fs=11, color=RED)
    note(ax, 42, 50, "평균 2000일, 도는 바퀴 수만큼 빨라짐", fs=10)
    note(ax, 42, 2.2, "평균 400일, 한 번에 하나씩", fs=10)
    note(ax, 86, 38, "Stop 에 셋이 모이면\n두 전이가 모두 막힌다", fs=10, color=RED)


@fig("tokengame", size=(8, 5.8))
def tokengame(ax):
    steps = [("① 처음", 0, "Fail", "율 6/2000"), ("② 하나 멈춤", 1, "Revive", "Fail 5/2000, Revive 1/400"),
             ("③ 다시 멈춰 둘까지 옴", 2, "Fail", "Fail 4/2000, Revive 1/400"), ("④ 셋째가 멈춤: 임무 끝", 3, None, "활성 전이 없음 = 흡수")]
    for k, (title, s, hot, sub) in enumerate(steps):
        ox, oy = 50 * (k % 2) + 2, 54 - 36 * (k // 2)
        text(ax, ox + 23, oy + 15.5, title, fs=11, bold=True, color=RED if s == 3 else INK)
        a = place(ax, ox + 7, oy, "Run", str(6 - s) if s == 0 else 6 - s, r=3.8)
        b = place(ax, ox + 39, oy, "Stop", s, r=3.8, fc=RED_SOFT if s == 3 else WHITE, ec=RED if s == 3 else INDIGO)
        f = timed(ax, ox + 23, oy + 7, "", w=2.4, h=6, fc=AMBER if hot == "Fail" else (GRAY_SOFT if s == 3 else WHITE), ec=MUTED if s == 3 else INK)
        r = timed(ax, ox + 23, oy - 7, "", w=2.4, h=6, fc=AMBER if hot == "Revive" else (GRAY_SOFT if s in (0, 3) else WHITE), ec=MUTED if s in (0, 3) else INK)
        arc(ax, a, f); arc(ax, f, b); arc(ax, b, r); arc(ax, r, a)
        text(ax, ox + 23, oy - 13.5, sub, fs=10, color=RED if s == 3 else INDIGO)
    note(ax, 50, 1.6, "주황색이 다음에 발화한 전이, 회색은 막힌 전이다. ②와 ③ 사이에는 되살아나고 다시 멈춘 일이 생략되어 있다.", fs=9.5)


@fig("states", size=(8, 2.7))
def states(ax):
    st = []
    for k in range(4):
        end = k == 3
        st.append(state(ax, 12 + 25 * k, 15, f"멈춤 {k}개", "흡수 상태" if end else f"평균 {L.result['원격 복구']['mean'][k]:.0f}일 남음",
                        w=16, fc=RED_SOFT if end else INDIGO_SOFT, ec=RED if end else INDIGO))
    box(ax, 87, 15, 17.6, 10.2, "", fc="none", ec=RED)
    both(ax, st[0], st[1], "6/2000", "1/400", rad=.35)
    both(ax, st[1], st[2], "5/2000", "1/400", rad=.35)
    arrow(ax, st[2], (77.2, 15), "4/2000", color=RED, tc=RED)
    note(ax, 37, 28, "일시 상태: 언젠가 떠나서 돌아오지 않는다", fs=10)
    note(ax, 87, 28, "나가는 화살표가 없다", fs=10, color=RED)


@fig("paths", panels=("plot", "plot"), size=(8.4, 3.5))
def paths(axes):
    for ax, (name, plan) in zip(axes, (("그대로", BASE), ("원격 복구", REVIVE))):
        rng = random.Random(5)
        for i, c in enumerate(SERIES[:3]):
            ts, ks, t, k = [0], [0], 0.0, 0
            while k < L.LIMIT:
                o = L.moves(k, *plan); tot = sum(r for r, _ in o)
                t += rng.expovariate(tot); k = o[0][1] if rng.random() * tot < o[0][0] else o[1][1]
                ts.append(t); ks.append(k)
            ax.step(ts, [v + (i - 1) * .05 for v in ks], where="post", color=c, lw=1.8)
            ax.plot(ts[-1], 3 + (i - 1) * .05, "X", color=c, ms=9)
        style(ax, "화성일", None, name); ax.set_yticks(range(4)); ax.set_ylim(-.2, 3.4)
        ax.axhline(3, color=RED, ls=":", lw=1.2)
    axes[0].set_ylabel("멈춘 바퀴 수")
    m = max(a.get_xlim()[1] for a in axes)
    for a in axes:
        a.set_xlim(0, m); a.set_xticks(range(0, int(m), 500))


@fig("fundamental", size=(8, 3.9))
def fundamental(ax):
    N, mean = L.result["원격 복구"]["N"], L.result["원격 복구"]["mean"]
    text(ax, 50, 45, "기본행렬 N = (−Q_T)⁻¹ : 흡수되기 전까지 머무는 평균 날수", fs=12.5, bold=True)
    top = max(map(max, N))
    vals = [[f"{x:.2f}" for x in row] + [f"{m:.2f}"] for row, m in zip(N, mean)]

    def shade(i, j, v):
        return AMBER_SOFT if j == 3 else matplotlib.colors.to_hex(1 - (1 - np.array(matplotlib.colors.to_rgb(INDIGO))) * .45 * N[i][j] / top)
    grid(ax, 20, 35, vals, cell=18, cell_h=8, fs=11.5, colors=shade, rows=[f"{k}개에서 출발" for k in range(3)],
         cols=["0개 멈춤", "1개 멈춤", "2개 멈춤", "합 = 평균 수명"], bold={(0, 3)})
    note(ax, 50, 5, "첫 줄이 새 탐사차다. 여섯 바퀴가 모두 도는 날이 가장 많고, 멈춘 채 버티는 날이 그 뒤를 잇는다.", fs=10)


T = np.linspace(0, 4000, 161)


@fig("survival", kind="plot", size=(8, 3.8))
def survival(ax):
    for name, plan in L.PLANS.items():
        ax.plot(T, curve(plan, T), color=COL[name], lw=2.2, label=f"{name} (평균 {MEAN[name]:.0f}일)")
    for goal in (900, 1800):
        ax.axvline(goal, color=LINE, lw=1.2, zorder=0)
        for name, plan in L.PLANS.items():
            ax.plot(goal, L.survival(goal, *plan), "o", color=COL[name], ms=6)
    a, b = (L.survival(900, *p) for p in (STRONG, REVIVE))
    ax.annotate(f"900일: 강화 {a:.3f}, 복구 {b:.3f}", (930, a), (1150, .9), fontsize=9.5, va="center", arrowprops=dict(arrowstyle="-", color=MUTED))
    a, b = (L.survival(1800, *p) for p in (STRONG, REVIVE))
    ax.annotate(f"1800일: 강화 {a:.3f}, 복구 {b:.3f}", (1830, b), (2050, .68), fontsize=9.5, va="center", arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.set_xlabel("화성일 t"); ax.set_ylabel("버틸 확률 P(T > t)"); ax.set_xlim(0, 4000); ax.set_ylim(0, 1.03); ax.legend(loc="upper right")


@fig("area", panels=("plot", "plot"), size=(8.4, 3.4))
def area(axes):
    ts = np.linspace(0, 9000, 226)
    for ax, (name, plan) in zip(axes, (("강화 바퀴", STRONG), ("원격 복구", REVIVE))):
        s = curve(plan, ts)
        ax.fill_between(ts, s, color=COL[name], alpha=.22); ax.plot(ts, s, color=COL[name], lw=2)
        ax.plot([0, MEAN[name], MEAN[name]], [1, 1, 0], color=INK, lw=1.3, ls="--")
        style(ax, "화성일 t", None, name); ax.set_xlim(0, 9000); ax.set_xticks(range(0, 9001, 3000)); ax.set_ylim(0, 1.05)
        ax.text(4000, .72, f"색칠한 넓이\n= 점선 직사각형\n= {MEAN[name]:.1f}일", fontsize=10, va="center")
    axes[0].set_ylabel("P(T > t)")


@fig("histogram", panels=("plot", "plot"), size=(8.4, 3.5))
def histogram(axes):
    edges = np.arange(0, 9001, 300)
    for ax, (name, plan) in zip(axes, (("강화 바퀴", STRONG), ("원격 복구", REVIVE))):
        ts = L.result[name]["times"]
        ax.hist(ts, edges, weights=[1 / len(ts)] * len(ts), color=COL[name], alpha=.35, label=f"흉내 낸 임무 {len(ts)}개")
        s = curve(plan, edges)
        ax.plot(edges[:-1] + 150, [a - b for a, b in zip(s, s[1:])], color=COL[name], lw=2, marker=".", label="계산")
        ax.axvline(MEAN[name], color=INK, ls="--", lw=1.3, label=f"평균 {MEAN[name]:.0f}")
        style(ax, "임무가 끝난 날 (300일 간격)", None, name); ax.legend(fontsize=9); ax.set_ylim(0, .16); ax.set_xlim(0, 9000); ax.set_xticks(range(0, 9001, 3000))
    axes[0].set_ylabel("비율")


@fig("decision", panels=("plot", "plot"), size=(8.4, 3.7))
def decision(axes):
    ts = np.linspace(0, 3600, 121)
    d = np.array(curve(STRONG, ts)) - np.array(curve(REVIVE, ts))
    axes[0].fill_between(ts, d, where=d >= 0, color=INDIGO, alpha=.3, interpolate=True)
    axes[0].fill_between(ts, d, where=d <= 0, color=GREEN, alpha=.3, interpolate=True)
    axes[0].plot(ts, d, color=INK, lw=1.6); axes[0].axhline(0, color=MUTED, lw=1)
    style(axes[0], "임무 기간 (화성일)", None, "강화 바퀴 − 원격 복구 (성공 확률의 차)")
    k = next(i for i in range(5, len(d)) if d[i] < 0)
    x = ts[k - 1] + (ts[k] - ts[k - 1]) * d[k - 1] / (d[k - 1] - d[k])
    axes[0].plot(x, 0, "o", color=RED); axes[0].annotate(f"{x:.0f}일", (x, 0), (x + 120, .008), fontsize=10, color=RED)
    axes[0].text(2500, -.05, "복구가 낫다", fontsize=10.5, color=INK, ha="center"); axes[0].text(1080, .036, "강화가 낫다", fontsize=10, color=INDIGO)
    axes[0].set_xticks(range(0, 3601, 900)); axes[0].set_xlim(0, 3600); axes[0].set_ylim(-.17, .06); axes[0].set_yticks([-.15, -.1, -.05, 0, .05])
    rv = np.linspace(100, 1000, 46)
    for goal, c in ((900, INDIGO), (1800, RED)):
        axes[1].plot(rv, [L.survival(goal, L.MTTF, r) for r in rv], color=c, lw=2, label=f"복구, {goal}일 임무")
        axes[1].axhline(L.survival(goal, *STRONG), color=c, ls="--", lw=1.4, label=f"강화, {goal}일 임무")
    style(axes[1], "되살리는 평균 시간 (화성일)", None, "복구가 얼마나 빨라야 하나"); axes[1].legend(fontsize=8.5, ncol=1, loc="upper right"); axes[1].set_ylim(.25, 1.35)
    axes[1].set_yticks([.4, .6, .8, 1.0])


@fig("mistake", kind="plot", size=(8, 3.5))
def mistake(ax):
    ts = np.linspace(0, 4000, 161)
    ax.plot(ts, curve(BASE, ts), color=INDIGO, lw=2.2, label="실제 생존 곡선 (그대로)")
    ax.plot(ts, np.exp(-ts / MEAN["그대로"]), color=RED, lw=2, ls="--", label="평균만 맞춘 지수 곡선")
    a, b = L.survival(900, *BASE), math.exp(-900 / MEAN["그대로"])
    ax.plot([900, 900], [a, b], "o-", color=INK, lw=1.2)
    ax.text(960, a + .04, f"900일: 실제 {a:.3f}", fontsize=10, color=INDIGO); ax.text(880, b - .07, f"지수 {b:.3f}", fontsize=10, color=RED, ha="right")
    ax.set_xlabel("화성일 t"); ax.set_ylabel("P(T > t)"); ax.set_xlim(0, 4000); ax.set_ylim(0, 1.03); ax.legend()


run(__file__)
