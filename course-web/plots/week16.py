"""16회차 그림 — 약국의 조제 로봇."""
from srnfig import *

L = lab(16)
B = L.BASE
KEYS = list(L.NAMES)
SEED_T = 27


@fig("scene", size=(8, 4.2))
def scene(ax):
    text(ax, 50, 49, "퇴근 무렵의 약국", fs=13, bold=True)
    ax.add_patch(Rectangle((0, 0), 100, 6, color=GRAY_SOFT, zorder=0))
    for x in (6, 14):
        person(ax, x, 6.5, s=9, color=BLUE)
    text(ax, 10, 19.5, "기다리는 환자", fs=10)
    ax.add_patch(Rectangle((24, 14), 34, 24, facecolor=INDIGO_SOFT, edgecolor=INDIGO, lw=1.6, zorder=1))
    text(ax, 41, 41, "조제 로봇", fs=11, bold=True, color=INDIGO)
    robot(ax, 50, 27, s=13)
    for i in range(4):
        box(ax, 31.5, 34 - 5 * i, 11, 4, f"처방 {i + 1}", fc=WHITE, ec=INDIGO, fs=9, square=True)
    text(ax, 41, 10.5, "네 칸이 모두 찼다", fs=10)
    ax.plot([57.5, 60], [30, 33], color=RED, lw=2.4); ax.plot([57.5, 60.5], [27, 27], color=RED, lw=2.4)
    text(ax, 61.5, 30, "약포지가\n걸림", fs=10, color=RED, ha="left")
    person(ax, 82, 6.5, s=12, color=GREEN); text(ax, 82, 3, "약사 하은", fs=10, color=GREEN)
    doc(ax, 92, 13, 7, 8.5, color=GREEN); text(ax, 91, 20.5, "손으로 조제", fs=9.5, color=GREEN)
    bubble(ax, 84, 35, 26, 12, "무엇부터\n고쳐야 할까?", fc=AMBER_SOFT, ec=AMBER, tail=None)


@fig("net", size=(8.4, 5.2))
def net(ax):
    ar = timed(ax, 6, 29, "Arrive\n3분", h=8); rx = place(ax, 20, 29, "Rx", r=3.8)
    ac = immediate(ax, 34, 41, "Accept", h=8); ma = immediate(ax, 34, 14, "Manual", side="below", h=8)
    tr = place(ax, 49, 41, "Tray", r=3.8, side="above"); sl = place(ax, 49, 18, "Slot", 4, r=3.8)
    di = timed(ax, 67, 24, "Dispense 2분", side="below", h=8); ja = timed(ax, 67, 53, "Jam 240분", h=8)
    rd = place(ax, 85, 24, "Ready", 1, r=3.8); st = place(ax, 85, 53, "Stuck", r=3.8, side="above")
    fx = timed(ax, 94, 38.5, "", h=8); text(ax, 91, 38.5, "Fix 40분", fs=10.5, ha="right")
    for a in ((ar, rx), (rx, ac), (rx, ma), (ac, tr), (tr, di), (di, sl), (sl, ac), (ja, st), (st, fx), (fx, rd)):
        arc(ax, *a)
    arc(ax, sl, ma, inhibitor=True)
    for a, b in ((tr, ja), (rd, di)):
        arc(ax, a, b, rad=.17); arc(ax, b, a, rad=.17)
    arrow(ax, (83.4, 27.8), (69, 49.6), gap=0, lw=1.5)


