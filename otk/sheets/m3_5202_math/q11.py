"""ข้อ 11 — x + y = 84 and 3y − 2x = 27 (y the smaller) give y = 39, x = 45, a difference of 6 (option 4).

The answer is x − y for half-sum h and 3y − 2x = k. ``check`` tries pairs."""

from fractions import Fraction

PARAMS = {'h': 42, 'k': 27}
ANSWER = 6
VARIANTS = [{'k': 32}, {'h': 50, 'k': 25}, {'h': 30, 'k': 15}]


def solve(h=42, k=27):
    y = Fraction(2 * 2 * h + k, 5)
    x = 2 * h - y
    v = x - y
    return int(v) if v.denominator == 1 else float(v)


def check(h=42, k=27):
    for y in range(0, 4 * h):
        x = 2 * h - y
        if 3 * y - 2 * x == k and x >= y:
            return x - y
    return None
