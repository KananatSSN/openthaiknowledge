"""ข้อ 4 — 800 km on 20 litres, so 11 litres go 800/20 × 11 = 440 km (option 1). The answer is the value of that expression.

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 20, 'c1': 800, 'q2': 11}
ANSWER = 440
VARIANTS = [{'q2': 15}, {'c1': 640}, {'q1': 8, 'c1': 96, 'q2': 5}]


def solve(q1=20, c1=800, q2=11):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=20, c1=800, q2=11):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
