"""14회차 그림 — 노트북 수리점의 이틀 약속."""
import random

from srnfig import *

L = lab(14)
A, B = "한솔 (1단계)", "두리 (3단계)"
CA, CB = RED, INDIGO
T = np.linspace(0, 96, 193)


def laptop(ax, x, y, s=1.0, color=INK, fc=WHITE):
    ax.add_patch(Rectangle((x - 4 * s, y), 8 * s, 5.4 * s, facecolor=fc, edgecolor=color, lw=1.6, zorder=3))
    ax.add_patch(Rectangle((x - 5 * s, y - 1.2 * s), 10 * s, 1.2 * s, facecolor=color, edgecolor=color, zorder=3))


@fig("scene", size=(8, 4.2))
def scene(ax):
    text(ax, 50, 49, "월요일 아침 9시, 발표는 수요일 아침 9시", fs=13, bold=True)
    ax.add_patch(Rectangle((0, 0), 100, 7, color=GRAY_SOFT, zorder=0))
    for x, name, c, soft in ((20, "한솔 수리점", CA, RED_SOFT), (80, "두리 수리점", CB, INDIGO_SOFT)):
        ax.add_patch(Rectangle((x - 17, 7), 34, 27, facecolor=soft, edgecolor=c, lw=1.6, zorder=1))
        ax.add_patch(Rectangle((x - 18.5, 34), 37, 7, facecolor=c, edgecolor=c, zorder=1))
        text(ax, x, 37.5, name, fs=12, bold=True, color=WHITE)
        text(ax, x, 30, "평균 24시간", fs=11)
    person(ax, 13, 8, s=10, color=CA); laptop(ax, 26, 11, .8, CA)
    text(ax, 20, 24.5, "손댄 자리에서 끝까지", fs=9.5)
    for x, s in ((69, "진단"), (80, "교체"), (91, "검사")):
        person(ax, x, 8, s=8, color=CB); box(ax, x, 21, 9, 5, s, fc=WHITE, ec=CB, fs=10)
    arrow(ax, (73.6, 21), (75.4, 21), color=CB, gap=0); arrow(ax, (84.6, 21), (86.4, 21), color=CB, gap=0)
    person(ax, 48, 7.5, s=11, color=GREEN); laptop(ax, 56, 9, .7, GREEN)
    text(ax, 50, 3.4, "소연", fs=11, color=GREEN)
    bubble(ax, 50, 27, 22, 11, "평균이 같으면\n아무 데나?", fc=AMBER_SOFT, ec=AMBER, tail=None)


@fig("net", size=(8, 4.3))
def net(ax):
    text(ax, 3, 49, "한솔 수리점: 단계 하나", fs=12, bold=True, ha="left", color=CA)
    a = place(ax, 30, 38, "받음", 1); t = timed(ax, 50, 38, "수리 24h"); b = place(ax, 70, 38, "완료")
    arc(ax, a, t); arc(ax, t, b)
    text(ax, 3, 24, "두리 수리점: 단계 셋", fs=12, bold=True, ha="left", color=CB)
    xs = (8, 36, 64, 92)
    ps = [place(ax, x, 12, s, int(i == 0)) for i, (x, s) in enumerate(zip(xs, ("받음", "진단 끝", "교체 끝", "완료")))]
    for i, s in enumerate(("진단 8h", "교체 8h", "검사 8h")):
        t = timed(ax, xs[i] + 14, 12, s, h=8); arc(ax, ps[i], t); arc(ax, t, ps[i + 1])


@fig("folded", size=(8, 4.2))
def folded(ax):
    text(ax, 50, 49.5, "세 장소를 하나로 접으면 토큰 수가 남은 단계다", fs=12.5, bold=True)
    rows = [("맡긴 때", 3, "완료 아님"), ("진단이 끝남", 2, "완료 아님"), ("교체까지 끝남", 1, "완료 아님"),
            ("검사까지 끝남", 0, "완료")]
    for k, (s, n, e) in enumerate(rows):
        x = 13 + 24.7 * k
        text(ax, x, 41.5, "①②③④"[k] + " " + s, fs=10.5, bold=True)
        l = place(ax, x - 7, 25, "Left", n, r=3.8); d = place(ax, x + 7, 25, "Done", 3 - n, r=3.8)
        t = timed(ax, x, 25, "Work", w=2, h=8, fc=AMBER if n else WHITE)
        arc(ax, l, t); arc(ax, t, d)
        text(ax, x, 12, f"#Left = {n}", fs=11, color=INDIGO)
        text(ax, x, 7.5, e, fs=10, color=GREEN if n == 0 else MUTED)
    note(ax, 50, 2, "주황색 Work 는 평균 8시간의 시간 전이다. 단일 서버이므로 한 번에 한 단계만 진행한다.", fs=10)


