"""ข้อ 4 — 3 chefs make 180 cookies a day, so 540 a day need (3/180) × 540 = 9 chefs (option 1). The answer is the value of that expression.

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 180, 'c1': 3, 'q2': 540}
ANSWER = 9
VARIANTS = [{'q2': 720}, {'c1': 2, 'q2': 450}, {'q1': 150, 'c1': 4, 'q2': 600}]


def solve(q1=180, c1=3, q2=540):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=180, c1=3, q2=540):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
