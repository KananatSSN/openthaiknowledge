"""ข้อ 19 — comics at 780 baht a dozen: 1,300 baht buys 20 (option 1).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 780, 'c1': 12, 'q2': 1300}
ANSWER = 20
VARIANTS = [{'q2': 1950}, {'q1': 600}, {'q1': 540, 'q2': 1080}]


def solve(q1=780, c1=12, q2=1300):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=780, c1=12, q2=1300):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
