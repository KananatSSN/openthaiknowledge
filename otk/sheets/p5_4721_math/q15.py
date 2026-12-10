"""ข้อ 15 — 6 laps make 750 m, so 9 laps make 1,125 m (option 4).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 6, 'c1': 750, 'q2': 9}
ANSWER = 1125
VARIANTS = [{'q2': 10}, {'c1': 840}, {'q1': 4, 'c1': 1000, 'q2': 7}]


def solve(q1=6, c1=750, q2=9):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=6, c1=750, q2=9):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
