"""17회차 그림 — 섬마을 발전소의 정비 인력."""
import random

from srnfig import *

L = lab(17)
N, R = L.GENERATORS, L.rows
CREW = [INDIGO, GREEN, "#d98a00", RED]


def ratios(crews, r=L.MTTR / L.MTTF):
    w = [1.0]
    for d in range(N):
        w.append(w[-1] * (N - d) * r / min(d + 1, crews))
    return [x / sum(w) for x in w]


def kwh(crews, mttr=L.MTTR):
    q, day = ratios(crews, mttr / L.MTTF), sum(d[1] for d in L.DEMAND)
    return L.YEAR * L.UNIT * sum(x * h / day * max(need - N + k, 0) for k, x in enumerate(q) for _, h, need in L.DEMAND)


def engine(ax, x, y, name, color, soft):
    box(ax, x, y, 11, 8, name, fc=soft, ec=color, fs=10)
    ax.add_patch(Rectangle((x + 2, y + 4), 1.8, 5, facecolor=color, edgecolor="none", zorder=2))


@fig("scene", size=(8, 4.2))
def scene(ax):
    ax.add_patch(Rectangle((0, 0), 100, 9, color=BLUE_SOFT, zorder=0))
    ax.add_patch(nf.Polygon([(1, 4), (4, 16), (96, 16), (99, 4)], facecolor=GREEN_SOFT, edgecolor="none", zorder=1))
    text(ax, 50, 49, "섬마을의 저녁 7시", fs=13, bold=True)
    for i, (c, s) in enumerate([(INDIGO, INDIGO_SOFT)] * 2 + [(GREEN, GREEN_SOFT), (RED, RED_SOFT)]):
        engine(ax, 11 + 13 * i, 20, f"{i + 1}호기", c, s)
    note(ax, 17.5, 33.5, "작동 두 대: 600 kW", fs=10, color=INDIGO)
    note(ax, 37, 33.5, "정비 중", fs=10, color=GREEN)
    note(ax, 50, 33.5, "대기", fs=10, color=RED)
    person(ax, 37, 6.5, s=8.5, color=GREEN)
    text(ax, 45.5, 10.5, "정비사 한 명", fs=10, color=GREEN)
    for i, on in enumerate((True, True, False)):
        x = 68 + 11 * i
        ax.add_patch(Rectangle((x - 4, 16), 8, 7, facecolor=AMBER_SOFT if on else "#5b6070", edgecolor=INK, lw=1.3, zorder=2))
        ax.add_patch(nf.Polygon([(x - 5.2, 23), (x + 5.2, 23), (x, 29)], facecolor=WHITE, edgecolor=INK, lw=1.3, zorder=2))
        ax.add_patch(Rectangle((x - 1.6, 18), 3.2, 3.2, facecolor=AMBER if on else "#3a3f4c", edgecolor="none", zorder=3))
    text(ax, 79, 10, "필요한 전력 900 kW", fs=10)
    text(ax, 90, 32, "300 kW 부족", fs=10, color=RED)
    box(ax, 79, 40, 38, 9, "정비사를 몇 명 두어야 하나?", fc=AMBER_SOFT, ec=AMBER)


@fig("steps", size=(8, 3.4))
def steps(ax):
    text(ax, 50, 38.5, "종합 사례의 다섯 단계", fs=13, bold=True)
    items = [("① 질문", "정비사는\n몇 명인가"), ("② 모델·보상", "고장, 정비,\n수요, 부족 kW"), ("③ 독립 검증", "닫힌 식,\n흉내 내기"),
             ("④ 해석", "kWh 와\n인건비를 비교"), ("⑤ 한계", "폭풍, 휴가,\n부품 조달")]
    prev = None
    for i, (a, b) in enumerate(items):
        x = 10.5 + 19.75 * i
        s = box(ax, x, 22, 16, 13, b, fc=[AMBER_SOFT, INDIGO_SOFT, GREEN_SOFT, INDIGO_SOFT, RED_SOFT][i],
                ec=[AMBER, INDIGO, GREEN, INDIGO, RED][i], fs=10)
        text(ax, x, 31.5, a, fs=10.5, bold=True)
        if prev:
            arrow(ax, prev, s, gap=.3)
        prev = s
    ax.plot([89.5, 89.5], [15, 9], color=MUTED, lw=1.4)
    ax.plot([89.5, 10.5], [9, 9], color=MUTED, lw=1.4)
    arrow(ax, (10.5, 9), (10.5, 15), color=MUTED, gap=0, lw=1.4)
    note(ax, 50, 5.5, "한계가 답을 바꿀 만큼 크면 질문과 모델로 되돌아간다", fs=10)


