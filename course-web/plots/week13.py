"""13회차 그림 — 새벽 공항의 보안 검색대."""
import random
import statistics

from scipy.linalg import expm

from srnfig import *

L = lab(13)
MEAN, K = L.L, L.ROOM
F = np.arange(K + 1.0)
Q = np.zeros((K + 1, K + 1))
for i in range(K):
    Q[i, i + 1] = L.ARRIVE; Q[i + 1, i] = L.CHECK * min(i + 1, L.LANES)
np.fill_diagonal(Q, -Q.sum(1))

# 하루 기록(1분 격자)의 평균과 공분산을 시뮬레이션 없이 구한다
STEP, G = expm(Q), L.DAY + 1
prob = [np.eye(K + 1)[L.START]]
back = [F]
for _ in range(G - 1):
    prob.append(prob[-1] @ STEP); back.append(STEP @ back[-1])
prob, back = np.array(prob), np.array(back)
CURVE = prob @ F
COV = np.zeros((G, G))
for i in range(G):
    COV[i, i:] = COV[i:, i] = back[:G - i] @ (prob[i] * F) - CURVE[i] * CURVE[i:]


def window(a, b=L.DAY):
    """a 분에서 b 분까지의 하루 평균이 갖는 편향과 표준편차."""
    w = np.ones(b - a + 1); w[0] = w[-1] = .5; w /= w.sum()
    return w @ CURVE[a:b + 1] - MEAN, math.sqrt(w @ COV[a:b + 1, a:b + 1] @ w)


def cover(a, b, days):
    bias, sd = window(a, b)
    r, phi = bias / (sd / math.sqrt(days)), lambda x: .5 * (1 + math.erf(x / math.sqrt(2)))
    return phi(1.96 - r) - phi(-1.96 - r)


def trace(rng, minutes):
    n, t, ts, ns = L.START, 0.0, [0.0], [L.START]
    while True:
        up = L.ARRIVE if n < K else 0; tot = up + L.CHECK * min(n, L.LANES)
        t += rng.expovariate(tot)
        if t >= minutes:
            return ts, ns
        n += 1 if rng.random() * tot < up else -1
        ts.append(t); ns.append(n)


@fig("scene", size=(8.4, 4.3))
def scene(ax):
    ax.plot([50, 50], [3, 48], color=LINE, lw=1.4)
    for ox, clock, title, n in ((0, "04:00", "문을 여는 순간", 0), (50, "06:00", "두 시간 뒤", 9)):
        text(ax, ox + 25, 46, title, fs=12.5, bold=True)
        box(ax, ox + 8, 40, 11, 5.6, clock, fc=INK, ec=INK, tc=AMBER_SOFT, fs=11, bold=True)
        for j, y in enumerate((29, 11)):
            ax.add_patch(Rectangle((ox + 36, y - 2), 11, 3, facecolor=GRAY_SOFT, edgecolor=MUTED, lw=1.3, zorder=2))
            for x in (ox + 38, ox + 45):
                ax.plot([x, x], [y + 1, y + 9.5], color=INDIGO, lw=2.6, zorder=2)
            ax.plot([ox + 37.8, ox + 45.2], [y + 9.5, y + 9.5], color=INDIGO, lw=2.6, zorder=2)
            text(ax, ox + 41.5, y - 4.4, f"검색대 {j + 1}", fs=9.5)
            if n:
                person(ax, ox + 41.5, y + 1, s=7, color=AMBER)
        for k in range(max(n - 2, 0)):
            person(ax, ox + 30 - 6.4 * (k % 4), (23 if k < 4 else 13), s=7, color=INDIGO)
        if not n:
            text(ax, 18, 20, "아무도 없다", fs=11, color=MUTED)
    text(ax, 18, 6, "평균 인원 기록은 여기서 시작", fs=10, color=RED)
    text(ax, 68, 6, "알고 싶은 것은 이때의 평균", fs=10, color=GREEN)


@fig("net", size=(8, 4.0))
def net(ax):
    free, hall = place(ax, 14, 25, "Free", str(K), side="left"), place(ax, 60, 25, "Hall", side="above")
    arr, chk = timed(ax, 37, 37, "Arrive"), timed(ax, 37, 13, "Check", side="below")
    lane = place(ax, 84, 13, "Lane", L.LANES)
    arc(ax, free, arr); arc(ax, arr, hall); arc(ax, hall, chk); arc(ax, chk, free)
    arc(ax, lane, chk, rad=.15); arc(ax, chk, lane, rad=.15)
    note(ax, 37, 46.5, f"1분에 {L.ARRIVE}명", fs=10); note(ax, 37, 3, "검색대 하나가 1분에 한 명", fs=10)
    note(ax, 82, 34, "Hall 의 토큰 수 = 구역에 있는 사람 수\n이것의 평균이 오늘의 지표", fs=10, color=INDIGO)
    note(ax, 84, 22.5, "열린 검색대 둘", fs=10, color=GREEN)


