"""ข้อ 30 — y = −tx² + (2 + 2t)x has the area (2 + 2t)³/(6t²), least for t = 2: y = −2x² + 6x.

``p`` and ``q`` are the point (2, 4). The answer is the two coefficients. ``check`` adds the area numerically and narrows t."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 4}
ANSWER = (-2, 6)
TOL = 1e-4
VARIANTS = [{'p': 1, 'q': 1}, {'p': 3, 'q': 2}, {'p': 2, 'q': 5}]


def solve(p, q):
    return Fraction(-2 * q, p * p), Fraction(3 * q, p)


def check(p, q):
    def area(t):
        b = q / p + p * t
        end = b / t
        return end / 6 * (0 + 4 * (b * end / 2 - t * end * end / 4) + (b * end - t * end * end))    # Simpson is exact here
    lo, hi = 1e-3, 100.0
    for _ in range(200):
        s, t = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (s, hi) if area(s) > area(t) else (lo, t)
    return -lo, q / p + p * lo
