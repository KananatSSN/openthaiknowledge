"""ข้อ 7 — quarter 1 sells 150, quarter 2 180, quarter 3 150, so quarter 4 sells 120.

The answer is quarter 4's sales. ``check`` counts items."""

from fractions import Fraction

PARAMS = {'n': 600, 'q1': 25, 'up': 20}
ANSWER = 120
VARIANTS = [{'n': 800}, {'q1': 20}, {'up': 40}]


def solve(n=600, q1=25, up=20):
    a = Fraction(n * q1, 100)
    v = n - a - a * (100 + up) / 100 - a
    return int(v) if v.denominator == 1 else float(v)


def check(n=600, q1=25, up=20):
    a = n * q1 / 100
    b = a + a * up / 100
    v = n - (a + b + a)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