@fig("states", size=(8.4, 4.4))
def states(ax):
    P = {(m[2], m[4]): p for m, p in zip(L.states, L.PI)}
    text(ax, 50, 49.5, "위는 로봇이 준비된 상태, 아래는 걸린 상태", fs=12.5, bold=True)
    up, dn = [], []
    for n in range(5):
        x = 10 + 20 * n
        up.append(box(ax, x, 36, 12, 8, f"처방 {n}", fc=RED_SOFT if n == 4 else INDIGO_SOFT, ec=RED if n == 4 else INDIGO))
        note(ax, x, 42.3, f"{P[n, 0]:.4f}")
        if n:
            dn.append(box(ax, x, 15, 12, 8, f"처방 {n}", fc=RED_SOFT if n == 4 else GRAY_SOFT, ec=RED if n == 4 else MUTED))
            note(ax, x, 8.6, f"{P[n, 1]:.4f}")
    for n in range(4):
        arrow(ax, (up[n].x + 6.6, 37.5), (up[n + 1].x - 6.6, 37.5), "20", color=INDIGO, gap=0, off=1.8)
        arrow(ax, (up[n + 1].x - 6.6, 34.5), (up[n].x + 6.6, 34.5), "30", color=GREEN, gap=0, off=-1.8)
        if n:
            arrow(ax, dn[n - 1], dn[n], "20", color=INDIGO, off=1.8)
        x = up[n + 1].x
        arrow(ax, (x - 1.6, 31.4), (x - 1.6, 19.6), color=RED, gap=0); arrow(ax, (x + 1.6, 19.6), (x + 1.6, 31.4), color="#d98a00", gap=0)
        text(ax, x - 2.8, 25.5, "0.25", fs=9.5, color=RED, ha="right"); text(ax, x + 2.8, 25.5, "1.5", fs=9.5, color="#d98a00", ha="left")
    note(ax, 50, 3, "율은 한 시간에 몇 번이다. 붉은 두 상태에서 온 처방이 손으로 넘어간다.", fs=10)


@fig("timeline", panels=None, kind="plot", size=(8, 3.5))
def timeline(ax):
    import random
    rng, t, m = random.Random(SEED_T), 0.0, L.states[0]
    ts, vs, lost, jam, since, end = [0.0], [0], [], [], None, 300
    while True:
        opts = [(k, 1 / B[key], n) for k, key, n in L.fire(m, L.NET, True)]
        t += rng.expovariate(sum(o[1] for o in opts))
        if t > end:
            break
        name, _, mid = rng.choices(opts, [o[1] for o in opts])[0]
        full = name == "Arrive" and m[1] == 0
        m = next(iter(L.settle(mid, L.NET)))
        if full:
            lost.append(t)
        if name == "Jam":
            since = t
        if name == "Fix":
            jam.append((since, t)); since = None
        ts.append(t); vs.append(m[2])
    if since:
        jam.append((since, end))
    for k, (a, b) in enumerate(jam):
        ax.axvspan(a, b, color=RED_SOFT, label="로봇이 걸린 구간" if k == 0 else None)
    path(ax, ts, vs, end, lw=1.3, label="로봇 안의 처방")
    ax.plot(lost, [4.35] * len(lost), "|", color=RED, ms=11, mew=1.6, label="손으로 넘어간 처방")
    ax.set_ylim(0, 4.8); ax.set_yticks(range(5)); ax.set_xlim(0, end); ax.set_xlabel("문을 연 뒤 지난 시간 (분)")
    ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.17), frameon=False, fontsize=9.5)


@fig("tangent", kind="plot", size=(8, 3.8))
def tangent(ax):
    x = np.linspace(.4, 4, 60)
    ax.plot(x, [L.manual(B | {"dispense": v}) for v in x], color=INDIGO, lw=2, label="정확한 값")
    d = L.elastic["dispense"] * L.now / B["dispense"]
    x2 = np.linspace(.78, 3.4, 5)
    ax.plot(x2, L.now + d * (x2 - 2), color=RED, lw=1.6, ls="--", label=f"지금 자리의 접선 (기울기 {d:.4f}/분)")
    ax.plot(2, L.now, "o", color=INK, ms=7, zorder=5); ax.text(2.08, L.now - .035, f"지금: 2분, {L.now:.4f}", fontsize=9.5)
    ax.set_ylim(0, .5); ax.set_xlabel("처방 하나의 평균 조제 시간 (분)"); ax.set_ylabel("손으로 넘어가는 비율"); ax.legend(loc="upper left")


