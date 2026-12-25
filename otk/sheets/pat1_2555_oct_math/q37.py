"""ข้อ 37 — f(1) = 2 and f′(1) = 0. fg = 2x + 3 gives g(1) = 5/2, and f g′ = 2 at 1 gives g′(1) = 1. g″ = 2: g = (x − 1)² + (x − 1) + 5/2,
least 5/2 − ¼ = 2.25.

fg = ``m``x + ``c`` and f has the maximum ``top``. ``check`` scans g after stepping from x = 1."""
from fractions import Fraction

PARAMS = {'m': 2, 'c': 3, 'top': 2}
ANSWER = Fraction(9, 4)
TOL = 1e-5
VARIANTS = [{'c': 5}, {'top': 1}, {'m': 6, 'c': -1}]


def solve(m, c, top):
    return Fraction(m + c, top) - Fraction(m, top) ** 2 / 4


def check(m, c, top):
    value, slope = (m + c) / top, m / top                 # the product rule at 1, where f′ = 0
    best, h = value, 1e-3
    for way in (1, -1):
        v, s = value, slope
        for _ in range(10000):
            v += way * h * (s + way * h)                  # exact for g″ = 2
            s += way * 2 * h
            best = min(best, v)
    return best
