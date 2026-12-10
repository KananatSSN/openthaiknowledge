"""ข้อ 15 — half a dozen soaps (6) cost 120 baht, so 36 cost 720 baht (option 3).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 6, 'c1': 120, 'q2': 36}
ANSWER = 720
VARIANTS = [{'q2': 30}, {'c1': 90}, {'q1': 12, 'c1': 150, 'q2': 40}]


def solve(q1=6, c1=120, q2=36):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=6, c1=120, q2=36):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
