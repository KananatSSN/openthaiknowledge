"""ข้อ 19 — 6 eggs for 30 baht, so 240 baht buys 48 eggs (option 2).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 30, 'c1': 6, 'q2': 240}
ANSWER = 48
VARIANTS = [{'q2': 150}, {'c1': 10}, {'q1': 25, 'c1': 4, 'q2': 200}]


def solve(q1=30, c1=6, q2=240):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=30, c1=6, q2=240):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
