"""ข้อ 22 — 5 fans cost 112,500 baht, so one costs 22,500 and 8 cost 180,000 baht.

The answer is the cost of q2 at the same rate. ``check`` finds the price of one fan by search and adds up q2 of them."""

from fractions import Fraction

PARAMS = {'q1': 5, 'c1': 112500, 'q2': 8}
ANSWER = 180000
VARIANTS = [{'q2': 6}, {'c1': 90000}, {'q1': 4, 'c1': 36000, 'q2': 9}]


def solve(q1=5, c1=112500, q2=8):
    v = Fraction(c1 * q2, q1)
    return int(v) if v.denominator == 1 else float(v)


def check(q1=5, c1=112500, q2=8):
    for one in range(1, c1 + 1):
        if one * q1 == c1:
            return sum(one for _ in range(q2))
    return None