@fig("states", size=(8, 3.1))
def states(ax):
    p = L.transient(3, 24)
    text(ax, 50, 35, "두리 수리점: 맡기고 24시간이 지난 때의 확률", fs=12.5, bold=True)
    st = [state(ax, 12 + 25.3 * i, 19, s, f"{p[3 - i]:.4f}", w=16, fc=GREEN_SOFT if i == 3 else INDIGO_SOFT,
                ec=GREEN if i == 3 else INDIGO) for i, s in enumerate(("진단 중", "교체 중", "검사 중", "완료"))]
    for i in range(3):
        arrow(ax, st[i], st[i + 1], "1/8")
    note(ax, 50, 5, "완료에서 나가는 화살표가 없다. 한번 들어가면 머무는 흡수 상태다.", fs=10)


@fig("shapes", panels=("plot", "plot"), size=(8.6, 3.8))
def shapes(axes):
    dens = lambda k: (k / 24) ** k * T ** (k - 1) * np.exp(-k * T / 24) / math.factorial(k - 1)
    for k, c, s in ((1, CA, A), (3, CB, B)):
        axes[0].plot(T, dens(k), color=c, lw=2, label=s)
        axes[1].plot(T, [L.closed(k, t) for t in T], color=c, lw=2, label=s)
    lo, hi = 10.0, 60.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if L.closed(3, m) < L.closed(1, m) else (lo, m)
    axes[1].plot(hi, L.closed(1, hi), "o", color=INK, ms=6, zorder=5)
    axes[1].annotate(f"{hi:.1f}시간에서 교차", (hi, L.closed(1, hi)), (51, .46), fontsize=9.5,
                     arrowprops=dict(arrowstyle="-", color=MUTED))
    axes[1].axvline(48, color=GREEN, ls="--", lw=1.4); axes[1].text(49.5, .06, "이틀 약속", fontsize=9.5, color=GREEN)
    axes[0].axvline(24, color=MUTED, ls=":", lw=1.4); axes[0].text(25.5, .039, "평균 24시간", fontsize=9.5, color=MUTED)
    style(axes[0], "수리 시간 (h)", None, "언제 끝나기 쉬운가 (밀도)"); style(axes[1], "기한 (h)", None, "기한 안에 끝날 확률")
    axes[0].legend(loc="center right")
    for a in axes:
        a.set_xticks(range(0, 97, 24)); a.set_ylim(bottom=0)


@fig("timeline", kind="plot", size=(8, 4.4))
def timeline(ax):
    rng = random.Random(5)
    rows, colors = [], {"수리": RED_SOFT, "진단": INDIGO_SOFT, "교체": "#a9a5ec", "검사": INDIGO, "늦음": RED}
    late = [0, 0]
    for i in range(7):
        x = L.draw(1, rng)
        spans = [(0, min(x, 48), "수리")] + ([(48, x, "늦음")] if x > 48 else [])
        late[0] += x > 48
        rows.append((f"한솔 {i + 1}", spans))
    for i in range(7):
        t, spans = 0.0, []
        for s in ("진단", "교체", "검사"):
            d = rng.expovariate(1 / 8); spans.append((t, t + d, s)); t += d
        late[1] += t > 48
        rows.append((f"두리 {i + 1}", spans))
    bars(ax, rows, colors, fs=8.5)
    ax.axvline(48, color=GREEN, ls="--", lw=1.6)
    for k, c in colors.items():
        ax.bar(0, 0, color=c, label={"늦음": "48시간을 넘긴 시간"}.get(k, k))
    ax.legend(ncol=5, loc="upper center", bbox_to_anchor=(.5, 1.12), frameon=False, fontsize=9.5)
    ax.set_xlabel("맡긴 뒤 지난 시간 (h), 초록 점선은 48시간"); ax.set_xlim(left=0)


