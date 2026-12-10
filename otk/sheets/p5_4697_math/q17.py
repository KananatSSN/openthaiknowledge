"""ข้อ 17 — 4 boxes cost 60 baht, so 10 cost 150 baht (option 2).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 4, 'c1': 60, 'q2': 10}
ANSWER = 150
VARIANTS = [{'q2': 14}, {'c1': 72}, {'q1': 5, 'c1': 85, 'q2': 8}]


def solve(q1=4, c1=60, q2=10):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=4, c1=60, q2=10):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
