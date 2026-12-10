"""ข้อ 2 — 30 tulips make 6 bunches, so 8 bunches need (30/6) × 8 = 40 (option 3). The answer is the value of that expression.

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 6, 'c1': 30, 'q2': 8}
ANSWER = 40
VARIANTS = [{'q2': 11}, {'c1': 42}, {'q1': 4, 'c1': 28, 'q2': 9}]


def solve(q1=6, c1=30, q2=8):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=6, c1=30, q2=8):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
