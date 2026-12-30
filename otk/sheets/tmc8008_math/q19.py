"""ข้อ 19 — The numerator is 10 and the denominator 11: (9/10) · (11/10) = 0.99, so it falls by 1 %.

``check`` searches the fraction; g is the 10 per cent."""
from fractions import Fraction

PARAMS = {'g': 10}
ANSWER = -1
TOL = 1e-9
VARIANTS = [{'g': 20}]


def solve(g=10):
    return -g * g / 100


def check(g=10):
    p = Fraction(g, 100)
    found = [(n, d) for n in range(2, 200) for d in range(2, 200) if Fraction(n - 1, n) == 1 - p and Fraction(d, d - 1) == 1 + p]
    assert len(found) == 1
    n, d = found[0]
    return float((Fraction(n - 1, d - 1) / Fraction(n, d) - 1) * 100)

