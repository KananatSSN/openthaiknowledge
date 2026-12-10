"""ข้อ 17 — 120 pens cost 230 baht, so 15 cost 28.75 baht (option 2).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 120, 'c1': 230, 'q2': 15}
ANSWER = 28.75
VARIANTS = [{'q2': 30}, {'c1': 300}, {'q1': 80, 'c1': 150, 'q2': 12}]


def solve(q1=120, c1=230, q2=15):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=120, c1=230, q2=15):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
