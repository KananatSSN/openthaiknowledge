"""ข้อ 8 — cos²x = 1 − sin²x = sin x, so the value is sin x + sin²x = 1.

``check`` finds x by bisection; c is the right side of the equation."""
from math import cos, pi, sin, sqrt

PARAMS = {'c': 1}
ANSWER = 1
VARIANTS = [{'c': 3 / 4}]


def solve(c=1):
    s = (-1 + sqrt(1 + 4 * c)) / 2
    return (1 - s * s) * (2 - s * s)


def check(c=1):
    lo, hi = 0.0, pi / 2
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if sin(x) + sin(x) ** 2 < c else (lo, x)
    return round(cos(lo) ** 2 + cos(lo) ** 4, 9)