@fig("demand", kind="plot", size=(8, 3.5))
def demand(ax):
    t = [0]
    for _, h, _ in L.DEMAND:
        t.append(t[-1] + h)
    v = [n * L.UNIT for _, _, n in L.DEMAND]
    ax.bar(t[:-1], v, width=np.diff(t), align="edge", color=[INDIGO_SOFT, BLUE_SOFT, AMBER_SOFT], edgecolor=WHITE)
    path(ax, t[:-1], v, t[-1], color=INK)
    for (name, h, n), a in zip(L.DEMAND, t):
        ax.text(a + h / 2, 150, f"{name} {h:.0f}시간\n{n * L.UNIT} kW", ha="center", va="center", fontsize=10.5)
    for u in range(1, N + 1):
        ax.axhline(u * L.UNIT, color=MUTED, ls=":", lw=1)
        ax.text(24.2, u * L.UNIT, f"{u}대 작동", va="center", fontsize=9.5, color=MUTED)
    ax.set_xlim(0, 24); ax.set_ylim(0, 1290); ax.set_xticks(t); ax.grid(False)
    style(ax, "하루의 시작부터 지난 시간 (h). 0은 밤이 시작되는 때", "전력 (kW)", grid=False)


@fig("net", size=(8, 4.6))
def fig_net(ax):
    text(ax, 30, 54, "발전기와 정비사", fs=11.5, bold=True)
    up, dn = place(ax, 9, 29, "Up", N), place(ax, 41, 29, "Down", 0, side="above")
    f, r = timed(ax, 25, 41, "Fail"), timed(ax, 25, 17, "Repair", side="below")
    cr = place(ax, 50, 14, "Crew", 2)
    arc(ax, up, f); arc(ax, f, dn); arc(ax, dn, r); arc(ax, r, up); arc(ax, cr, r, rad=.15); arc(ax, r, cr, rad=.15)
    note(ax, 25, 4, "한 대마다 평균 500시간, 정비 한 건 평균 50시간", fs=9.5)
    ax.plot([60, 60], [6, 52], color=LINE, lw=1.2, ls="--")
    text(ax, 81, 54, "하루의 수요", fs=11.5, bold=True)
    ni, da, ev = place(ax, 69, 38, "Night", 1, side="above"), place(ax, 93, 38, "Day", 0, side="above"), place(ax, 81, 16, "Eve", 0)
    a = timed(ax, 81, 38, "8시간", h=7)
    b = timed(ax, 90, 26, "12시간", side="right", h=6)
    c = timed(ax, 72, 26, "4시간", side="left", h=6)
    arc(ax, ni, a); arc(ax, a, da); arc(ax, da, b); arc(ax, b, ev); arc(ax, ev, c); arc(ax, c, ni)
    note(ax, 81, 4, "필요한 발전기 1, 2, 3대", fs=9.5)


@fig("states", size=(8, 2.9))
def states(ax):
    q = ratios(2)
    text(ax, 50, 33, "정비사가 두 명일 때", fs=12, bold=True)
    st = [state(ax, 9.5 + 20.2 * i, 19, f"{N - i}대 작동", f"π = {p:.6f}", w=12.5) for i, p in enumerate(q)]
    for i in range(N):
        both(ax, st[i], st[i + 1], f"{N - i}/500", f"{min(i + 1, 2)}/50", rad=.4)
    note(ax, 50, 4, "두 대가 멈추면 정비율이 2/50 가 되고, 그 뒤로는 더 커지지 않는다", fs=10)


@fig("reward", size=(8, 4.3))
def reward(ax):
    text(ax, 50, 50, "보상: 모자라는 전력 (kW)", fs=13, bold=True)
    vals = [[max(n - u, 0) * L.UNIT for u in range(N, -1, -1)] for _, _, n in L.DEMAND]
    grid(ax, 27, 40, vals, cell=13.5, cell_h=9, fs=12, rows=[f"{a} ({n * L.UNIT} kW)" for a, _, n in L.DEMAND],
         cols=[f"{u}대 작동" for u in range(N, -1, -1)],
         colors=lambda i, j, v: GREEN_SOFT if not v else (AMBER_SOFT if v == 300 else RED_SOFT))
    note(ax, 50, 6, "초록 칸 아홉은 보상이 0이다. 나머지 여섯 칸의 확률에 보상을 곱해 더한다.", fs=10.5)


