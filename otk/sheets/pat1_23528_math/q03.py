"""ข้อ 3 — (x + y)² − (x − y)² = 4xy = 8, and 2⁸ = 256.

``check`` evaluates for several x; p is the product xy."""
from fractions import Fraction

PARAMS = {'p': 2}
ANSWER = 256
VARIANTS = [{'p': 3}]


def solve(p=2):
    return 2 ** (4 * p)


def check(p=2):
    values = set()
    for x in (Fraction(1), Fraction(-3), Fraction(5, 2)):
        y = p / x
        power = (x + y) ** 2 - (x - y) ** 2
        assert power.denominator == 1
        values.add(2 ** power.numerator)
    assert len(values) == 1
    return values.pop()
