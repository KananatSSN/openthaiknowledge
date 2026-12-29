"""ข้อ 23 — xy = 1 and x + y = −10, so x² − 4xy + y² = 100 − 6 = 94.

``check`` computes with p + q√6."""
from fractions import Fraction

PARAMS = {'a': 2, 'b': 3, 'k': 4}
ANSWER = 94
VARIANTS = [{'k': 1}, {'b': 5}]


def solve(a=2, b=3, k=4):
    s = Fraction(2 * (a + b), a - b)
    return float(s * s - 2 - k)


def check(a=2, b=3, k=4):
    # x = (a + b + 2√ab)/(a − b), and y has the other sign on the root
    p, q, d = Fraction(a + b, a - b), Fraction(2, a - b), a * b
    x2 = (p * p + q * q * d, 2 * p * q)
    y2 = (x2[0], -x2[1])
    xy = p * p - q * q * d
    assert x2[1] + y2[1] == 0
    return float(x2[0] + y2[0] - k * xy)
