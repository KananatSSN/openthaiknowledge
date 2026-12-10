"""ข้อ 16 — 228 ml fill 3 bottles, so 912 ml fill 12 (option 4).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 228, 'c1': 3, 'q2': 912}
ANSWER = 12
VARIANTS = [{'q2': 1140}, {'q1': 152, 'q2': 760}, {'q1': 250, 'c1': 2, 'q2': 1500}]


def solve(q1=228, c1=3, q2=912):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=228, c1=3, q2=912):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
