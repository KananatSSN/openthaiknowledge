"""ข้อ 2 — the top is 1234(2345 + 3456) + 2(2345 + 3456), so the quotient is 1236.

The answer is the value. ``check`` divides exactly."""

from fractions import Fraction

PARAMS = {'k': 1234, 'p': 2345, 'q': 3456}
ANSWER = 1236
VARIANTS = [{'k': 100}, {'p': 1000}, {'q': 7}]


def solve(k=1234, p=2345, q=3456):
    return k + 2


def check(k=1234, p=2345, q=3456):
    v = Fraction(k * p + k * q + 2 * p + 2 * q, p + q)
    return int(v) if v.denominator == 1 else float(v)