@fig("stages", kind="plot", size=(8, 3.9))
def stages(ax):
    for k, c in zip((1, 2, 3, 6, 12, 48), SERIES):
        ax.plot(T, [L.closed(k, t) for t in T], color=c, lw=2, label=f"{k}단계, 48h 안 {L.closed(k, 48):.3f}")
    ax.axvline(48, color=MUTED, ls="--", lw=1.2); ax.axvline(24, color=MUTED, ls=":", lw=1.2)
    ax.text(22.8, .93, "평균", fontsize=9.5, color=MUTED, ha="right")
    ax.set_xticks(range(0, 97, 12)); ax.set_xlabel("기한 (h)"); ax.set_ylabel("기한 안에 끝날 확률"); ax.set_ylim(0, 1.03)
    ax.legend(loc="lower right")


@fig("fit", panels=("plot", "plot"), size=(8.6, 3.6))
def fit(axes):
    r = sorted(L.RECORDS)
    axes[0].bar(range(1, 9), L.RECORDS, color=INDIGO_SOFT, edgecolor=INDIGO)
    axes[0].axhline(L.m, color=INK, lw=1.4); axes[0].set_xticks(range(1, 9)); axes[0].set_ylim(0, 56)
    axes[0].text(.5, L.m + 1.2, f"평균 {L.m:.0f}h", fontsize=9.5)
    style(axes[0], "수리 번호", "걸린 시간 (h)", "최근 여덟 건의 기록")
    axes[1].step([0] + r + [96], [i / 8 for i in range(9)] + [1], where="post", color=INK, lw=1.6, label="기록")
    axes[1].plot(T, [L.closed(1, t) for t in T], color=CA, lw=2, label="1단계")
    axes[1].plot(T, [L.closed(3, t) for t in T], color=CB, lw=2, label="3단계")
    style(axes[1], "시간 (h)", "끝난 비율", "어느 곡선이 기록을 닮았나"); axes[1].legend(loc="lower right")
    axes[1].set_xticks(range(0, 97, 24)); axes[1].set_xlim(0, 80)


@fig("remaining", panels=("plot", "plot"), size=(8.6, 3.6))
def remaining(axes):
    t = np.linspace(0, 96, 97)
    for k, c, s in ((1, CA, A), (3, CB, B)):
        y = [L.remaining(k, x) for x in t]
        axes[0].plot(t, y, color=c, lw=2, label=s)
        axes[0].plot([24], [y[24]], "o", color=c)
        axes[0].text(26, y[24] + 1, f"{y[24]:.2f}h", fontsize=9.5, color=c)
    axes[0].axhline(8, color=MUTED, ls=":", lw=1.2); axes[0].text(2, 6, "마지막 단계 하나의 평균 8h", fontsize=9, color=MUTED)
    axes[0].set_ylim(0, 30); axes[0].set_xticks(range(0, 97, 24)); axes[0].legend(loc="upper right", fontsize=9)
    style(axes[0], "이미 지난 시간 (h)", None, "안 끝났을 때 남은 평균 시간")
    base = np.zeros(3)
    ps = [L.transient(3, x) for x in (0, 24, 48)]
    for j, s, c in ((3, "진단 중", INDIGO_SOFT), (2, "교체 중", "#a9a5ec"), (1, "검사 중", INDIGO)):
        v = np.array([p[j] / (1 - p[0]) for p in ps])
        axes[1].bar(range(3), v, .6, bottom=base, color=c, label=s); base += v
    axes[1].set_xticks(range(3), ["0h", "24h", "48h"]); axes[1].set_ylim(0, 1.35); axes[1].set_yticks([0, .5, 1])
    axes[1].legend(ncol=3, loc="upper center", fontsize=8.5)
    style(axes[1], "이미 지난 시간", None, "안 끝났다면 지금 어느 단계인가")


