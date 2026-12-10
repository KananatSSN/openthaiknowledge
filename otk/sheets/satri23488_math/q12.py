"""ข้อ 12 — after 25% and then 40% of the rest, 0.75 × 0.6 = 45% is left: 675 means 1500 baht.

The answer is the prize. ``check`` tries amounts."""

from fractions import Fraction

PARAMS = {'p1': 25, 'p2': 40, 'left': 675}
ANSWER = 1500
VARIANTS = [{'left': 900}, {'p1': 20, 'left': 720}, {'p2': 50, 'left': 750}]


def solve(p1=25, p2=40, left=675):
    v = Fraction(left * 10000, (100 - p1) * (100 - p2))
    return int(v) if v.denominator == 1 else float(v)


def check(p1=25, p2=40, left=675):
    for x in range(1, 10 ** 5):
        r = x - Fraction(x * p1, 100)
        r -= r * p2 / 100
        if r == left:
            return x
    return None
