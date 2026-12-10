"""ข้อ 18 — 10 km take 2 hours, so 15 km take 3 hours (option 4).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 10, 'c1': 2, 'q2': 15}
ANSWER = 3
VARIANTS = [{'q2': 25}, {'c1': 3}, {'q1': 8, 'c1': 2, 'q2': 20}]


def solve(q1=10, c1=2, q2=15):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=10, c1=2, q2=15):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