@fig("queue-net", size=(8, 4.5))
def queue_net(ax):
    y = 27
    ar = timed(ax, 9, y, "Arrive\n평균 40h", h=8); w = place(ax, 26, y, "Wait", 2, r=3.8, side="above")
    st = immediate(ax, 41, y, "Start", h=8); l = place(ax, 55, y, "Left", 2, r=3.8, side="above")
    wk = timed(ax, 69, y, "Work 8h", h=8); d = place(ax, 82, y, "Did", 1, r=3.8, side="above")
    fi = immediate(ax, 95, y, "Finish", h=8)
    b = place(ax, 68, 9, "Bench", 0, r=3.8)
    arc(ax, ar, w); arc(ax, w, st); arc(ax, st, l, mult=3); arc(ax, l, wk); arc(ax, wk, d); arc(ax, d, fi, mult=3)
    arc(ax, fi, b); arc(ax, b, st)
    text(ax, 50, 51, "수리대가 하나이면 앞의 노트북이 끝나야 시작한다", fs=12.5, bold=True)
    note(ax, 50, 44.5, "그림의 순간: 두 대가 기다리고, 수리대의 노트북은 진단이 끝나 두 단계가 남았다.", fs=10)


@fig("handover", panels=("plot", "plot"), size=(8.6, 3.8), widths=[1, 1.5])
def handover(axes):
    w = [L.waits[k][1] for k in (1, 3)]
    axes[0].bar([0, 1], w, .55, color=AMBER, label="앞사람을 기다림")
    b = axes[0].bar([0, 1], [24, 24], .55, bottom=w, color=[RED_SOFT, INDIGO_SOFT], label="내 수리")
    axes[0].bar_label(b, [f"{x + 24:.0f}h" for x in w], padding=3)
    for i, x in enumerate(w):
        axes[0].text(i, x / 2, f"대기 {x:.0f}h", ha="center", va="center", fontsize=9.5)
        axes[0].text(i, x + 12, "수리 24h", ha="center", va="center", fontsize=9.5)
    axes[0].set_xticks([0, 1], ["한솔", "두리"]); axes[0].set_ylim(0, 70); style(axes[0], None, None, "맡긴 뒤 찾을 때까지 평균")
    t = np.linspace(0, 240, 121)
    for k, c, s in ((1, CA, "한솔"), (3, CB, "두리")):
        axes[1].plot(t, [L.handover(k, x) for x in t], color=c, lw=2, label=f"{s}, 대기 포함")
        axes[1].plot(t, [L.closed(k, x) for x in t], color=c, lw=1.3, ls=":", label=f"{s}, 수리만")
    axes[1].axvline(48, color=GREEN, ls="--", lw=1.4); axes[1].axhline(.95, color=MUTED, lw=1)
    axes[1].text(0, .965, "95%", fontsize=9, color=MUTED); axes[1].set_ylim(0, 1.04)
    axes[1].set_xticks(range(0, 241, 48)); axes[1].legend(loc="lower right", fontsize=9)
    style(axes[1], "맡긴 때부터 잰 기한 (h)", None, "기한 안에 찾을 확률")


@fig("mistake", kind="plot", size=(8, 3.5))
def mistake(ax):
    ax.plot(T, [L.closed(3, t) for t in T], color=CB, lw=2, label="옳은 모델: 세 단계를 차례로 (단일 서버)")
    ax.plot(T, (1 - np.exp(-T / 8)) ** 3, color="#d98a00", lw=2, label="잘못: 세 단계를 한꺼번에 (무한 서버)")
    v = (1 - math.exp(-1)) ** 3
    ax.plot([8, 8], [L.closed(3, 8), v], "o", color=INK, ms=5)
    ax.annotate(f"8시간: {v:.3f}", (8, v), (6.8, v + .03), fontsize=9.5, ha="right")
    ax.annotate(f"8시간: {L.closed(3, 8):.3f}", (8, L.closed(3, 8)), (13, L.closed(3, 8) - .05), fontsize=9.5)
    ax.set_xlabel("기한 (h)"); ax.set_ylabel("완료 확률"); ax.set_xticks(range(0, 97, 12)); ax.legend(loc="lower right")


run(__file__)
