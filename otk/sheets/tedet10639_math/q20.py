"""ข้อ 20 — (10 · 5 − 3 · 4/2) · 8.

``check`` takes the front face as a polygon; d is the depth 8."""
from fractions import Fraction

PARAMS = {'d': 8}
ANSWER = 352
VARIANTS = [{'d': 11}]


def solve(d=8):
    return (50 - 6) * d


def check(d=8):
    foot = Fraction(9, 5)                        # the notch: legs 3 and 4 on the base 5
    p = [(0, 0), (10, 0), (10, 5), (8, 5), (3 + foot, 5 - Fraction(12, 5)), (3, 5), (0, 5)]
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) / 2 * d