@fig("timeline", panels=None, kind="plot", size=(8, 3.9))
def timeline(ax):
    rng, end, t, u = random.Random(TIMELINE), 336, 0.0, 3
    ts, us = [0.0], [3]
    while True:
        a, b = u / L.MTTF, min(N - u, 1) / L.MTTR
        t += rng.expovariate(a + b)
        if t > end:
            break
        u += -1 if rng.random() * (a + b) < a else 1
        ts.append(t); us.append(u)
    x = np.arange(0, end, .25)
    cap = np.array([us[np.searchsorted(ts, v, side="right") - 1] for v in x]) * L.UNIT
    need = np.array([L.UNIT * (1 if v % 24 < 8 else 2 if v % 24 < 20 else 3) for v in x])
    ax.fill_between(x / 24, cap, need, where=need > cap, step="post", color=RED, alpha=.55, label="모자라는 전력", lw=0)
    ax.step(x / 24, need, where="post", color=MUTED, lw=1.1, label="필요한 전력")
    ax.step(x / 24, cap, where="post", color=INDIGO, lw=2.2, label="낼 수 있는 전력")
    ax.set_ylim(0, 1300); ax.set_xlim(0, 14); ax.set_xticks(range(15)); ax.set_yticks(range(0, 1201, 300))
    style(ax, "날짜 (일)", "전력 (kW)"); ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.17), frameon=False)


TIMELINE = 7


@fig("distribution", kind="plot", size=(8, 3.6))
def distribution(ax):
    for k in range(N):
        v = ratios(k + 1)
        b = ax.bar(np.arange(N + 1) + (k - 1.5) * .21, v, .19, color=CREW[k], label=f"정비사 {k + 1}명")
    ax.set_yscale("log"); ax.set_ylim(3e-5, 3); ax.set_yticks([1e-4, 1e-3, 1e-2, .1, 1], ["0.0001", "0.001", "0.01", "0.1", "1"])
    ax.set_xticks(range(N + 1), [f"{u}대 작동" for u in range(N, -1, -1)])
    style(ax, None, "장기 확률 (로그 눈금)"); ax.legend(ncol=2, loc="upper right")


@fig("check", kind="plot", size=(8, 3.4))
def check(ax):
    seeds = [L.simulate(1, 1_000_000, random.Random(s)) for s in range(200)]
    ax.hist(seeds, bins=np.arange(58000, 96000, 2000), color=GREEN_SOFT, edgecolor=GREEN, label="흉내 내기 200번 (각 100만 시간)")
    ax.axvline(L.closed(1), color=RED, lw=2.2, label=f"상태방정식과 닫힌 식 {L.closed(1):,.0f} kWh")
    ax.axvline(np.mean(seeds), color=INDIGO, lw=1.8, ls="--", label=f"200번의 평균 {np.mean(seeds):,.0f} kWh")
    ax.set_ylim(0, 56); ax.xaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
    style(ax, "정비사 한 명일 때 1년 부족 전력량 (kWh)", "횟수"); ax.legend(loc="upper left")
    print("check mean", np.mean(seeds), min(seeds), max(seeds))


@fig("cost", kind="plot", size=(8, 3.7))
def cost(ax):
    c = list(R)
    wage, loss = [k * L.WAGE / 10000 for k in c], [R[k]["loss"] / 10000 for k in c]
    a = ax.bar(c, wage, .55, color=INDIGO, label="인건비")
    b = ax.bar(c, loss, .55, bottom=wage, color=AMBER, label="정전 손실")
    ax.bar_label(a, [f"{v:.2f}" for v in wage], label_type="center", color=WHITE, fontsize=10)
    ax.bar_label(b, [f"{v:.2f}" for v in loss], label_type="center", fontsize=10)
    for k in c:
        ax.text(k, wage[k - 1] + loss[k - 1] + .06, f"합 {R[k]['total'] / 10000:.2f}", ha="center", fontsize=10.5,
                fontweight="bold", color=GREEN if k == L.best else INK)
    ax.set_xticks(c, [f"정비사 {k}명" for k in c]); ax.set_ylim(0, 3.8)
    style(ax, None, "1년 비용 (억 원)"); ax.legend(loc="upper center", ncol=2)


@fig("marginal", kind="plot", size=(8, 3.3))
def marginal(ax):
    v = [L.WAGE * 10000 / (R[c]["kwh"] - R[c + 1]["kwh"]) for c in range(1, N)]
    b = ax.barh([f"{c}명 → {c + 1}명" for c in range(1, N)], v, color=[GREEN, "#d98a00", RED], height=.55)
    ax.bar_label(b, [f"{x:,.0f}원 " for x in v], padding=-62, fontsize=10.5, color=WHITE, fontweight="bold")
    ax.axvline(L.LOSS, color=INK, ls="--", lw=1.5)
    ax.text(L.LOSS * 1.12, -.62, f"섬이 정한 값 {L.LOSS:,}원", fontsize=10, va="center")
    ax.set_xscale("log"); ax.set_xlim(300, 4e6); ax.set_ylim(2.5, -.95)
    ax.set_xticks([1e3, 1e4, 1e5, 1e6], ["1천", "1만", "10만", "100만"])
    style(ax, "인건비와 같아지는 1 kWh 의 손실 (원, 로그 눈금)")


