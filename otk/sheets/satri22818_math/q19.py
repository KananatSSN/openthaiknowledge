"""ข้อ 19 — cost : price = 3 : 5 makes each 27-baht keyring sell for 45: 18 profit each, 900 for 50.

The answer is the profit. ``check`` tries sale prices."""

from fractions import Fraction

PARAMS = {'cost': 27, 'n': 50, 'r': (3, 5)}
ANSWER = 900
VARIANTS = [{'n': 80}, {'r': (3, 4)}, {'cost': 30, 'r': (2, 3)}]


def solve(cost=27, n=50, r=(3, 5)):
    v = Fraction(cost * (r[1] - r[0]), r[0]) * n
    return int(v) if v.denominator == 1 else float(v)


def check(cost=27, n=50, r=(3, 5)):
    price = next(p for p in range(cost, 10 * cost) if cost * r[1] == p * r[0])
    return (price - cost) * n
