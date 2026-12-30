"""ข้อ 4 — 2.4666… = 222/90 = 37/15.

``check`` divides and compares; d is the digit 6."""
from math import gcd

PARAMS = {'d': 6}
ANSWER = 237
VARIANTS = [{'d': 1}]


def solve(d=6):
    x = 240 + d - 24
    return x + 90 // gcd(x, 90)


def check(d=6):
    x = next(x for x in range(1, 900) if abs(x / 90 - float('2.4' + str(d) * 16)) < 1e-12)
    y = next(y for y in range(1, 91) if x * y % 90 == 0)
    return x + y

