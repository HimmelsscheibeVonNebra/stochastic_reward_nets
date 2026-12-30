"""18회차 그림 — 수강신청 서버의 대기실."""
import random

from srnfig import *

L = lab(18)
LAM, C, MU, CAP = L.ARRIVALS, L.WORKERS, L.MU, L.WORKERS * L.MU
K0, K1 = L.best, L.smallest(L.ARRIVALS * 1.05)          # 25자리, 도착이 5% 늘 때의 자리


def dist(room, rate=LAM, workers=C):
    w = [1.0]
    for n in range(1, room + 1):
        w.append(w[-1] * rate / (min(n, workers) * MU))
    return np.array(w) / sum(w)


def wait(room, rate=LAM, workers=C):
    p = dist(room, rate, workers)
    return 60 * sum(max(n - workers, 0) * x for n, x in enumerate(p)) / (rate * (1 - p[-1]))


def margin(room, workers=C):
    lo, hi = 0.0, 100.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if dist(room, mid, workers)[-1] <= L.TARGET else (lo, mid)
    return lo


def retry(rate, room=K0, workers=C, again=0.9, delay=10.0, most=70):
    """거절된 학생이 again 의 확률로 평균 delay 초 뒤 다시 누르는 두 차원 연쇄. (시도율, 시도 중 거절 비율, 끝내 못 한 학생 비율)"""
    th, w = 60 / delay, most + 1
    Q = np.zeros(((room + 1) * w,) * 2)
    for i in range(room + 1):
        for j in range(w):
            s, go = i * w + j, []
            if i < room:
                go.append((s + w, rate))
            elif j < most:
                go.append((s + 1, rate * again))
            if i:
                go.append((s - w, min(i, workers) * MU))
            if j:
                go.append((s + w - 1, j * th) if i < room else (s - 1, j * th * (1 - again)))
            for t, r in go:
                Q[s, t] += r
                Q[s, s] -= r
    A = Q.T.copy(); A[-1] = 1
    b = np.zeros(len(A)); b[-1] = 1
    pi = np.linalg.solve(A, b).reshape(room + 1, w)
    assert pi[:, -1].sum() < 1e-6
    j = np.arange(w)
    tries = rate + th * (pi @ j).sum()
    no = rate * pi[room].sum() + th * (pi[room] @ j)
    return tries, no / tries, (1 - again) * no / rate


def burst(room, workers=C, peak=30.0, minutes=3, end=15, h=0.01):
    """빈 서버가 처음 minutes 분은 peak, 그 뒤로는 평소 도착률을 받을 때: 시각별 거절 확률, 거절된 학생 수의 기댓값."""
    def step(rate):
        Q = np.zeros((room + 1,) * 2)
        for i in range(room + 1):
            if i < room:
                Q[i, i + 1] = rate
            if i:
                Q[i, i - 1] = min(i, workers) * MU
            Q[i, i] = -Q[i].sum()
        P, term = np.eye(room + 1), np.eye(room + 1)
        for k in range(1, 25):
            term = term @ Q * h / k
            P = P + term
        return P
    P1, P0, p, out, lost = step(peak), step(LAM), np.eye(room + 1)[0], [0.0], 0.0
    for s in range(round(end / h)):
        first = s < round(minutes / h)
        p = p @ (P1 if first else P0)
        out.append(p[-1])
        lost += (out[-1] + out[-2]) / 2 * h * (peak if first else LAM)
    return np.arange(len(out)) * h, np.array(out), lost


