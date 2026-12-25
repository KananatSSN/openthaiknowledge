"""ข้อ 8 — 2(0.2·0.15 + 0.2·0.15) + 0.15² = 0.1425.

The paper does not say that the two months are independent; the key takes it so. ``total`` is the 4. ``check`` draws from 20 equal cards."""
from fractions import Fraction

PARAMS = {'total': 4}
ANSWER = Fraction(57, 400)
VARIANTS = [{'total': 0}, {'total': 7}, {'total': 12}]


def solve(total):
    p = [Fraction(k, 100) for k in (20, 20, 15, 15, 15, 10, 5)]
    return sum(p[k] * p[total - k] for k in range(7) if 0 <= total - k <= 6)


def check(total):
    cards = [0] * 4 + [1] * 4 + [2] * 3 + [3] * 3 + [4] * 3 + [5] * 2 + [6]
    return Fraction(sum(a + b == total for a in cards for b in cards), 400)