@fig("elasticity", panels=("plot", "plot"), size=(8.6, 3.5))
def elasticity(axes):
    e = [L.elastic[k] for k in KEYS]
    s = [v * L.now / B[k] for k, v in zip(KEYS, e)]
    names = [f"{L.NAMES[k]} {B[k]:g}분" for k in KEYS]
    for ax, v, t, f, lim in ((axes[0], s, "1분 늘 때 비율의 변화 (기울기)", "{:+.4f}", .21), (axes[1], e, "1% 늘 때 비율이 몇 % 변하나 (탄력성)", "{:+.2f}", 2.6)):
        b = ax.barh(names, v, color=[RED if x > 0 else GREEN for x in v], height=.55)
        ax.bar_label(b, [f.format(x) for x in v], padding=4, fontsize=9.5); ax.axvline(0, color=INK, lw=1)
        ax.set_xlim(-lim, lim); ax.set_xticks([-.1, 0, .1] if lim < 1 else [-2, -1, 0, 1, 2]); ax.invert_yaxis(); style(ax, None, None, t)
    axes[1].set_yticklabels([])


@fig("shift", kind="plot", size=(8, 3.5))
def shift(ax):
    lab_ = [f"{'걸림' if m[4] else '준비'}\n{m[2]}" for m in L.states]
    order = sorted(range(len(L.states)), key=lambda i: (L.states[i][4], L.states[i][2]))
    for k, (key, c) in enumerate((("dispense", INDIGO), ("fix", "#d98a00"))):
        d = [x * B[key] for x in L.slope(key, L.PI, L.arcs)]
        ax.bar(np.arange(len(order)) + (k - .5) * .38, [d[i] / 100 for i in order], .36, color=c, label=f"{L.NAMES[key]} 1% 증가")
    ax.axhline(0, color=INK, lw=1); ax.set_xticks(range(len(order)), [lab_[i] for i in order])
    ax.set_ylabel("확률의 변화"); ax.legend(loc="lower right"); ax.set_xlabel("상태 (로봇의 상태와 처방 수)")


@fig("plans", panels=("plot", "plot"), size=(8.8, 3.6))
def plans(axes):
    e = [abs(L.elastic[k]) for k in ("dispense", "fix", "jam")]
    b = axes[0].bar(["조제 시간", "수리 시간", "걸림 간격"], e, .55, color=[INDIGO, "#d98a00", GREEN])
    axes[0].bar_label(b, fmt="%.2f", padding=3); axes[0].set_ylim(0, 1.95); style(axes[0], None, None, "탄력성의 크기")
    names, v = list(L.plans), list(L.plans.values())
    b = axes[1].barh(names, [L.now - x for x in v], .55, color=[INDIGO, "#d98a00", GREEN, MUTED])
    axes[1].bar_label(b, [f"{L.now - x:.4f}" for x in v], padding=4); axes[1].set_xlim(0, .051); axes[1].invert_yaxis()
    style(axes[1], None, None, "실제 개선안이 줄이는 비율")


