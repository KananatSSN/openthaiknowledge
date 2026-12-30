"""ข้อ 117 — With y = 6 − (1 + √2)x/2 the area 6x − (1 + √2)x²/2 + x²/4 is largest at x = 12/(1 + 2√2) = (12/7)(2√2 − 1).

``check`` narrows the base by ternary search; p is the perimeter."""
from math import hypot, sqrt

PARAMS = {'p': 12}
ANSWER = 12 * (2 * 2 ** 0.5 - 1) / 7
VARIANTS = [{'p': 14}]
TOL = 1e-5


def solve(p=12):
    return p / (1 + 2 * sqrt(2))


def check(p=12):
    def area(x):
        y = (p - x - 2 * hypot(x / 2, x / 2)) / 2
        return x * y + x * (x / 2) / 2
    lo, hi = 0.0, p / (1 + sqrt(2))
    for _ in range(100):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if area(a) < area(b) else (lo, b)
    return lo
