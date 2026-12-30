"""17·18회차 교안에서 lab.py 와 Mercury 가 다루지 않는 수치를 따로 계산한다 (numpy, scipy).

    python plots/verify_capstones.py

17회차: 정비사가 비운 두 주, 네 대를 한꺼번에 세우는 폭풍. 18회차: 거절된 학생이 다시 누르는 경우, 10시 정각의 몰림.
"""
import numpy as np
from scipy.linalg import expm


def steady(Q):
    n = len(Q)
    return np.linalg.lstsq(np.vstack([Q.T, np.ones(n)]), np.r_[np.zeros(n), 1], rcond=None)[0]


def integral(Q, h):
    """∫₀ʰ e^{Qt} dt 와 e^{Qh} (확대 행렬의 지수)."""
    n = len(Q)
    E = expm(np.block([[Q, np.eye(n)], [np.zeros((n, 2 * n))]]) * h)
    return E[:n, n:], E[:n, :n]


# ---- 17회차: 상태는 멈춘 발전기 수 0..4
def plant(crews, storm=0.0):
    Q = np.zeros((5, 5))
    for k in range(5):
        if k < 4:
            Q[k, k + 1] += (4 - k) / 500
            Q[k, 4] += storm / 8760
        if k:
            Q[k, k - 1] += min(k, crews) / 50
        Q[k, k] -= Q[k].sum()
    return Q


short = np.array([300 * sum(f * max(n - 4 + k, 0) for n, f in ((1, 1 / 3), (2, 1 / 2), (3, 1 / 6))) for k in range(5)])
print("17회차 · 두 주 동안 한 명이 비울 때 늘어나는 부족 전력량 (kWh)")
for c in (1, 2):
    pi = steady(plant(c)); base = pi @ short
    M, E = integral(plant(c - 1), 336)
    during = pi @ M @ short - 336 * base
    after = pi @ E @ (integral(plant(c), 4000)[0] @ short) - 4000 * base
    print(f"  {c}명 → {c - 1}명: 비운 동안 {during:.0f} + 돌아온 뒤 {after:.0f} = {during + after:.0f}")
cost = lambda c, s: steady(plant(c, s)) @ short * 8760 * 0.3 + 6000 * c
print(f"17회차 · 폭풍 1년 1번, 2명: {steady(plant(2, 1)) @ short * 8760:.0f} kWh")
lo, hi = 1.0, 5.0
for _ in range(50):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if cost(2, mid) < cost(3, mid) else (lo, mid)
print(f"  2명과 3명의 총비용이 같아지는 폭풍 횟수: {lo:.2f}번")


# ---- 18회차
def retry(lam, room=25, workers=4, p=0.9, back=6.0, cap=60):
    """상태 (안의 학생 n, 다시 누를 학생 r). 거절되면 확률 p 로 r 에 더해지고, 저마다 1분에 back 번 다시 누른다."""
    idx = lambda n, r: n * (cap + 1) + r
    N = (room + 1) * (cap + 1)
    Q = np.zeros((N, N))
    for n in range(room + 1):
        for r in range(cap + 1):
            i = idx(n, r)
            if n < room:
                Q[i, idx(n + 1, r)] += lam
                if r:
                    Q[i, idx(n + 1, r - 1)] += r * back
            else:
                if r < cap:
                    Q[i, idx(n, r + 1)] += lam * p
                if r:
                    Q[i, idx(n, r - 1)] += r * back * (1 - p)
            if n:
                Q[i, idx(n - 1, r)] += min(n, workers) * 3
            Q[i, i] -= Q[i].sum()
    A = Q.T.copy(); A[-1] = 1
    b = np.zeros(N); b[-1] = 1
    pi = np.linalg.solve(A, b).reshape(room + 1, cap + 1)
    rs = np.arange(cap + 1)
    tries = lam + (pi * rs).sum() * back
    refused = lam * pi[room].sum() + (pi[room] * rs).sum() * back
    return refused / tries, refused * (1 - p) / lam


print("18회차 · 다시 누르기: 시도 가운데 거절, 끝내 못 한 학생")
for lam in (10.8, 10.8 * 1.2):
    a, b = retry(lam, cap=60 if lam < 11 else 110)
    print(f"  {lam:.2f}명/분: {a:.4f}, {b:.4f}")


def refused(room, workers, phases):
    pi, total = None, 0.0
    for lam, minutes in phases:
        Q = np.zeros((room + 1, room + 1))
        for n in range(room + 1):
            if n < room:
                Q[n, n + 1] = lam
            if n:
                Q[n, n - 1] = min(n, workers) * 3
            Q[n, n] = -Q[n].sum()
        pi = np.eye(room + 1)[0] if pi is None else pi
        M, E = integral(Q, minutes)
        total += lam * (pi @ M)[-1]
        pi = pi @ E
    return total


print("18회차 · 10시 정각부터 15분 동안 거절되는 평균 학생 수 (빈 서버에서 시작)")
for room, workers in ((25, 4), (35, 4), (25, 5)):
    print(f"  창구 {workers}, {room}자리: {refused(room, workers, [(30, 3), (10.8, 12)]):.1f}명")
print(f"  창구 5, 25자리, 90명이 6분에 걸쳐: {refused(25, 5, [(15, 6), (10.8, 9)]):.1f}명")