@fig("states", size=(8.4, 2.9))
def states(ax):
    names, xs = ["0명", "1명", "2명", "3명", "…", f"{K}명"], [9, 26, 43, 60, 75.5, 91]
    st = [state(ax, x, 17, n, f"π = {L.pi[int(n[:-1])]:.4f}" if n != "…" else "", w=10 if n != "…" else 7, h=8,
                fc=AMBER_SOFT if i == 0 else INDIGO_SOFT, ec=AMBER if i == 0 else INDIGO) for i, (n, x) in enumerate(zip(names, xs))]
    for i in range(5):
        both(ax, st[i], st[i + 1], str(L.ARRIVE), str(min(i + 1, L.LANES)), rad=.35)
    note(ax, 12, 28.5, "새벽의 출발점", fs=10, color="#a86a00"); note(ax, 68, 28.5, "둘부터는 두 검색대가 모두 일한다", fs=10)


@fig("paths", kind="plot", size=(8.4, 3.7))
def paths(ax):
    rng = random.Random(6)
    for i, c in enumerate((INDIGO, RED, GREEN)):
        ts, ns = trace(rng, L.DAY)
        path(ax, ts, ns, L.DAY, color=c, lw=1.1, label=f"{i + 1}일째")
    ax.plot(range(G), CURVE, color=INK, lw=2.6, label="모든 날의 기댓값"); ax.axhline(MEAN, color=MUTED, ls="--", lw=1.3, label=f"정상상태 평균 {MEAN:.2f}")
    ax.set_xlabel("04:00 부터 지난 시간 (분)"); ax.set_ylabel("구역에 있는 사람 수"); ax.set_xlim(0, 240); ax.set_xticks(range(0, 241, 40)); ax.legend(ncol=2, fontsize=9.5); ax.set_ylim(0, None)


@fig("bias", kind="plot", size=(8.4, 3.7))
def bias(ax):
    t = np.arange(G)
    ax.fill_between(t, CURVE, MEAN, color=RED, alpha=.2, label="편향을 만드는 모자란 몫")
    ax.plot(t, CURVE, color=INDIGO, lw=2.4, label="시각 t 의 평균 인원")
    cum = np.concatenate([[0], np.cumsum((CURVE[1:] + CURVE[:-1]) / 2)])
    ax.plot(t[1:], cum[1:] / t[1:], color=RED, lw=2, ls="--", label="처음부터 t 까지의 평균")
    ax.axhline(MEAN, color=INK, lw=1.2); ax.text(238, MEAN + .1, f"정상상태 {MEAN:.2f}", ha="right", fontsize=10)
    ax.plot([120, 120], [cum[120] / 120, CURVE[120]], "o", color=INK, ms=5); ax.text(124, cum[120] / 120 - .38, f"{cum[120] / 120:.2f}", fontsize=10, color=RED); ax.text(124, CURVE[120] - .38, f"{CURVE[120]:.2f}", fontsize=10, color=INDIGO)
    ax.set_xlabel("04:00 부터 지난 시간 (분)"); ax.set_ylabel("사람 수"); ax.set_xlim(0, 240); ax.set_xticks(range(0, 241, 40)); ax.set_ylim(0, 6.9); ax.legend(loc="lower right")


@fig("windows", kind="plot", size=(8.4, 3.7))
def windows(ax):
    keys = list(L.result)
    for i, k in enumerate(keys):
        m, h, e = L.result[k]; ok = m - h <= MEAN <= m + h; c = INDIGO if ok else RED
        ax.plot([m - h, m + h], [-i, -i], color=c, lw=3); ax.plot(m, -i, "o", color=c, ms=7, label=f"{L.DAYS}일 기록의 평균과 95% 구간" if i == 1 else None)
        ax.plot(e, -i, "D", color=INK, ms=6, mfc=PAPER, zorder=5, label="기댓값" if i == 1 else None)
    ax.axvline(MEAN, color=GREEN, lw=1.8, label=f"정상상태 {MEAN:.2f}"); ax.axvline(L.LIMIT, color=MUTED, ls="--", lw=1.4, label=f"증설 기준 {L.LIMIT}")
    ax.set_yticks([-i for i in range(len(keys))], [f"{a}~{b}분" for a, b in keys]); ax.set_ylabel("평균에 쓴 구간"); ax.set_xlabel("구역의 평균 인원 (명)"); ax.set_ylim(-4.6, 1.9); ax.legend(ncol=2, loc="upper left", fontsize=9.5); ax.set_xlim(4.4, 7.4)


ACF_U = np.arange(0, 201, 2)
_two = expm(Q * 2); _v = [F]
for _ in ACF_U[1:]:
    _v.append(_two @ _v[-1])
ACF = np.array([(L.pi * (F - MEAN)) @ v for v in _v]) / L.var


