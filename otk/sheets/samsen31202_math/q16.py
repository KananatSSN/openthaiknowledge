"""ข้อ 16 — each skirt sells for 560 with cost : profit = 5 : 2, so 160 profit each, 480 in all.

The answer is the total profit. ``check`` tries cost prices."""

from fractions import Fraction

PARAMS = {'n': 3, 'total': 1680, 'r': (5, 2)}
ANSWER = 480
VARIANTS = [{'total': 2100}, {'r': (3, 1)}, {'n': 4, 'total': 2800}]


def solve(n=3, total=1680, r=(5, 2)):
    v = Fraction(total * r[1], sum(r))
    return int(v) if v.denominator == 1 else float(v)


def check(n=3, total=1680, r=(5, 2)):
    price = Fraction(total, n)
    for c in range(1, int(price)):
        if c * r[1] == (price - c) * r[0]:
            v = (price - c) * n
            return int(v) if v.denominator == 1 else float(v)
    return None
