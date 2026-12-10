"""ข้อ 13 — 5b − 4s = 27 and (s + b)/3 = 6 give s = 7, b = 11, so 2s − b = 3 (option 1).

The answer is 2s − b for 5b − 4s = k and (s + b)/3 = m. ``check`` tries pairs."""

from fractions import Fraction

PARAMS = {'k': 27, 'm': 6}
ANSWER = 3
VARIANTS = [{'k': 36}, {'m': 9, 'k': 18}, {'k': 0, 'm': 9}]


def solve(k=27, m=6):
    T = 3 * m
    s = Fraction(5 * T - k, 9)
    b = T - s
    v = 2 * s - b
    return int(v) if v.denominator == 1 else float(v)


def check(k=27, m=6):
    T = 3 * m
    for s in range(0, T + 1):
        b = T - s
        if 5 * b - 4 * s == k:
            return 2 * s - b
    return None
