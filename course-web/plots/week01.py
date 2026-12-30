"""1회차 그림 — 기숙사의 세탁기 한 대."""
import random

from srnfig import *

L = lab(1)
LAM, MU = 1 / L.WORK, 1 / L.REPAIR


def washer(ax, x, y, s=1.0, on=True, label=None):
    """세탁기: 네모 몸통, 둥근 문, 물결 또는 X."""
    c = INDIGO if on else RED
    ax.add_patch(Rectangle((x - 7 * s, y), 14 * s, 17 * s, facecolor=WHITE, edgecolor=c, lw=2, zorder=3))
    ax.plot([x - 7 * s, x + 7 * s], [y + 13.5 * s] * 2, color=c, lw=1.5, zorder=4)
    ax.add_patch(Circle((x + 4.5 * s, y + 15.2 * s), .8 * s, color=GREEN if on else RED, zorder=4))
    ax.add_patch(Circle((x, y + 7 * s), 4.6 * s, facecolor=BLUE_SOFT if on else GRAY_SOFT, edgecolor=c, lw=2, zorder=4))
    if on:
        u = np.linspace(-3.6, 3.6, 40)
        ax.plot(x + u * s, y + (7 + .8 * np.sin(u * 2)) * s, color=BLUE, lw=2, zorder=5)
    else:
        for k in (-1, 1):
            ax.plot([x - 2.2 * s, x + 2.2 * s], [y + (7 - 2.2 * k) * s, y + (7 + 2.2 * k) * s], color=RED, lw=2.5, zorder=5)
    if label:
        text(ax, x, y - 2.6, label, fs=10.5, color=INK if on else RED)


@fig("scene", size=(8, 4))
def scene(ax):
    ax.add_patch(Rectangle((0, 0), 100, 9, color=GRAY_SOFT, zorder=0))
    text(ax, 50, 46.5, "금요일 저녁 6시, 기숙사 지하 세탁실", fs=13, bold=True)
    washer(ax, 17, 9, 1.25, on=False)
    text(ax, 17, 5, "한 대뿐인 세탁기가 멈췄다", fs=10.5, color=RED)
    person(ax, 40, 9, s=12, color=GREEN)
    text(ax, 40, 5, "사감", fs=10.5)
    person(ax, 88, 9, s=11, color=INDIGO); person(ax, 77, 9, s=11, color=INDIGO)
    text(ax, 82.5, 5, "월요일 아침에 빨래할 학생들", fs=10.5)
    bubble(ax, 50, 34, 34, 11, "안내문을 붙일까,\n빠른 수리를 부를까?", fc=AMBER_SOFT, ec=AMBER, fs=11)
    bubble(ax, 84, 28, 24, 8, "월요일엔 되나요?", fs=10.5)


@fig("parts", size=(8, 3.9))
def parts(ax):
    text(ax, 50, 45.5, "그림의 재료 네 가지", fs=13, bold=True)
    xs = (13, 38, 63, 88)
    for x in xs:
        box(ax, x, 21, 22, 40, fc=WHITE, ec=LINE)
    place(ax, xs[0], 31, r=5)
    timed(ax, xs[1], 31, h=11, w=3.6)
    ax.add_patch(Circle((xs[2], 31), 1.7, color=INK, zorder=4))
    arrow(ax, (xs[3] - 7, 31), (xs[3] + 7, 31), lw=2)
    for x, name, what, ex in zip(xs, ("place", "transition", "token", "arc"),
                                 ("상태를 담는 자리", "일어나는 사건", "지금 여기라는 표시", "가져가고 놓는 길"),
                                 ("작동 자리\n고장 자리", "고장이 난다\n수리가 끝난다", "세탁기 한 대", "사건 앞뒤의\n자리를 잇는다")):
        text(ax, x, 20, name, fs=12.5, bold=True, color=INDIGO)
        text(ax, x, 14.5, what, fs=10.5)
        text(ax, x, 7, ex, fs=10, color=MUTED)


def loop(ax, up, down, x=50, y=25, w=30, h=11, r=4.2, names=True, hot=None, colors=(WHITE, WHITE), ghost=0):
    """Up 과 Down 이 Fail(위), Repair(아래)로 이어진 고리."""
    U = place(ax, x - w / 2, y, "Up" if names else "", up, r=r, fc=colors[0], side="left")
    D = place(ax, x + w / 2, y, "Down" if names else "", down, r=r, fc=colors[1], side="right")
    F = timed(ax, x, y + h, "Fail" if names else "", w=r * .72, h=r * 2, fc=AMBER if hot == "Fail" else WHITE)
    R = timed(ax, x, y - h, "Repair" if names else "", side="below", w=r * .72, h=r * 2, fc=AMBER if hot == "Repair" else WHITE)
    arc(ax, U, F); arc(ax, F, D); arc(ax, D, R); arc(ax, R, U)
    return U, D, F, R


