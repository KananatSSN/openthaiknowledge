"""ข้อ 16 — 8 boxes cost 1,200 baht, so 15 cost 2,250 baht (option 4).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 8, 'c1': 1200, 'q2': 15}
ANSWER = 2250
VARIANTS = [{'q2': 12}, {'c1': 960}, {'q1': 6, 'c1': 840, 'q2': 11}]


def solve(q1=8, c1=1200, q2=15):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=8, c1=1200, q2=15):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