@fig("map", kind="plot", size=(8, 4.2))
def fig_map(ax):
    from matplotlib.colors import ListedColormap
    reps, vals = np.linspace(10, 150, 141), np.geomspace(300, 30000, 160)
    K = np.array([[kwh(c, m) for m in reps] for c in range(1, N + 1)])
    best = np.array([[1 + int(np.argmin([K[c, j] * v / 1e4 + (c + 1) * L.WAGE for c in range(N)])) for j in range(len(reps))] for v in vals])
    ax.pcolormesh(reps, vals, best, cmap=ListedColormap([INDIGO_SOFT, GREEN_SOFT, AMBER_SOFT, RED_SOFT]), vmin=.5, vmax=4.5,
                  shading="nearest")
    ax.contour(reps, vals, best, levels=[1.5, 2.5, 3.5], colors=INK, linewidths=1.2)
    ax.set_yscale("log"); ax.plot(L.MTTR, L.LOSS, "o", color=RED, ms=8)
    ax.text(L.MTTR + 3, L.LOSS * .97, "지금", color=RED, fontsize=11, va="center")
    for x, y, s in ((25, 900, "1명"), (75, 2500, "2명"), (118, 8000, "3명")):
        ax.text(x, y, s, fontsize=13, ha="center", fontweight="bold")
    print("map levels", np.unique(best))
    ax.set_yticks([300, 1000, 3000, 10000, 30000], ["300", "1,000", "3,000", "1만", "3만"]); ax.minorticks_off()
    style(ax, "정비 한 건의 평균 시간 (h)", "1 kWh 의 손실 (원)", "총비용이 가장 작은 인력", grid=False)


@fig("storm", panels=("plot", "plot"), size=(8.4, 3.7))
def storm(axes):
    s = np.linspace(0, 4, 9)
    rep = {c: [L.report(c, float(x)) for x in s] for c in (1, 2, 3)}
    for c in (1, 2, 3):
        axes[0].plot(s, [r["kwh"] / 1000 for r in rep[c]], color=CREW[c - 1], lw=2, label=f"정비사 {c}명")
        axes[1].plot(s, [r["total"] / 10000 for r in rep[c]], color=CREW[c - 1], lw=2, label=f"정비사 {c}명")
    lo, hi = 2.0, 3.0
    for _ in range(18):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if L.report(2, mid)["total"] < L.report(3, mid)["total"] else (lo, mid)
    y = L.report(2, lo)["total"] / 10000
    print("storm crossing", lo)
    axes[1].plot(lo, y, "o", color=INK, ms=6); axes[1].annotate(f"1년에 {lo:.1f}번", (lo, y), (lo - .1, y - 1.5), ha="center", fontsize=10,
                                                              arrowprops=dict(arrowstyle="-", color=MUTED))
    style(axes[0], "폭풍 횟수 (번/년)", "부족 전력량 (천 kWh/년)"); style(axes[1], "폭풍 횟수 (번/년)", "총비용 (억 원/년)")
    axes[0].legend(loc="upper left"); axes[0].set_ylim(0); axes[1].set_ylim(0, 8.6)
    for ax in axes:
        ax.set_xticks(range(5)); ax.set_xlim(0, 4.05)


@fig("independence", kind="plot", size=(8, 3.3))
def independence(ax):
    wrong = [L.YEAR * max(sum(h * n for _, h, n in L.DEMAND) / 24 - R[c]["up"], 0) * L.UNIT for c in R]
    c = np.arange(1, N + 1)
    a = ax.bar(c - .2, [R[k]["kwh"] for k in R], .36, color=INDIGO, label="상태마다 부족분을 구해 평균")
    b = ax.bar(c + .2, wrong, .36, color=RED, label="평균 출력에서 평균 수요를 뺀 값")
    ax.bar_label(a, [f"{R[k]['kwh']:,.0f}" for k in R], fontsize=10, padding=2)
    ax.bar_label(b, [f"{v:,.0f}" for v in wrong], fontsize=10, padding=2)
    ax.set_xticks(c, [f"정비사 {k}명" for k in c]); ax.set_ylim(0, 90000); ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
    style(ax, None, "부족 전력량 (kWh/년)"); ax.legend()


run(__file__)
