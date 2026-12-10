"""ข้อ 18 — 12 bags make 5 cakes, so 30 cakes need 72 bags (option 1).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 5, 'c1': 12, 'q2': 30}
ANSWER = 72
VARIANTS = [{'q2': 20}, {'c1': 8}, {'q1': 4, 'c1': 6, 'q2': 18}]


def solve(q1=5, c1=12, q2=30):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=5, c1=12, q2=30):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
