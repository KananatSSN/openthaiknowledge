"""ข้อ 12 — 3x − y is largest on the boundary: −x² + 5x − 6 peaks at x = 5/2 with value 1/4.

The answer is the maximum. ``check`` scans x."""

from fractions import Fraction

PARAMS = {'q': (1, -2, 6), 'lin': (3, -1)}
ANSWER = 0.25
VARIANTS = [{'q': (1, 0, 0)}, {'lin': (4, -1)}, {'q': (2, -2, 1)}]
TOL = 1e-6


def solve(q=(1, -2, 6), lin=(3, -1)):
    a, b, c = q
    m, n = lin                                  # m x + n y, n < 0
    # m x + n(a x² + b x + c) peaks where m + n(2a x + b) = 0
    x = Fraction(-(m + n * b), 2 * n * a)
    v = m * x + n * (a * x * x + b * x + c)
    return float(v)


def check(q=(1, -2, 6), lin=(3, -1)):
    a, b, c = q
    m, n = lin
    return max(m * x + n * (a * x * x + b * x + c) for x in (i / 1000 for i in range(-20000, 20001)))
