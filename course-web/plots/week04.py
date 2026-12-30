"""4회차 그림 — 풍력 발전기 세 대와 정비팀 하나."""
import random

from srnfig import *

L = lab(4)
LAM, MU = 1 / L.MTTF, 1 / L.MTTR


def turbine(ax, x, y, s=1.0, ok=True):
    c = INDIGO if ok else RED
    ax.plot([x, x], [y, y + 14 * s], color=c, lw=3, zorder=3)
    for a in (90, 210, 330):
        a = math.radians(a + (0 if ok else 25))
        ax.plot([x, x + 7 * s * math.cos(a)], [y + 14 * s, y + 14 * s + 7 * s * math.sin(a)], color=c, lw=3, zorder=3,
                solid_capstyle="round")
    ax.add_patch(Circle((x, y + 14 * s), 1.1 * s, color=c, zorder=4))


@fig("scene", size=(8, 3.7))
def scene(ax):
    ax.add_patch(Rectangle((0, 0), 100, 12, color=BLUE_SOFT, zorder=0))
    for x, ok, s in ((14, True, "1호기 작동"), (34, False, "2호기 정비 중"), (54, False, "3호기 고장, 대기")):
        turbine(ax, x, 11, ok=ok)
        text(ax, x, 6.5, s, fs=10.5, color=INK if ok else RED)
    person(ax, 42, 13, s=8, color=GREEN)
    text(ax, 45.5, 22.8, "정비팀", fs=10, color=GREEN)
    box(ax, 82, 34, 30, 13, "배는 한 척,\n정비팀도 하나", fc=GREEN_SOFT, ec=GREEN)
    box(ax, 82, 19, 30, 10, "3호기는 언제 고쳐지나?", fc=AMBER_SOFT, ec=AMBER)
    text(ax, 34, 42, "해상 풍력 단지의 어느 오후", fs=13, bold=True)


def net(ax, tokens, y0=20, hot=None, dx=0, crew=1):
    up = place(ax, 14 + dx, y0, "Up", tokens[0])
    dn = place(ax, 58 + dx, y0, "Down", tokens[1], side="above")
    fail = timed(ax, 36 + dx, y0 + 11, "Fail", fc=AMBER_SOFT if hot == "Fail" else WHITE)
    rep = timed(ax, 36 + dx, y0 - 11, "Repair", side="below", fc=AMBER_SOFT if hot == "Repair" else WHITE)
    cr = place(ax, 80 + dx, y0 - 11, "Crew", crew)
    arc(ax, up, fail); arc(ax, fail, dn); arc(ax, dn, rep); arc(ax, rep, up)
    arc(ax, cr, rep, rad=0.18); arc(ax, rep, cr, rad=0.18)


@fig("net", size=(8, 3.8))
def fig_net(ax):
    net(ax, (3, 0), y0=25)
    note(ax, 36, 45, "평균 800시간 × 대수만큼 빨라짐", fs=10)
    note(ax, 80, 21, "정비팀 토큰 하나", fs=10, color=GREEN)


@fig("degree", size=(8, 4.2))
def degree(ax):
    rows = [(3, 0), (2, 1), (1, 2), (0, 3)]
    vals = []
    for u, d in rows:
        vals.append([f"({u}, {d}, 1)", u, f"{u}/800", f"min({d}, 1) = {min(d, 1)}", f"{min(d, 1)}/40", max(d - 1, 0)])
    text(ax, 50, 48, "활성도가 율을 정한다", fs=13, bold=True)
    grid(ax, 5, 40, vals, cell=15, cell_h=8, fs=11,
         cols=["marking", "Fail 활성도", "Fail 율", "Repair 활성도", "Repair 율", "기다리는 대수"],
         colors=lambda i, j, v: AMBER_SOFT if j == 5 and v else (GREEN_SOFT if j in (3, 4) and i else None))
    note(ax, 50, 4, "고장이 두 대, 세 대로 늘어도 Repair 의 율은 그대로다. 넘치는 만큼이 대기열이 된다.", fs=10.5)


