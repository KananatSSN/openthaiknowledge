"""ข้อ 11 — (x − 1)²/10 − (y + 2)²/6 = 1, F(5, −2); directrix x = 1 gives (y + 2)² = 16(x − 5), constant 84.

``check`` takes a point of the parabola at equal distances."""
from math import hypot, sqrt

PARAMS = {'k': 94}
ANSWER = 84
VARIANTS = [{'k': 49}]


def solve(k=94):
    s = k + 6 - 40
    c = sqrt(s / 6 + s / 10)
    return 4 + 4 * c * (1 + c)


def check(k=94):
    a, b = sqrt((k - 34) / 6), sqrt((k - 34) / 10)
    fx = 1 + hypot(a, b)                        # the vertex; the focus is as far beyond it as x = 1 is before
    gx, x = 2 * fx - 1, fx + 3
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if hypot(x - gx, m) < x - 1 else (lo, m)
    y = lo - 2
    return 4 * (fx - 1) * x - y * y - 4 * y
