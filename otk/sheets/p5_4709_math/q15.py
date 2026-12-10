"""ข้อ 15 — 12 baskets cost 180 baht, so 90 baht buys 6 (option 1).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 180, 'c1': 12, 'q2': 90}
ANSWER = 6
VARIANTS = [{'q2': 150}, {'c1': 10}, {'q1': 120, 'c1': 8, 'q2': 75}]


def solve(q1=180, c1=12, q2=90):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=180, c1=12, q2=90):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
