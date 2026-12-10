"""ข้อ 2 — 13 buns cost 195 baht, so a dozen cost 195/13 × 12 = 180 baht (option 4). The answer is the value of that expression.

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 13, 'c1': 195, 'q2': 12}
ANSWER = 180
VARIANTS = [{'q2': 20}, {'c1': 260}, {'q1': 8, 'c1': 96, 'q2': 12}]


def solve(q1=13, c1=195, q2=12):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=13, c1=195, q2=12):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
