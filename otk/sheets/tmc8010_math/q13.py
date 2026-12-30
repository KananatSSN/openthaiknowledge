"""ข้อ 13 — 1/(4x⁴) = x⁴/9 at the minimum, so x² = √6/2, y² = √6/3 and 4x² + 9y² = 2√6 + 3√6 = 5√6.

``check`` finds the minimum by ternary search; q is the 9 in both places."""
from math import sqrt

PARAMS = {'q': 9}
ANSWER = 5 * 6 ** 0.5
VARIANTS = [{'q': 4}]


def solve(q=9):
    # x² = √(√q/2)
    x2 = sqrt(sqrt(q) / 2)
    return 4 * x2 + q / x2


def check(q=9):
    def f(x):
        return 1 / (4 * x ** 4) + x ** 4 / q
    lo, hi = 0.3, 3.0
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if f(a) < f(b) else (a, hi)
    return round(4 * lo * lo + q / (lo * lo), 6)


TOL = 1e-5
