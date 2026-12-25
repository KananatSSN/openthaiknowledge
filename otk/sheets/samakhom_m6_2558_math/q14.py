"""ข้อ 14 — x ≥ 1 + |y|, and squaring gives (1 − x)(1 + |y|) ≥ 0: only (1, 0), one member.

``k`` is the 1 on the right. ``check`` tests a grid of fractions exactly."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 1
VARIANTS = [{'k': 2}, {'k': 0}, {'k': Fraction(3, 2)}]


def solve(k):
    return 1 if k == 1 else 0 if k > 1 else 'อนันต์'


def check(k):
    count = 0
    for i in range(-40, 41):
        for j in range(-40, 41):
            x, y = Fraction(i, 8), Fraction(j, 8)
            t, u = x - k - abs(y), x * x + y * y - 1
            count += t >= 0 and u >= 0 and t * t >= u
    return count if count < 2 else 'อนันต์'
