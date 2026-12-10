"""ข้อ 19 — 5 tables seat 50, so 120 guests need 12 tables (option 3).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 50, 'c1': 5, 'q2': 120}
ANSWER = 12
VARIANTS = [{'q2': 150}, {'q1': 40}, {'q1': 30, 'c1': 3, 'q2': 90}]


def solve(q1=50, c1=5, q2=120):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=50, c1=5, q2=120):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
