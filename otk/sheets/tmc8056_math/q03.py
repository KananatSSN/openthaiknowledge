"""ข้อ 3 — (1 + x/100)(1 − y/100) = 1 gives 100(x − y) = xy, so 1/y − 1/x = 1/100.

``check`` finds y for several x; discount_first = True takes the discount from the cost first and then raises the price."""
from fractions import Fraction

PARAMS = {'discount_first': False}
ANSWER = 1 / 100
VARIANTS = [{'discount_first': True}]


def solve(discount_first=False):
    # first y % off and then x % up is the same product
    return -1 / 100 if discount_first else 1 / 100


def check(discount_first=False):
    values = set()
    for x in (10, 25, 50, 60, 80):
        # the other percentage that brings the price back to the cost
        y = 100 - Fraction(100 * 100, 100 + x) if not discount_first else Fraction(100 * 100, 100 - x) - 100
        values.add(1 / y - Fraction(1, x))
    assert len(values) == 1
    return float(values.pop())
