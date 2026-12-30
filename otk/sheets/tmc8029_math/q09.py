"""ข้อ 9 — With the price p the costs are p/1.4 and 0.6p, so the ratio is 1/(1.4 · 0.6) = 25/21.

``check`` finds the costs from a price; g is the 40 per cent."""
from fractions import Fraction

PARAMS = {'g': 40}
ANSWER = Fraction(25, 21)
VARIANTS = [{'g': 50}]


def solve(g=40):
    return Fraction(10000, (100 + g) * (100 - g))


def check(g=40):
    price = (100 + g) * 100
    first = next(c for c in range(1, price) if 100 * c + g * c == 100 * price)
    second = next(c for c in range(1, price) if 100 * (price - c) == g * price)
    return Fraction(first, second)

