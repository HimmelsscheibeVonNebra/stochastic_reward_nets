"""8회차 그림 — 서버실의 전기요금과 위약금."""
import random

from srnfig import *

L = lab(8)
ST, MOVES, PI = L.base
MAN = 10_000                                     # 만원


def cross():
    """두 계약의 위약금이 같아지는 수리 평균 (이분법)."""
    a, b = 10.0, 100.0
    for _ in range(60):
        m = (a + b) / 2
        x, y, _ = L.penalties(m)
        a, b = (m, b) if x < y else (a, m)
    return a


def server(ax, x, y, ok=True, w=9, h=17):
    c, f = (INDIGO, INDIGO_SOFT) if ok else (RED, RED_SOFT)
    ax.add_patch(Rectangle((x - w / 2, y), w, h, facecolor=f, edgecolor=c, lw=1.8, zorder=2))
    for k in range(4):
        yy = y + 2.4 + k * 3.7
        ax.add_patch(Rectangle((x - w / 2 + 1, yy), w - 2, 2.3, facecolor=WHITE, edgecolor=c, lw=1, zorder=3))
        ax.add_patch(Circle((x + w / 2 - 2.2, yy + 1.15), .55, color=GREEN if ok else RED, zorder=4))


@fig("scene", size=(8, 4))
def scene(ax):
    text(ax, 30, 46.5, "월말, 서버실", fs=13, bold=True)
    ax.plot([2, 60], [12, 12], color=LINE, lw=2)
    for i, ok in enumerate((True, True, False, True)):
        server(ax, 9 + 12.5 * i, 12, ok)
        text(ax, 9 + 12.5 * i, 8.8, f"{i + 1}번" if ok else "3번 고장", fs=10, color=INK if ok else RED)
    person(ax, 56, 12, s=9, color=GREEN); text(ax, 56, 8.8, "수리 기사", fs=10, color=GREEN)
    box(ax, 28, 37, 46, 8, "들어오는 요청 900건/초, 한 대가 300건/초까지", fc=BLUE_SOFT, ec=BLUE, fs=10)
    for i in (0, 1, 3):
        arrow(ax, (9 + 12.5 * i, 32.6), (9 + 12.5 * i, 29.6), color=BLUE)
    doc(ax, 72, 34, 10, 13, 4); text(ax, 79, 36.5, "계약 가", fs=11, bold=True, ha="left")
    text(ax, 79, 32, "모자란 시간마다\n2만 원", fs=10, ha="left", va="center")
    doc(ax, 72, 16, 10, 13, 4, color=AMBER); text(ax, 79, 18.5, "계약 나", fs=11, bold=True, ha="left")
    text(ax, 79, 14, "모자라게 될 때마다\n100만 원", fs=10, ha="left", va="center")
    text(ax, 82, 46.5, "어느 쪽에 서명할까?", fs=12, bold=True, color=RED)
    text(ax, 30, 3.5, "평균 480시간에 한 번 고장, 부품을 받아 고치는 데 평균 48시간", fs=10, color=MUTED)


@fig("net", size=(8, 4.2))
def net(ax):
    up = place(ax, 13, 27, "Up", 4); dn = place(ax, 57, 27, "Down", 0, side="above")
    f, r = timed(ax, 35, 38, "Fail"), timed(ax, 35, 16, "Repair", side="below")
    c = place(ax, 78, 16, "Crew", 1)
    arc(ax, up, f); arc(ax, f, dn); arc(ax, dn, r); arc(ax, r, up); arc(ax, c, r, rad=.18); arc(ax, r, c, rad=.18)
    box(ax, 80, 39, 37, 12, "비율 보상: 머무는 동안 쌓인다\n전력, 처리량, 계약 가의 위약금", fc=INDIGO_SOFT, fs=9.5)
    box(ax, 80, 26.5, 37, 9, "", fc=PAPER, ec=PAPER)
    text(ax, 80, 28, "보상은 토큰을 움직이지 않는다", fs=10, color=MUTED)
    text(ax, 13, 39, "marking 을 읽어\n비율 보상을 정한다", fs=9.5, color=INDIGO)
    ax.plot([13, 13], [32, 35.5], color=INDIGO, ls=":", lw=1.4)
    text(ax, 57, 47, "3대→2대 발화: 계약 나의 위약금", fs=9.5, color=RED)
    ax.plot([37.5, 41], [42, 45.3], color=RED, ls=":", lw=1.4)
    text(ax, 13, 8.6, "발화할 때마다: 출장비", fs=9.5, color=RED)
    ax.plot([25, 32.6], [9.6, 12.5], color=RED, ls=":", lw=1.4)


