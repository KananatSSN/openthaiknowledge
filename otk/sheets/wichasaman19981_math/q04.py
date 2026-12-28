"""ข้อ 4 — (1800/x − 40)(x + 10) = 2000 gives x² + 15x − 450 = 0, x = 15; then 20·15·0.8 = 240 baht.

``check`` tries every whole price."""
import math
from fractions import Fraction

PARAMS = {'paid': 1800, 'given': 40, 'markup': 10, 'income': 2000, 'more': 20, 'off': 20}
ANSWER = 240
VARIANTS = [{'paid': 1200, 'given': 30, 'markup': 5, 'income': 750},
            {'paid': 1200, 'given': 50, 'markup': 8, 'income': 1000, 'off': 25},
            {'paid': 2000, 'given': 20, 'markup': 5, 'income': 1800, 'more': 30}]


def solve(paid=1800, given=40, markup=10, income=2000, more=20, off=20):
    b, c = income + given * markup - paid, -paid * markup      # given·x² + bx + c = 0
    x = (-b + math.sqrt(b * b - 4 * given * c)) / (2 * given)
    return more * x * (100 - off) / 100


def check(paid=1800, given=40, markup=10, income=2000, more=20, off=20):
    prices = [x for x in range(1, paid // given + 1) if (Fraction(paid, x) - given) * (x + markup) == income]
    assert len(prices) == 1
    return Fraction(more * prices[0] * (100 - off), 100)
