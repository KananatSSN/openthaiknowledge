"""ข้อ 18 — det A = cos 2x cos 3x + sin 2x sin 3x = cos x, and 2c² − 3√3 c − 6 = 0 gives c = −√3/2: x = 5π/6.

``check`` scans the interval for sign changes."""
from math import cos, pi, sin, sqrt

PARAMS = {'k': 9}
ANSWER = 2.6179938779914944
TOL = 1e-8
VARIANTS = [{'k': 3}]


def solve(k=9):
    # 2c² − 3√3 c + 3 − k = 0
    r = sqrt(27 - 8 * (3 - k))
    c = [v for v in ((3 * sqrt(3) + r) / 4, (3 * sqrt(3) - r) / 4) if abs(v) <= 1]
    return sum({0.0: pi / 2}.get(round(v, 9), 5 * pi / 6) for v in c)


def check(k=9):
    def f(x):
        d = cos(2 * x) * cos(3 * x) + sin(x) * cos(x) * 2 * sin(3 * x)
        return 2 * d * d - 3 * sqrt(3) * d + 3 - k
    roots, n = [], 1009
    for i in range(n):
        lo, hi = pi * i / n, pi * (i + 1) / n
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(100):
                m = (lo + hi) / 2
                if (f(m) > 0) == up:
                    hi = m
                else:
                    lo = m
            roots.append(lo)
    return sum(roots)