@fig("states", size=(8.4, 3))
def states(ax):
    st = [state(ax, 10 + 20 * i, 19, f"{m}대", f"π = {p:.4f}", w=11, h=8, fc=RED_SOFT if L.short(m) else INDIGO_SOFT,
                ec=RED if L.short(m) else INDIGO) for i, (m, p) in enumerate(zip(ST, PI))]
    for i in range(4):
        both(ax, st[i], st[i + 1], f"{4 - i}/480", "1/48", rad=.4)
    ax.plot([40, 40], [2, 33], color=RED, ls="--", lw=1.3, zorder=1)
    text(ax, 20, 4.5, "처리량이 넉넉하다", fs=10.5, color=INDIGO); text(ax, 70, 4.5, "처리량이 모자란다 (계약 가: 시간당 2만 원)", fs=10.5, color=RED)
    text(ax, 41.5, 32, "이 선을 오른쪽으로 넘을 때마다 계약 나: 100만 원", fs=10, color=RED, ha="left")


@fig("ledger", size=(8, 6), kind="plot")
def ledger(ax):
    """표본 경로 하나에 비율 보상과 충격 보상을 함께 쌓는다."""
    f = ax.figure; ax.remove()
    axes = f.subplots(3, 1, sharex=True, height_ratios=(1.5, 1, 1.2))
    rng, t, up, end = random.Random(27), 0.0, 4, 720
    T, U, drops = [0.0], [4], []
    while True:
        o = list(MOVES(up)); t += rng.expovariate(sum(q for _, q, _ in o))
        if t >= end:
            break
        n, _, nx = rng.choices(o, [q for _, q, _ in o])[0]
        if L.drop(n, up, nx):
            drops.append(t)
        up = nx; T.append(t); U.append(up)
    g = np.linspace(0, end, 1441); u = np.array([U[np.searchsorted(T, x, side="right") - 1] for x in g])
    style(axes[0], None, "도는 서버", "한 달의 예시 기록"); path(axes[0], T, U, end); axes[0].set_ylim(-.3, 4.5); axes[0].set_yticks(range(5))
    axes[0].fill_between(g, -.3, 4.5, where=u < 3, color=RED_SOFT, step="post", zorder=0)
    style(axes[1], None, "전력 (kW)"); path(axes[1], T, [L.power(x) for x in U], end, color="#d98a00"); axes[1].set_ylim(0, 27); axes[1].set_yticks([0, 10, 20])
    a = np.concatenate([[0], np.cumsum((u[:-1] < 3) * np.diff(g))]) * L.HOURLY / MAN
    b = np.array([sum(d <= x for d in drops) for x in g]) * L.PER_EVENT / MAN
    style(axes[2], "시간 (h)", "쌓인 위약금\n(만 원)"); axes[2].plot(g, a, color=INDIGO, lw=2, label="계약 가: 비스듬히 쌓인다")
    axes[2].step(g, b, color=RED, lw=2, where="post", label="계약 나: 한 번에 뛴다"); axes[2].legend(loc="upper left")
    axes[2].set_xlim(0, end); axes[2].set_ylim(0, 290); axes[2].set_yticks([0, 100, 200])


@fig("rewards", size=(8.4, 4.4))
def rewards(ax):
    fs = [lambda m: m, L.work, L.power, L.short]
    rows = [[f"{m}대", f"{p:.4f}"] + [f"{f(m):.1f}" if f is L.power else f"{f(m)}" for f in fs] for m, p in zip(ST, PI)]
    rows.append(["Σ π·r", "1"] + [f"{L.rate_reward(L.base, f):.4f}" if k != 1 else f"{L.rate_reward(L.base, f):.2f}" for k, f in enumerate(fs)])
    text(ax, 50, 49, "확률은 한 벌, 보상은 여러 벌", fs=13, bold=True)
    grid(ax, 5, 40, rows, cell=15, cell_h=5.6, fs=11, cols=["상태", "확률 π", "도는 대수", "처리량 (건/초)", "전력 (kW)", "모자람"],
         colors=lambda i, j, v: AMBER_SOFT if i == 5 and j > 1 else (INDIGO_SOFT if j == 1 else None), bold={(5, j) for j in range(6)})
    note(ax, 50, 3, "열마다 확률과 보상을 곱해 더하면 맨 아랫줄의 지표가 된다. 연립방정식은 한 번만 푼다.", fs=10)


