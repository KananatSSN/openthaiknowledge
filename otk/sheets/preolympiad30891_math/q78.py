"""ข้อ 78 — Adding the equations gives xy = 7, so (−2)⁻² = 1/4.

x + xy = p, xy − x = q. ``check`` finds x and y first."""
from fractions import Fraction

PARAMS = {'p': 4, 'q': 10}
ANSWER = Fraction(1, 4)
VARIANTS = [{'q': 8}, {'p': 6, 'q': 16}, {'p': 10, 'q': 14}]


def solve(p=4, q=10):
    base = (p + q) // 2 - 9
    return Fraction(base) ** base


def check(p=4, q=10):
    x = Fraction(p - q, 2)
    y = p / x - 1
    e = x * y - 9
    value = Fraction(1)
    for _ in range(abs(int(e))):
        value *= e
    return value if e > 0 else 1 / value
