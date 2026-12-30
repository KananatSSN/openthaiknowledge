"""ข้อ 12 — w changes by the factor 1.2²/((2/3) · 1.25) = 1.728, an increase of 72.8%.

``check`` uses numbers; up is the increase of x in per cent."""
from fractions import Fraction

PARAMS = {'up': 20}
ANSWER = Fraction(364, 5)
VARIANTS = [{'up': 50}]


def solve(up=20):
    return (Fraction(100 + up, 100) ** 2 / (Fraction(2, 3) * Fraction(5, 4)) - 1) * 100


def check(up=20):
    before = Fraction(100 ** 2, 30 * 40)
    after = Fraction((100 + up) ** 2, 20 * 50)
    return (after - before) / before * 100

