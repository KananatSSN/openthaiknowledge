"""ข้อ 3 — both sides of (1) are twice the larger of |x| and |y|; (2) says min(x, y) ≤ x ≤ max(x, y). Both are true.

``k`` = 1 multiplies the right side of (1) and ``m`` is the 2 below in (2). ``check`` tests whole x and y."""
from fractions import Fraction

PARAMS = {'k': 1, 'm': 2}
ANSWER = (True, True)
VARIANTS = [{'k': 2}, {'m': 3}, {'k': 3, 'm': 1}]


def solve(k, m):
    return k == 1, m == 2


def check(k, m):
    R = [(x, y) for x in range(-9, 10) for y in range(-9, 10)]
    first = all(abs(abs(x) + abs(y)) + abs(abs(x) - abs(y)) == k * (abs(x + y) + abs(x - y)) for x, y in R)
    second = all(Fraction(x + y - abs(x - y), m) <= x <= Fraction(x + y + abs(x - y), m) for x, y in R)
    return first, second
