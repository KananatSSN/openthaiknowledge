"""ข้อ 25 — 2 sin(x + π/3) sin 4x = 2 needs both sines 1 or both −1; at x = π/6 and −5π/6 sin 4x is ±√3/2, so there is no root.

``check`` finds the greatest value of the left side over a period."""
from math import cos, pi, sin, sqrt

PARAMS = {'m': 4}                               # sin(mx)
ANSWER = '4'
VARIANTS = [{'m': 3}]


def solve(m=4):
    return '4' if all(abs(sin(m * x) - s) > 1e-9 for x, s in ((pi / 6, 1), (-5 * pi / 6, -1))) else '5'


def check(m=4):
    n = 60000
    top = max((sin(x) + sqrt(3) * cos(x)) * sin(m * x) for x in (2 * pi * k / n for k in range(n)))
    return '4' if top < 2 - 1e-6 else '5'
