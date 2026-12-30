"""ข้อ 25 — x(x + 1)(x + 2)(x + 3) + 1 = (x² + 3x + 1)², so each x gives two numbers y, all different: 4026.

``check`` takes whole square roots; N is the 2013."""
from math import isqrt

PARAMS = {'N': 2013}
ANSWER = 4026
VARIANTS = [{'N': 100}]


def solve(N=2013):
    return 2 * N


def check(N=2013):
    ys = set()
    for x in range(1, N + 1):
        v = x * (x + 1) * (x + 2) * (x + 3) + 1
        r = isqrt(v)
        if r * r == v:
            ys |= {r, -r}
    return len(ys)