@fig("tokengame", size=(8, 6.2))
def tokengame(ax):
    steps = [("① 처음: 세 대 모두 작동", (3, 0), "Fail"), ("② 첫 고장: 정비 시작", (2, 1), "Fail"),
             ("③ 둘째 고장: 한 대는 대기", (1, 2), "Repair"), ("④ 정비 완료: 대기하던 것이 이어짐", (2, 1), None)]
    for k, (title, (u, d), hot) in enumerate(steps):
        ox, oy = 50 * (k % 2), 58 - 38 * (k // 2)
        text(ax, ox + 24, oy + 16, title, fs=11, bold=True)
        up = place(ax, ox + 7, oy, "Up", u, r=3.6)
        dn = place(ax, ox + 30, oy, "Down", d, r=3.6, side="above")
        f = timed(ax, ox + 18.5, oy + 7.5, "", w=2.4, h=6, fc=AMBER if hot == "Fail" else WHITE)
        r = timed(ax, ox + 18.5, oy - 7.5, "", w=2.4, h=6, fc=AMBER if hot == "Repair" else WHITE)
        c = place(ax, ox + 43, oy - 7.5, "Crew", 1, r=3.2)
        arc(ax, up, f); arc(ax, f, dn); arc(ax, dn, r); arc(ax, r, up); arc(ax, c, r, rad=.15); arc(ax, r, c, rad=.15)
        text(ax, ox + 18.5, oy - 14, f"({u}, {d}, 1)", fs=10.5, color=INDIGO)
    note(ax, 50, 2.2, "주황색 막대가 다음에 발화하는 전이다 (왼쪽 위 → 오른쪽 위 → 왼쪽 아래 → 오른쪽 아래).", fs=10)


@fig("states", size=(8, 2.9))
def states(ax):
    st = [state(ax, 13 + 24.6 * i, 18, f"{m[0]}대 작동", f"π = {p:.4f}", w=15) for i, (m, p) in enumerate(zip(L.states, L.pi))]
    for i in range(3):
        both(ax, st[i], st[i + 1], f"{3 - i}/800", "1/40", rad=.35)


@fig("timeline", kind="plot", size=(8, 3.4))
def timeline(ax):
    rng, end = random.Random(11), 1500
    t, down, spans, since = 0.0, [], [[], [], []], [0.0] * 3
    kind = ["작동"] * 3

    def close(i, now, new):
        spans[i].append((since[i], now, kind[i])); since[i] = now; kind[i] = new
    while True:
        up = [i for i in range(3) if kind[i] == "작동"]
        rate = len(up) * LAM * 4 + (MU if down else 0)          # 그림에서 잘 보이게 고장률을 네 배로
        t += rng.expovariate(rate)
        if t >= end:
            break
        if rng.random() < len(up) * LAM * 4 / rate:
            i = rng.choice(up); close(i, t, "대기" if down else "정비"); down.append(i)
        else:
            close(down.pop(0), t, "작동")
            if down:
                close(down[0], t, "정비")
    for i in range(3):
        close(i, end, "")
    colors = {"작동": INDIGO_SOFT, "정비": GREEN, "대기": RED}
    bars(ax, [(f"{i + 1}호기", spans[i]) for i in range(3)], colors)
    for k, c in colors.items():
        ax.bar(0, 0, color=c, label=k)
    ax.set_xlabel("시간 (h)"); ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.16), frameon=False)


@fig("distribution", kind="plot", size=(8, 3.6))
def distribution(ax):
    ratios = (0.05, 0.25, 1.0)
    for k, r in enumerate(ratios):
        w = [1, 3 * r, 6 * r * r, 6 * r**3]
        v = [x / sum(w) for x in w]
        b = ax.bar(np.arange(4) + (k - 1) * .27, v, .25, color=SERIES[k], label=f"정비 {r * 800:.0f}시간")
        ax.bar_label(b, [f"{x:.2f}" if x >= .005 else f"{x:.4f}" for x in v], fontsize=8.5, padding=2)
    ax.set_xticks(range(4), ["3대 작동", "2대", "1대", "0대"]); ax.set_ylabel("장기 확률"); ax.set_ylim(0, 1); ax.legend()


@fig("crews", panels=("plot", "plot"), size=(8.4, 3.6))
def crews(axes):
    rep = np.linspace(20, 800, 60)
    for c, col in zip((1, 2, 3), SERIES):
        ups, waits = [], []
        for r in rep / 800:
            w = [1.0]
            for k in range(3):
                w.append(w[-1] * (3 - k) * r / min(k + 1, c))
            z = sum(w)
            ups.append(sum((3 - k) * x for k, x in enumerate(w)) / z)
            waits.append(sum(max(k - c, 0) * x for k, x in enumerate(w)) / z)
        axes[0].plot(rep, ups, color=col, lw=2, label=f"정비팀 {c}")
        axes[1].plot(rep, waits, color=col, lw=2, label=f"정비팀 {c}")
    for ax, t in zip(axes, ("평균 작동 대수", "정비를 기다리는 대수")):
        style(ax, "정비 한 건의 평균 시간 (h)", None, t); ax.set_xlim(0, 820); ax.axvline(40, color=MUTED, ls=":", lw=1.2)
    axes[0].legend(loc="lower left"); axes[0].text(55, 2.93, "지금: 40시간", fontsize=9, color=MUTED); axes[0].set_ylim(.7, 3.05)


@fig("mistake", kind="plot", size=(8, 3.3))
def mistake(ax):
    names = ["옳은 모델\n(Fail 무한 서버)", "Fail 을 단일 서버로", "토큰 게임\n40만 시간"]
    v = [L.up, L.wrong_up, L.sim]
    b = ax.barh(names, v, color=[INDIGO, RED, GREEN], height=.55)
    ax.bar_label(b, [f"{x:.4f}대" for x in v], padding=4); ax.set_xlim(2.7, 3.0); ax.invert_yaxis()
    ax.set_xlabel("평균 작동 대수 (축이 2.7에서 시작)")


run(__file__)
