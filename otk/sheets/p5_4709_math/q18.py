"""ข้อ 18 — 56 glasses cost 392 baht, so 1,568 baht buys 224 (option 3).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 392, 'c1': 56, 'q2': 1568}
ANSWER = 224
VARIANTS = [{'q2': 980}, {'c1': 49}, {'q1': 150, 'c1': 25, 'q2': 900}]


def solve(q1=392, c1=56, q2=1568):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=392, c1=56, q2=1568):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