@fig("net", size=(8, 4.1))
def fig_net(ax):
    loop(ax, 0, 1, x=50, y=25, w=36, h=13, r=5)
    note(ax, 50, 49, f"고장: 평균 {L.WORK:.0f}시간 작동한 뒤", fs=10.5)
    note(ax, 50, 1.8, f"수리 완료: 평균 {L.REPAIR:.0f}시간 뒤", fs=10.5)
    washer(ax, 11, 18, .8, on=True); washer(ax, 89, 18, .8, on=False)
    note(ax, 11, 14.5, "토큰이 Up 이면", fs=10); note(ax, 89, 14.5, "토큰이 Down 이면", fs=10)


@fig("enabled", size=(8, 3.5))
def enabled(ax):
    text(ax, 50, 41, "활성인가? 입력 자리만 본다", fs=13, bold=True)
    for x, tok, ok in ((25, 1, True), (75, 0, False)):
        a = place(ax, x - 15, 22, "입력 자리", tok, r=4.6)
        t = timed(ax, x, 22, "", fc=AMBER if ok else GRAY_SOFT)
        b = place(ax, x + 15, 22, "출력 자리", 0, r=4.6)
        arc(ax, a, t); arc(ax, t, b)
        text(ax, x, 32, "활성" if ok else "활성이 아님", fs=11.5, bold=True, color="#9a6200" if ok else MUTED)
        text(ax, x, 6, "토큰이 있다. 지연이 흐른다" if ok else "토큰이 없다. 아무 일도 없다", fs=10.5)
    line(ax, (50, 6), (50, 36), color=LINE)


@fig("firing", size=(8, 3.6))
def firing(ax):
    heads = ("① 발화 직전", "② 발화하는 순간", "③ 발화 직후")
    for k, x in enumerate((17, 50, 83)):
        text(ax, x, 41, heads[k], fs=11.5, bold=True)
        a = place(ax, x - 10, 25, "Down", 1 if k == 0 else 0, r=3.6)
        t = timed(ax, x, 25, "Repair", w=2.6, h=8, fc=AMBER if k < 2 else WHITE)
        b = place(ax, x + 10, 25, "Up", 1 if k == 2 else 0, r=3.6)
        arc(ax, a, t); arc(ax, t, b)
        if k == 1:
            text(ax, x - 10, 25, "−1", fs=11, bold=True, color=RED); text(ax, x + 10, 25, "+1", fs=11, bold=True, color=GREEN)
        text(ax, x, 11, ("(Up, Down) = (0, 1)", "빼고 더하기를 한꺼번에", "(Up, Down) = (1, 0)")[k], fs=10.5, color=INDIGO)
    note(ax, 50, 4, "Down 에서 하나를 빼고 Up 에 하나를 더한다. 중간에 토큰이 떠 있는 시간은 없다.", fs=10.5)


