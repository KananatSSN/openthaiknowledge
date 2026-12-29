"""ข้อ 10 — With y = x²: (y + 1)²(y − 2) = 0, so x = ±√2 or ±i: 0, 0, 2 and 4 members.

``check`` finds the values of y among whole numbers and takes their square roots."""
from math import isqrt

PARAMS = {'c': -2}                              # x⁶ − 3x² + c
ANSWER = '3'
VARIANTS = [{'c': 2}]


def solve(c=-2):
    return {-2: '3', 2: '2, 3'}[c]              # for +2: (y − 1)²(y + 2), x = ±1 or ±√2·i


def check(c=-2):
    Y = [y for y in range(-9, 10) if y ** 3 - 3 * y + c == 0]
    fold = sum(2 if 3 * y * y - 3 == 0 else 1 for y in Y)
    if fold != 3 or 0 in Y:
        return None
    whole = sum(2 for y in Y if y > 0 and isqrt(y) ** 2 == y)   # √ of a whole number is whole or irrational
    n = (whole, whole, sum(2 for y in Y if y > 0), 2 * len(Y))
    return ', '.join(str(i) for i, (a, b) in enumerate(zip(n, (1, 2, 2, 6)), 1) if a == b) or 'ไม่มี'