@fig("range", kind="plot", size=(8, 3.9))
def range_(ax):
    pct = np.linspace(-60, 60, 49)
    for (k, c) in zip(KEYS, (BLUE, INDIGO, GREEN, "#d98a00")):
        ax.plot(pct, [L.manual(B | {k: B[k] * (1 + p / 100)}) for p in pct], color=c, lw=2, label=L.NAMES[k])
    ax.plot(-5, L.plans["조제 5% 빠르게"], "o", color=INDIGO, ms=8, zorder=5)
    ax.plot(-50, L.plans["수리 40분 → 20분"], "o", color="#d98a00", ms=8, zorder=5)
    ax.annotate("수리 20분 계약", (-50, L.plans["수리 40분 → 20분"]), (-58, .148), fontsize=9.5, arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.annotate("조제 5% 빠르게", (-5, L.plans["조제 5% 빠르게"]), (4, .035), fontsize=9.5, arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.axvline(0, color=MUTED, ls=":", lw=1.2); ax.set_ylim(0, .55); ax.set_xlabel("지금 값에서 바꾼 정도 (%)")
    ax.set_ylabel("손으로 넘어가는 비율"); ax.legend(loc="upper center")


@fig("diagnosis", size=(8.8, 4.4))
def diagnosis(ax):
    text(ax, 50, 47.5, "네 가지 오류와 네 가지 검사", fs=12.5, bold=True)
    cols = ["P{#Tray=4}", "두 비율이 같은가", "처방당 2분인가", "처음 합이 4, 1", "나중 합도 4, 1"]
    rows, bad = [], set()
    start = {"다: 빈칸 토큰이 0": False}
    for i, (n, v) in enumerate(L.found.items()):
        same, two, first, late = abs(v[0] - v[2]) < 1e-6, abs(v[3] - 2) < 1e-6, start.get(n, True), v[4] < 1e-6
        rows.append([f"{abs(v[0]):.4f}", "같다" if same else f"손 {v[2]:.4f}", ("완료 없음" if v[1] < 1e-6 else f"{v[3]:.1f}분"), "맞다" if first else "0, 1", "맞다" if late else "어긋남"])
        bad |= {(i, j + 1) for j, ok in enumerate((same, two, first, late)) if not ok}
    names = ["정상", "가 조제 지연에 율", "나 처방을 안 돌려놓음", "다 빈칸 토큰 0", "라 억제 arc 빠짐"]
    grid(ax, 23.5, 39, rows, cell=15, cell_h=6.6, fs=10.5, rows=names, cols=cols, colors=lambda i, j, v: RED_SOFT if (i, j) in bad else (GRAY_SOFT if j == 0 else GREEN_SOFT))
    note(ax, 50, 2.5, "붉은 칸이 증상이다. 한 가지 검사만으로는 네 오류를 모두 잡지 못한다.", fs=10)


def leak(end, step=4.0):
    """오류 '나' 의 과도해석: 남은 칸이 없는(Slot + Tray = 0) 확률까지 균등화로 따라간다."""
    _, k, bad = L.FAULTS["나: 걸린 처방을 돌려놓지 않음"]
    out = []
    for nt in (L.NET, bad):
        st, arcs = L.explore(nt, (0, k, 0, 1, 0))
        q = 1.2
        P = np.eye(len(st))
        for i, j, key, p in arcs:
            P[i, j] += p / B[key] / q; P[i, i] -= p / B[key] / q
        M = np.zeros_like(P); w, T = math.exp(-q * step), np.eye(len(st))
        for n in range(60):
            M += w * T; T = T @ P; w *= q * step / (n + 1)
        x, y = np.eye(len(st))[0], []
        for _ in range(int(end / step) + 1):
            y.append(sum(p for p, m in zip(x, st) if m[1] == 0)); x = x @ M
        out.append(y)
    return np.arange(0, end + step / 2, step) / 60, out


@fig("leak", kind="plot", size=(8, 3.6))
def fig_leak(ax):
    t, (good, bad) = leak(4800)
    ax.plot(t, good, color=INDIGO, lw=2, label="정상 모델"); ax.plot(t, bad, color=RED, lw=2, label="나: 걸린 처방을 돌려놓지 않음")
    i = int(480 / 4)
    ax.plot(8, bad[i], "o", color=RED); ax.annotate(f"8시간: {bad[i]:.3f} (정상 {good[i]:.3f})", (8, bad[i]), (13, .2), fontsize=9.5, arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.set_xlabel("로봇을 켠 뒤 지난 시간 (h)"); ax.set_ylabel("칸이 없을 확률 P{#Slot=0}"); ax.set_ylim(0, 1.03); ax.legend(loc="center right")


@fig("stale", kind="plot", size=(8, 3.2))
def stale(ax):
    st, pi, _ = L.solve(slots=5)
    old = sum(p for p, m in zip(pi, st) if m[2] == 4)
    b = ax.barh(["칸 4개, 지금", "칸 5개, P{#Slot=0} 으로 읽음", "칸 5개, P{#Tray=4} 를 그대로 둠"], [L.now, L.plans["칸 하나 더"], old], .55,
                color=[MUTED, INDIGO, RED])
    ax.bar_label(b, fmt="%.4f", padding=4); ax.invert_yaxis(); ax.set_xlim(0, .19); ax.set_xlabel("보고되는 손 조제 비율")


run(__file__)
