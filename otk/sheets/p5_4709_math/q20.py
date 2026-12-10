"""ข้อ 20 — petrol at 40 baht a litre: 1,000 baht buys 25 litres (option 4).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 40, 'c1': 1, 'q2': 1000}
ANSWER = 25
VARIANTS = [{'q2': 1400}, {'q1': 50}, {'q1': 32, 'q2': 800}]


def solve(q1=40, c1=1, q2=1000):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=40, c1=1, q2=1000):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
