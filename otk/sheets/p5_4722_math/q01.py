"""ข้อ 1 — 15 bottles cost 75 baht, so 9 cost (75/15) × 9 = 45 baht (option 2). The answer is the value of that expression.

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 15, 'c1': 75, 'q2': 9}
ANSWER = 45
VARIANTS = [{'q2': 12}, {'c1': 90}, {'q1': 8, 'c1': 56, 'q2': 5}]


def solve(q1=15, c1=75, q2=9):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=15, c1=75, q2=9):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