@fig("bill", kind="plot", size=(8, 3.3))
def bill(ax):
    keys = ["전기요금", "출장비"]; left = np.zeros(2)
    v = [[L.bill["전기요금"]] * 2, [L.bill["출장비"]] * 2, [L.bill["위약금 가"], L.bill["위약금 나"]]]
    for name, x, c in zip(keys + ["위약금"], v, (INDIGO, "#d98a00", RED)):
        x = np.array(x) / MAN; ax.barh(["계약 가", "계약 나"], x, left=left, color=c, height=.5, label=name)
        for i in range(2):
            ax.text(left[i] + x[i] / 2, i, f"{x[i]:.1f}", ha="center", va="center", color=WHITE, fontsize=10, fontweight="bold")
        left += x
    for i in range(2):
        ax.text(left[i] + 5, i, f"합계 {left[i]:.1f}", va="center", fontsize=10.5)
    ax.grid(axis="y", visible=False); ax.set_ylim(1.5, -.5); ax.set_xlim(0, 470); ax.set_xlabel("한 달 평균 비용 (만 원)"); ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.2), frameon=False)


@fig("curve", kind="plot", size=(8, 3.8))
def curve(ax):
    """전력은 대수의 꺾인 함수라 평균을 먼저 내면 틀린다."""
    x = np.linspace(0, 4, 81); ax.plot(x, [L.power(v) for v in x], color=INDIGO, lw=2)
    ax.scatter(ST, [L.power(m) for m in ST], s=[900 * p + 25 for p in PI], color=INDIGO, alpha=.45, zorder=3)
    ax.plot(L.mean_up, L.power(L.mean_up), "o", color=RED, ms=8, zorder=5); ax.plot(L.mean_up, L.mean_power, "o", color=GREEN, ms=8, zorder=5)
    ax.annotate(f"평균 대수를 먼저 넣은 값 {L.power(L.mean_up):.2f} kW", (L.mean_up, L.power(L.mean_up)), (1.0, 24.5), color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    ax.annotate(f"옳은 평균 전력 {L.mean_power:.2f} kW", (L.mean_up, L.mean_power), (2.75, 11), color=GREEN, arrowprops=dict(arrowstyle="-", color=GREEN))
    ax.set_xticks(range(5)); ax.set_xlabel("도는 서버 (원의 넓이는 그 상태의 확률)"); ax.set_ylabel("전력 (kW)"); ax.set_ylim(-1.5, 27)


@fig("breakeven", panels=("plot", "plot"), size=(8.4, 3.8))
def breakeven(axes):
    h = np.linspace(8, 80, 80); p = np.array([L.penalties(x) for x in h]); c = cross()
    a, b = axes
    style(a, "수리 평균 (h)", "위약금 (만 원/월)", "한 달 위약금"); a.plot(h, p[:, 0] / MAN, color=INDIGO, lw=2, label="계약 가 (시간제)")
    a.plot(h, p[:, 1] / MAN, color=RED, lw=2, label="계약 나 (건수제)"); a.legend(loc="upper left")
    a.axvline(c, color=MUTED, ls=":"); a.text(c + 1.2, 12, f"{c:.1f} h", color=MUTED); a.set_ylim(0, 320)
    style(b, "수리 평균 (h)", "시간 (h)", "모자란 구간 한 번의 평균 길이"); b.plot(h, p[:, 2], color=GREEN, lw=2)
    b.plot(h, h, color=MUTED, ls="--", lw=1.2); b.text(63, 31, "수리 평균과\n같은 선", color=MUTED, fontsize=9)
    e = L.PER_EVENT / L.HOURLY; b.axhline(e, color="#d98a00", lw=1.4); b.text(9, e + 2.5, f"100만 ÷ 2만 = {e:.0f} h", color="#a86b00")
    b.axvline(c, color=MUTED, ls=":"); b.set_ylim(0, 115)


@fig("months", kind="plot", size=(8, 3.6))
def months(ax):
    sim = L.simulate(20000, random.Random(1)); edges = np.arange(0, 1101, 100)
    A = np.array([x[0] * L.HOURLY / MAN for x in sim]); B = np.array([x[1] * L.PER_EVENT / MAN for x in sim])
    lab_ = ["0"] + [f"~{int(e)}" for e in edges[1:8]] + ["700 초과"]
    for k, (x, c, n) in enumerate(((A, INDIGO, "계약 가"), (B, RED, "계약 나"))):
        v = [np.mean(x == 0)] + [np.mean((x > edges[i]) & (x <= edges[i + 1])) for i in range(7)] + [np.mean(x > 700)]
        b = ax.bar(np.arange(9) + (k - .5) * .4, np.array(v) * 100, .38, color=c, label=f"{n}: 평균 {x.mean():.0f}만, 표준편차 {x.std():.0f}만")
        ax.bar_label(b, [f"{100 * q:.0f}" if q >= .005 else f"{100 * q:.1f}" for q in v], fontsize=8.5, padding=1)
    ax.set_xticks(range(9), lab_); ax.set_xlabel("한 달 위약금 (만 원)"); ax.set_ylabel("그런 달의 비율 (%)"); ax.legend(); ax.set_ylim(0, 40)


if __name__ == "__main__":
    print("갈림점", cross())
run(__file__)
