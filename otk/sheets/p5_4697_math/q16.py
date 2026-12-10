"""ข้อ 16 — 3 bags cost 100 baht, so 9 cost 300 baht (option 1).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 3, 'c1': 100, 'q2': 9}
ANSWER = 300
VARIANTS = [{'q2': 12}, {'c1': 120}, {'q1': 4, 'c1': 150, 'q2': 10}]


def solve(q1=3, c1=100, q2=9):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=3, c1=100, q2=9):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
