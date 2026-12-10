"""ข้อ 12 — a 25% loss on 230000 is 57500 baht (option 2).

The answer is the loss. The item asks for the way to compute it; the answer records its value. ``check`` subtracts the sale price."""

from fractions import Fraction

PARAMS = {'cost': 230000, 'loss': 25}
ANSWER = 57500
VARIANTS = [{'loss': 20}, {'cost': 120000}, {'cost': 8000, 'loss': 15}]
TOL = 1e-9


def solve(cost=230000, loss=25):
    v = Fraction(cost * loss, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(cost=230000, loss=25):
    return cost - cost * (100 - loss) / 100