@fig("tokengame", size=(8, 5.6))
def tokengame(ax):
    shots = [("금요일 18시에서 시작", 0.0, L.DOWN)] + [(f"{'수리 끝' if n == 'Repair' else '고장'}", t, m) for t, n, m in L.log[:3]]
    for k, (title, t, m) in enumerate(shots):
        x, y = 25 + 50 * (k % 2), 52 - 34 * (k // 2)
        text(ax, x, y + 14.5, f"{'①②③④'[k]} {t:.1f}시간: {title}", fs=11, bold=True)
        loop(ax, m[0], m[1], x=x, y=y, w=22, h=7, r=3.4, names=False, hot="Fail" if m[0] else "Repair")
        text(ax, x - 16.5, y, "Up", fs=10); text(ax, x + 17.5, y, "Down", fs=10)
        text(ax, x, y, f"({m[0]}, {m[1]})", fs=11, color=INDIGO)
    note(ax, 50, 2, "주황색 막대가 지금 활성인 전이다. 언제나 하나뿐이다.", fs=10.5)


@fig("states", size=(8, 2.6))
def states(ax):
    a = state(ax, 26, 17, "(1, 0) 작동", f"장기 확률 {L.A:.4f}", w=24, h=11, fs=11.5)
    b = state(ax, 74, 17, "(0, 1) 고장", f"장기 확률 {1 - L.A:.4f}", w=24, h=11, fc=RED_SOFT, ec=RED, fs=11.5)
    both(ax, a, b, f"고장의 율 1/{L.WORK:.0f}", f"수리의 율 1/{L.REPAIR:.0f}", rad=.3, fs=10.5, off=2.4)


def weekend(rng, hours, up=False):
    t, spans = 0.0, []
    while t < hours:
        d = rng.expovariate(LAM if up else MU)
        spans.append((t, min(t + d, hours), "작동" if up else "고장"))
        t += d; up = not up
    return spans


DAYS = ([0, 6, 30, 54, 62], ["금 18시", "토 0시", "일 0시", "월 0시", "월 8시"])


@fig("timeline", kind="plot", size=(8, 4))
def timeline(ax):
    rng = random.Random(5)
    rows = [weekend(rng, L.MONDAY) for _ in range(12)]
    n = sum(r[-1][2] == "작동" for r in rows)
    colors = {"작동": INDIGO, "고장": RED_SOFT}
    bars(ax, [(f"주말 {i + 1}", r) for i, r in enumerate(rows)], colors, height_=.72)
    for k, c in colors.items():
        ax.bar(0, 0, color=c, label=k)
    ax.axvline(L.MONDAY, color=INK, lw=2); ax.set_xticks(*DAYS); ax.set_xlim(0, 63); ax.grid(False)
    ax.legend(ncol=2, loc="lower center", bbox_to_anchor=(.3, 1), frameon=False)
    ax.set_title(f"월요일 8시에 작동: 12번 가운데 {n}번", loc="right", fontsize=11)


@fig("lifetime", panels=("plot", "plot"), size=(8.4, 3.5))
def lifetime(axes):
    rng = random.Random(3)
    for ax, mean, col, name in zip(axes, (L.WORK, L.REPAIR), (INDIGO, GREEN), ("고장까지의 시간", "수리에 걸린 시간")):
        xs = [rng.expovariate(1 / mean) for _ in range(5000)]
        ax.hist(xs, bins=np.linspace(0, 5 * mean, 31), density=True, color=col, alpha=.35, edgecolor=WHITE)
        t = np.linspace(0, 5 * mean, 200); ax.plot(t, np.exp(-t / mean) / mean, color=col, lw=2)
        ax.axvline(mean, color=INK, ls=":", lw=1.4)
        ax.text(mean * 1.12, .86 / mean, f"평균 {mean:.0f}시간", fontsize=10)
        ax.text(mean * 1.12, .7 / mean, f"평균을 넘기는 몫 {math.exp(-1):.0%}", fontsize=10, color=MUTED)
        style(ax, "시간 (h)", None, name); ax.set_yticks([]); ax.set_xlim(0, 5 * mean); ax.set_xticks([k * mean for k in range(5)])


@fig("curves", kind="plot", size=(8, 3.9))
def curves(ax):
    t = np.linspace(0, 120, 300)
    for p0, c, s in ((1, INDIGO, "금요일에 작동"), (0, RED, "금요일에 고장")):
        ax.plot(t, [L.formula(p0, x) for x in t], color=c, lw=2.2, label=s)
        v = L.formula(p0, L.MONDAY); ax.plot([L.MONDAY], [v], "o", color=c, ms=7)
        ax.annotate(f"{v:.4f}", (L.MONDAY, v), (L.MONDAY + 3, v + (.07 if p0 else -.12)), fontsize=10.5, color=c)
    ax.axhline(L.A, color=MUTED, ls="--", lw=1.2); ax.text(119, L.A + .025, f"장기 값 {L.A:.4f}", ha="right", fontsize=9.5, color=MUTED)
    ax.axvline(L.MONDAY, color=INK, ls=":", lw=1.3); ax.text(L.MONDAY + 1, .05, "월요일 8시", fontsize=10)
    ax.set_ylim(0, 1.03); ax.set_xlim(0, 120)
    ax.set_xlabel("금요일 18시부터 지난 시간 (h)"); ax.set_ylabel("돌고 있을 확률"); ax.legend(loc="lower right")


@fig("forget", kind="plot", size=(8, 3.6))
def forget(ax):
    half = math.log(2) / (LAM + MU)
    ks = np.arange(0, 8)
    v = [L.formula(1, k * half) - L.formula(0, k * half) for k in ks]
    t = np.linspace(0, 7.4 * half, 200)
    ax.bar(ks * half, v, width=half * .55, color=INDIGO_SOFT, edgecolor=INDIGO)
    ax.plot(t, np.exp(-(LAM + MU) * t), color=INDIGO, lw=2)
    for k, x in zip(ks, v):
        ax.text(k * half + (1 if k < 4 else 0), x + .03, f"{x:.3f}", ha="left" if k < 4 else "center", fontsize=9.5)
    ax.axvline(L.MONDAY, color=RED, ls=":", lw=1.6); ax.text(L.MONDAY + 1, .6, f"월요일 8시\n{math.exp(-(LAM + MU) * L.MONDAY):.3f}", fontsize=10, color=RED)
    ax.set_xticks(ks * half, [f"{k * half:.0f}" for k in ks]); ax.set_ylim(0, 1.12)
    ax.set_xlabel("지난 시간 (h), 눈금 하나가 반감기"); ax.set_ylabel("두 시작의 확률 차이")


@fig("flow", size=(8, 3.6))
def flow(ax):
    text(ax, 50, 41.5, "아주 짧은 시간 Δ 동안 확률이 옮겨 가는 양", fs=12.5, bold=True)
    a = box(ax, 20, 22, 24, 15, "작동\n확률 p", fs=12.5); b = box(ax, 80, 22, 24, 15, "고장\n확률 1 − p", fc=RED_SOFT, ec=RED, fs=12.5)
    arrow(ax, (33, 26), (67, 26), f"나가는 몫  p × Δ/{L.WORK:.0f}", color=RED, fs=11, lw=2)
    arrow(ax, (67, 18), (33, 18), f"들어오는 몫  (1 − p) × Δ/{L.REPAIR:.0f}", color=GREEN, fs=11, lw=2, off=-2.6)
    note(ax, 50, 5, f"두 몫이 같아지는 p = {L.A:.4f} 에서 확률이 멈춘다.", fs=11)


def fixed(t):
    """수리가 정확히 REPAIR 시간일 때 고장에서 시작해 t 에 작동 중일 확률."""
    p, n = 0.0, 1
    while t - n * L.REPAIR >= 0:
        s = LAM * (t - n * L.REPAIR)
        p += s ** (n - 1) / math.factorial(n - 1) * math.exp(-s); n += 1
    return p


@fig("fixed", kind="plot", size=(8, 3.6))
def fig_fixed(ax):
    t = np.linspace(0, 120, 1201)
    ax.plot(t, [L.formula(0, x) for x in t], color=INDIGO, lw=2.2, label="수리 시간이 지수분포, 평균 24시간")
    ax.plot(t, [fixed(x) for x in t], color="#d98a00", lw=2.2, label="수리 시간이 언제나 정확히 24시간")
    ax.axhline(L.A, color=MUTED, ls="--", lw=1.2); ax.axvline(L.MONDAY, color=INK, ls=":", lw=1.3)
    ax.text(L.MONDAY + 1, .5, f"월요일 8시\n지수 {L.formula(0, L.MONDAY):.4f}\n고정 {fixed(L.MONDAY):.4f}", fontsize=10)
    ax.set_xlabel("고장 난 뒤 지난 시간 (h)"); ax.set_ylabel("돌고 있을 확률"); ax.set_ylim(0, 1.05); ax.set_xlim(0, 120)
    ax.legend(loc="lower right")


@fig("decision", kind="plot", size=(8, 3.7))
def decision(ax):
    r = np.linspace(3, 40, 200)
    ax.plot(r, [L.formula(0, L.MONDAY, repair=x) for x in r], color=INDIGO, lw=2.2, label="월요일 8시의 확률")
    ax.plot(r, [L.WORK / (L.WORK + x) for x in r], color=MUTED, lw=1.6, ls="--", label="장기 값")
    ax.axhline(.9, color=RED, lw=1.4); ax.text(39.8, .906, "사감의 기준 0.90", ha="right", fontsize=10, color=RED)
    for x, s in ((12, "빠른 수리"), (24, "보통 수리")):
        v = L.formula(0, L.MONDAY, repair=x); ax.plot([x], [v], "o", color=INDIGO, ms=8)
        ax.annotate(f"{s} {x}시간\n{v:.4f}", (x, v), (x - 1, v - .075), ha="right", fontsize=10)
    ax.set_xlabel("수리의 평균 시간 (h)"); ax.set_ylabel("돌고 있을 확률"); ax.set_ylim(.6, 1); ax.legend(loc="lower left")


run(__file__)