@fig("scene", size=(8, 4.2))
def scene(ax):
    text(ax, 50, 49, "수강신청 첫날, 오전 10시", fs=13, bold=True)
    for i, (x, y) in enumerate(((6, 29), (14, 29), (6, 15), (14, 15))):
        person(ax, x, y, s=8, color=INDIGO)
        ax.add_patch(Rectangle((x - 2.6, y - 1.8), 5.2, 2.6, facecolor=WHITE, edgecolor=INK, lw=1.2, zorder=4))
    text(ax, 10, 8.5, "1분에 10.8명", fs=10)
    ax.add_patch(nf.FancyBboxPatch((29, 14), 35, 24, boxstyle="round,pad=1", facecolor=AMBER_SOFT, edgecolor=AMBER, lw=1.5, zorder=1))
    text(ax, 46.5, 41.6, f"대기실 {K0 - C}자리", fs=11, bold=True)
    for i in range(K0 - C):
        x, y = 31.7 + 4.9 * (i % 7), 34 - 8 * (i // 7)
        ax.add_patch(Circle((x, y), 1.7, facecolor=INDIGO, edgecolor=INDIGO, lw=1.2, zorder=3))
    for i in range(C):
        box(ax, 85, 36 - 7.4 * i, 20, 5.6, f"창구 {i + 1}", fc=GREEN_SOFT, ec=GREEN, fs=10)
    text(ax, 85, 41.6, "한 건에 평균 20초", fs=10)
    arrow(ax, (19, 26), (27.3, 26)); arrow(ax, (65.7, 26), (74, 26))
    ax.plot([19, 24], [18, 5], color=RED, lw=1.6); arrow(ax, (24, 5), (34, 5), color=RED, gap=0)
    text(ax, 35.5, 5, "자리가 다 차면 \"잠시 뒤 다시 시도하세요\"", fs=10.5, color=RED, ha="left")


@fig("steps", size=(8, 2.6))
def steps(ax):
    text(ax, 50, 29, "이번 사례의 다섯 단계", fs=13, bold=True)
    items = [("① 질문", "거절 1% 이하인\n가장 작은 자리 수"), ("② 모델·보상", "빈자리 토큰,\n즉시 분기"), ("③ 독립 검증", "닫힌 식,\n학생별 흉내"),
             ("④ 해석", "자리 수와\n대기의 교환"), ("⑤ 한계", "재시도,\n10시 정각의 몰림")]
    prev = None
    for i, (a, b) in enumerate(items):
        x = 10.5 + 19.75 * i
        s = box(ax, x, 11, 16.4, 14, b, fc=[AMBER_SOFT, INDIGO_SOFT, GREEN_SOFT, INDIGO_SOFT, RED_SOFT][i],
                ec=[AMBER, INDIGO, GREEN, INDIGO, RED][i], fs=10)
        text(ax, x, 21, a, fs=10.5, bold=True)
        if prev:
            arrow(ax, prev, s, gap=.3)
        prev = s


def net(ax, x0, y0, k, room, free, click, hot=None, names=True, workers=4):
    X = lambda v: x0 + v * k
    Y = lambda v: y0 + v * k
    nm = (lambda s: s) if names else (lambda s: "")
    hl = lambda t: AMBER if hot == t else INK
    arr = timed(ax, X(4), Y(28), nm("Arrive"), w=3 * k, h=9 * k, fc=AMBER if hot == "Arrive" else WHITE)
    cl = place(ax, X(21), Y(28), "Click", click, r=4.2 * k, side="above")
    en = immediate(ax, X(39), Y(28), nm("Enter"), w=1.4 * k, h=9 * k, color=hl("Enter"))
    rm = place(ax, X(59), Y(28), "Room", room, r=4.2 * k, side="above")
    se = timed(ax, X(78), Y(28), nm("Serve"), w=3 * k, h=9 * k, fc=AMBER if hot == "Serve" else WHITE)
    wk = place(ax, X(94), Y(28), "Worker", workers, r=4.2 * k)
    fr = place(ax, X(59), Y(8), "Free", free, r=4.2 * k)
    rf = immediate(ax, X(21), Y(8), nm("Refuse"), side="below", w=1.4 * k, h=9 * k, color=hl("Refuse"))
    arc(ax, arr, cl); arc(ax, cl, en); arc(ax, en, rm); arc(ax, rm, se)
    arc(ax, wk, se, rad=.22); arc(ax, se, wk, rad=.22)
    arc(ax, se, fr); arc(ax, fr, en)
    arc(ax, cl, rf)
    arc(ax, fr, (X(22.2), Y(8)), inhibitor=True, color=RED)


@fig("net", size=(8, 4.1))
def fig_net(ax):
    net(ax, 1, 9, .98, K0 - 3, 3, 0)
    note(ax, 41, 13.5, "빈자리가 있으면 막는다", fs=9.5, color=RED)
    note(ax, 50, 4.5, f"자리 {K0}개 = Room + Free. 그림은 {K0 - 3}명이 안에 있는 때다.", fs=10)


@fig("tokengame", size=(8, 5.6))
def tokengame(ax):
    steps_ = [("① 마지막 빈자리에 한 명이 온다", K0 - 1, 1, 1, "Enter"), ("② 들어가서 자리가 다 찬다", K0, 0, 0, "Arrive"),
              ("③ 다음 학생은 거절된다", K0, 0, 1, "Refuse"), ("④ 한 건이 끝나 자리가 난다", K0 - 1, 1, 0, None)]
    for i, (t, r, f, c, hot) in enumerate(steps_):
        x, y = 2 + 51 * (i % 2), 41 - 32 * (i // 2)
        text(ax, x + 22, y + 23, t, fs=11, bold=True)
        net(ax, x, y, .46, r, f, c, hot, names=False)
    note(ax, 50, 2.5, "주황색 전이가 다음에 발화한다. ③과 ④ 사이에 Refuse 와 Serve 가 차례로 발화한다.", fs=10)


@fig("states", size=(8, 2.9))
def states(ax):
    p = dist(K0)
    text(ax, 50, 33, "안에 있는 학생 수", fs=12, bold=True)
    names = [0, 1, None, 4, 5, None, K0 - 1, K0]
    xs = [5, 19, 31, 43, 57, 69, 81, 95]
    prev = None
    for x, n in zip(xs, names):
        if n is None:
            s = text(ax, x, 18, "…", fs=15) and nf.Shape(x, 18, 5, 8)
        else:
            s = state(ax, x, 18, f"{n}명", f"{p[n]:.4f}", w=8.5, fc=RED_SOFT if n == K0 else INDIGO_SOFT, ec=RED if n == K0 else INDIGO)
        if prev:
            a, b = prev[1], n
            back = min(b, C) * MU if b is not None else min(a + 1, C) * MU
            both(ax, prev[0], s, f"{LAM}", f"{back:.0f}", rad=.4)
        prev = (s, n)
    note(ax, 50, 4, f"처리율은 네 명까지 3씩 커지고 그 뒤로 {CAP:.0f}에서 멈춘다 (1분당)", fs=10)


@fig("timeline", kind="plot", size=(8, 3.6))
def timeline(ax):
    rng, t, n, ts, ns, no = random.Random(TIMELINE), 0.0, 6, [0.0], [6], []
    while True:
        m = min(n, C) * MU
        t += rng.expovariate(LAM + m)
        if t > 60:
            break
        if rng.random() * (LAM + m) < LAM:
            if n == K0:
                no.append(t); continue
            n += 1
        else:
            n -= 1
        ts.append(t); ns.append(n)
    path(ax, ts, ns, 60, lw=1.4)
    ax.axhline(K0, color=RED, ls="--", lw=1.2); ax.axhline(C, color=GREEN, ls="--", lw=1.2)
    ax.plot(no, [K0 + 1.2] * len(no), "v", color=RED, ms=5)
    ax.text(60.6, K0, "자리 끝", color=RED, fontsize=9.5, va="center"); ax.text(60.6, C, "창구 수", color=GREEN, fontsize=9.5, va="center")
    ax.set_xlim(0, 60); ax.set_ylim(0, 29)
    print("timeline refused", len(no), no[:1], no[-1:])
    style(ax, "시간 (분)", "안에 있는 학생 수")


TIMELINE = 3


@fig("distribution", kind="plot", size=(8, 3.4))
def distribution(ax):
    p = dist(K0)
    ax.bar(range(K0 + 1), p, color=[GREEN] * (C + 1) + [INDIGO] * (K0 - C - 1) + [RED])
    ax.bar(0, 0, color=GREEN, label=f"대기실이 비어 있음 (합 {p[:C + 1].sum():.3f})")
    ax.bar(0, 0, color=INDIGO, label=f"대기실에 줄이 있음 (합 {p[C + 1:-1].sum():.3f})")
    ax.bar(0, 0, color=RED, label=f"자리가 다 참 ({p[-1]:.5f})")
    ax.annotate("이 막대가 거절 비율", (K0, p[-1] + .001), (K0 - .3, .035), ha="center", fontsize=10, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
    style(ax, "안에 있는 학생 수", "장기 확률"); ax.set_xticks(range(0, K0 + 1, 5)); ax.legend()


@fig("blocking", kind="plot", size=(8, 3.7))
def blocking(ax):
    ks = np.arange(4, 41)
    v = [dist(int(k))[-1] for k in ks]
    ax.plot(ks, v, "o-", color=INDIGO, ms=4, lw=1.4)
    ax.axhline(L.TARGET, color=RED, ls="--", lw=1.4); ax.text(4, L.TARGET * .82, "목표 1%", color=RED, fontsize=10, va="top")
    ax.plot(K0, dist(K0)[-1], "o", color=GREEN, ms=9)
    ax.annotate(f"{K0}자리: {dist(K0)[-1]:.5f}", (K0, dist(K0)[-1]), (K0 + 3.5, .03), fontsize=10.5, color=GREEN, arrowprops=dict(arrowstyle="->", color=GREEN))
    ax.set_yscale("log"); ax.set_ylim(.0012, .5); ax.set_yticks([.002, .005, .01, .02, .05, .1, .2], ["0.2%", "0.5%", "1%", "2%", "5%", "10%", "20%"]); ax.minorticks_off()
    style(ax, "자리 수 (처리 중 4 포함)", "거절 비율 (로그 눈금)")


@fig("check", kind="plot", size=(8, 3.4))
def check(ax):
    ks = [6, 8, 10, 12, 16, 20, 25]
    sims = [[L.simulate(k, 50_000, random.Random(100 * k + s))[0] for s in range(12)] for k in ks]
    ax.axhline(1, color=INDIGO, lw=2, label="닫힌 식")
    ax.plot([k for k, v in zip(ks, sims) for _ in v], [x / L.closed(k)[-1] for k, v in zip(ks, sims) for x in v], "o", color=GREEN, ms=5,
            alpha=.5, label="학생 5만 명씩 흉내 낸 기록 (12번)")
    ax.plot(ks, [L.steady(k)[-1] / L.closed(k)[-1] for k in ks], "x", color=RED, ms=9, mew=2, label="연립방정식")
    ax.set_ylim(.6, 1.55); ax.set_xticks(ks, [f"{k}자리\n{L.closed(k)[-1]:.3f}" for k in ks])
    print("check K0", min(sims[-1]), max(sims[-1]), np.mean(sims[-1]))
    style(ax, "자리 수와 닫힌 식의 거절 비율", "거절 비율 ÷ 닫힌 식의 값"); ax.legend(ncol=3, loc="upper left")


@fig("tradeoff", kind="plot", size=(8, 3.8))
def tradeoff(ax):
    for up, col in ((1.0, INDIGO), (1.05, "#d98a00"), (1.1, RED)):
        ks = np.arange(8, 72)
        ax.plot([wait(int(k), LAM * up) for k in ks], [100 * dist(int(k), LAM * up)[-1] for k in ks], color=col, lw=2, label=f"도착 {up:.0%}")
        k = L.smallest(LAM * up)
        ax.plot(wait(k, LAM * up), 100 * dist(k, LAM * up)[-1], "o", color=col, ms=7)
        ax.annotate(f"{k}자리", (wait(k, LAM * up), 100 * dist(k, LAM * up)[-1]), (-20 if up == 1 else 0, -17), textcoords="offset points", ha="center", fontsize=10.5, color=col)
    ax.axhline(1, color=MUTED, ls="--", lw=1.2); ax.text(104, .55, "목표 1%", color=MUTED, fontsize=10, ha="center")
    ax.axvline(L.WAIT_LIMIT, color=MUTED, ls=":", lw=1.4); ax.text(L.WAIT_LIMIT + 2, 9.3, "평균 대기 1분", color=MUTED, fontsize=10)
    ax.set_ylim(0, 10); ax.set_xlim(0, 150)
    style(ax, "받아들인 학생의 평균 대기 (초)", "거절 비율 (%)"); ax.legend(loc="upper right")


@fig("margin", kind="plot", size=(8, 3.7))
def fig_margin(ax):
    ks = np.arange(12, 101)
    ax.plot(ks, [margin(int(k)) for k in ks], color=INDIGO, lw=2.2)
    ax.axhline(CAP, color=RED, ls="--", lw=1.3); ax.text(100, CAP + .12, "처리 능력 12", color=RED, fontsize=10, ha="right")
    ax.axhline(LAM, color=GREEN, ls="--", lw=1.3); ax.text(100, LAM - .32, "예상 도착 10.8", color=GREEN, fontsize=10, ha="right")
    for k, dy in ((K0, -1.2), (K1, -.95)):
        m = margin(k)
        ax.plot(k, m, "o", color=INK, ms=6)
        ax.plot([k, k + 6], [m, m + dy + .15], color=MUTED, lw=1)
        ax.text(k + 6.5, m + dy, f"{k}자리: {m:.2f} (+{m / LAM - 1:.1%})", fontsize=10.5)
    print("limit margin 100", margin(100), margin(200))
    ax.set_ylim(8.5, 12.8); style(ax, "자리 수", "목표를 지키는 가장 큰 도착률 (명/분)")


@fig("ceiling", kind="plot", size=(8, 3.7))
def ceiling(ax):
    r = np.linspace(8, 16, 81)
    for k, col in ((K0, INDIGO), (K1, GREEN), (200, "#d98a00")):
        ax.plot(r, [100 * dist(k, x)[-1] for x in r], color=col, lw=2, label=f"창구 4, {k}자리")
    ax.plot(r, [100 * dist(K0, x, 5)[-1] for x in r], color=RED, lw=2, ls="--", label=f"창구 5, {K0}자리")
    ax.axvline(CAP, color=MUTED, ls=":", lw=1.4); ax.text(CAP - .1, 21.5, "창구 4개의 처리 능력", color=MUTED, fontsize=10, ha="right")
    ax.axhline(1, color=MUTED, ls="--", lw=1); ax.set_xlim(8, 16); ax.set_ylim(0, 27)
    style(ax, "도착률 (명/분)", "거절 비율 (%)"); ax.legend(loc="upper left")


@fig("retry", panels=("plot", "plot"), size=(8.6, 3.8))
def fig_retry(axes):
    ups = np.linspace(.9, 1.2, 7)
    rows = [retry(LAM * u) for u in ups]
    axes[0].plot(ups * 100, [100 * dist(K0, LAM * u)[-1] for u in ups], color=INDIGO, lw=2, label="다시 누르지 않음")
    axes[0].plot(ups * 100, [100 * x[1] for x in rows], color=RED, lw=2, label="열에 아홉이 다시 누름")
    axes[1].plot(ups * 100, [100 * dist(K0, LAM * u)[-1] for u in ups], color=INDIGO, lw=2)
    axes[1].plot(ups * 100, [100 * x[2] for x in rows], color=RED, lw=2)
    style(axes[0], "도착 (예상의 %)", "%", "시도 가운데 거절된 비율"); style(axes[1], "도착 (예상의 %)", "%", "끝내 신청 못 한 학생의 비율")
    axes[0].legend(loc="upper left"); axes[0].set_ylim(0, 55); axes[1].set_ylim(0, 10)
    for u in (1.0, 1.05, 1.1, 1.2):
        print("retry", u, "c4 K25", retry(LAM * u), "K35", retry(LAM * u, K1), "c5", retry(LAM * u, K0, 5))


@fig("burst", kind="plot", size=(8, 3.7))
def fig_burst(ax):
    for k, c, col in ((K0, 4, INDIGO), (K1, 4, GREEN), (K0, 5, RED)):
        t, p, lost = burst(k, c)
        print("burst", k, c, lost, p.max(), "at", t[p.argmax()], "after10", p[-1])
        ax.plot(t, 100 * p, color=col, lw=2, ls="--" if c == 5 else "-", label=f"창구 {c}, {k}자리: 거절 {lost:.0f}명")
    ax.axvspan(0, 3, color=AMBER_SOFT, zorder=0); ax.text(1.5, 74, "1분에 30명", ha="center", fontsize=10)
    ax.axhline(1, color=MUTED, ls="--", lw=1); ax.set_xlim(0, 15); ax.set_ylim(0, 80)
    style(ax, "10시부터 지난 시간 (분)", "그 순간에 온 학생이 거절될 확률 (%)"); ax.legend()


@fig("options", size=(8, 3.9))
def options(ax):
    rows = []
    for k, c in ((K0, 4), (K1, 4), (K0, 5)):
        m = margin(k, c)
        rows.append([f"{100 * dist(k, LAM, c)[-1]:.2f}%", f"{wait(k, LAM, c):.0f}초", f"+{m / LAM - 1:.1%}", f"{100 * dist(k, LAM * 1.2, c)[-1]:.1f}%",
                     f"{burst(k, c)[2]:.0f}명"])
    text(ax, 50, 45, "세 대안을 같은 잣대로", fs=13, bold=True)
    grid(ax, 22, 34.5, rows, cell=15, cell_h=8, fs=12, cols=["거절 비율", "평균 대기", "도착의 여유", "도착 20% 증가", "10시 몰림"],
         rows=[f"창구 {c}, {k}자리" for k, c in ((K0, 4), (K1, 4), (K0, 5))],
         colors=lambda i, j, v: GREEN_SOFT if i == 2 and j != 4 else (AMBER_SOFT if (i, j) == (0, 2) else (RED_SOFT if j == 4 or (j == 3 and i < 2) else None)))
    note(ax, 50, 4.8, "몰림 열은 처음 3분에 1분당 30명이 올 때 15분 동안 거절되는 학생 수의 기댓값이다.", fs=10)


run(__file__)
