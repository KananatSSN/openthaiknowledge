"""ข้อ 5 — f(x) = ax² + 1 on P = {−1, −1/2, 0, 1/2, 1}: the oscillation of ax² is 3a/4 on the outer pieces and a/4 on the inner ones, each of
width 1/2, so U − L = a; U − L = D (D = 1) gives a = 1.

The answer is a. ``check`` finds sup and inf of f on each piece by dense sampling for a = 1 and scales (U − L is linear in a).
"""

PARAMS = {"D": 1.0}
ANSWER = 1.0
VARIANTS = [{"D": 2.0}, {"D": 0.5}, {"D": 3.75}]
TOL = 1e-9


def solve(D=1.0):
    return D


def check(D=1.0):
    P = [-1.0, -0.5, 0.0, 0.5, 1.0]
    gap = 0.0
    for lo, hi in zip(P, P[1:]):
        vals = [(lo + (hi - lo) * i / 1000) ** 2 + 1 for i in range(1001)]
        gap += (max(vals) - min(vals)) * (hi - lo)
    return D / gap