@fig("correlation", panels=("plot", "plot"), size=(8.6, 3.5))
def correlation(axes):
    axes[0].plot(ACF_U, ACF, color=INDIGO, lw=2.2); axes[0].fill_between(ACF_U, ACF, color=INDIGO, alpha=.15)
    for u in (10, 60, 120):
        v = ACF[u // 2]; axes[0].plot(u, v, "o", color=RED); axes[0].text(u + 5, v + .03, f"{u}분: {v:.2f}", fontsize=10, color=RED)
    style(axes[0], "두 관측 사이의 간격 (분)", None, "인원 수의 자기상관"); axes[0].set_ylim(0, 1.05); axes[0].set_xlim(0, 200)
    x = L.long
    axes[1].scatter(x[:-1], x[1:], s=5, color=INDIGO, alpha=.35, linewidths=0)
    style(axes[1], "어느 10분의 평균 인원", None, "바로 다음 10분의 평균 인원"); axes[1].set_xlim(0, 41); axes[1].set_ylim(0, 41); axes[1].set_xticks(range(0, 41, 10)); axes[1].set_yticks(range(0, 41, 10))


@fig("batches", kind="plot", size=(8.4, 3.6))
def batches(ax):
    sizes, est = [10, 20, 40, 60, 100, 200, 300, 400, 600, 800, 1200], []
    for b in sizes:
        k = b // L.BIN; m = [statistics.fmean(L.long[i:i + k]) for i in range(0, len(L.long) - k + 1, k)]
        est.append(statistics.stdev(m) / math.sqrt(len(m)))
    ax.plot(sizes, est, "o-", color=INDIGO, lw=2, label="묶음 평균으로 잰 표준오차 (긴 기록 하나)")
    ax.axhline(math.sqrt(L.noise / L.T), color=GREEN, lw=1.8, label=f"이론값 {math.sqrt(L.noise / L.T):.3f}")
    ax.text(11, est[0] - .035, f"{est[0]:.3f}: 세 배 가까이 작다", fontsize=10, color=RED); ax.plot(10, est[0], "o", color=RED, ms=8, zorder=5)
    ax.set_xscale("log"); ax.set_xticks([10, 20, 60, 200, 600, 1200], ["10", "20", "60", "200", "600", "1200"]); ax.minorticks_off()
    ax.set_xlabel("묶음 하나의 길이 (분, 로그 눈금)"); ax.set_ylabel("표준오차 (명)"); ax.set_ylim(0, .5); ax.legend(loc="upper left")


@fig("tradeoff", panels=("plot", "plot", "plot"), size=(9, 3.4))
def tradeoff(axes):
    ws = np.arange(0, 201, 10); b, s = np.array([window(int(w)) for w in ws]).T
    for ax, days in zip(axes, (1, 150, 1000)):
        se = s / math.sqrt(days); r = np.hypot(b, se); k = int(r.argmin())
        ax.plot(ws, -b, color=RED, lw=1.8, label="편향의 크기"); ax.plot(ws, se, color=GREEN, lw=1.8, label="잡음"); ax.plot(ws, r, color=INK, lw=2.4, label="둘을 합친 오차")
        ax.plot(ws[k], r[k], "o", color=AMBER, ms=9, mec=INK, zorder=5)
        style(ax, "버리는 시간 (분)", None, f"{days}일: {ws[k]}분이 가장 낫다"); ax.set_ylim(0, None); ax.set_xticks(range(0, 201, 50))
    axes[0].legend(fontsize=9, loc="center left", bbox_to_anchor=(0, .3)); axes[0].set_ylabel("오차 (명)")


@fig("coverage", kind="plot", size=(8.4, 3.6))
def coverage(ax):
    ds = np.unique(np.logspace(1, 3.3, 80).astype(int))
    for (a, b), c in (((0, 120), RED), ((0, 240), AMBER), ((60, 240), BLUE), ((120, 240), INDIGO)):
        ax.plot(ds, [cover(a, b, d) for d in ds], color=c, lw=2.2, label=f"{a}~{b}분")
    ax.axhline(.95, color=INK, ls="--", lw=1.2, label="약속한 95%"); ax.axvline(L.DAYS, color=MUTED, ls=":", lw=1.4); ax.text(L.DAYS * 1.04, .06, f"{L.DAYS}일", fontsize=10, color=MUTED)
    ax.set_xscale("log"); ax.set_xticks([10, 30, 100, 300, 1000, 2000], ["10", "30", "100", "300", "1000", "2000"]); ax.minorticks_off()
    ax.set_xlabel("평균 낸 날 수 (로그 눈금)"); ax.set_ylabel("구간이 정상상태 평균을 덮는 확률"); ax.set_ylim(0, 1.02); ax.set_xlim(10, 2000); ax.legend(fontsize=9.5, loc="lower left")


run(__file__)
