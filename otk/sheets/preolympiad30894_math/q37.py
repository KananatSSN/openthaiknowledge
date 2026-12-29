"""ข้อ 37 — 6 : 10 : 14 is 3 : 5 : 7 doubled.

The answer is the option in the ratio ``ratio``. ``check`` cross-multiplies."""
import math

PARAMS = {'ratio': (3, 5, 7)}
ANSWER = 'ก'
VARIANTS = [{'ratio': (7, 5, 3)}, {'ratio': (9, 21, 15)}, {'ratio': (10, 14, 6)}]
OPTIONS = {'ก': (6, 10, 14), 'ข': (3, 7, 5), 'ค': (7, 5, 3), 'ง': (5, 7, 3)}


def solve(ratio=(3, 5, 7)):
    def lowest(t):
        g = math.gcd(*t)
        return tuple(v // g for v in t)

    return next(k for k, t in OPTIONS.items() if lowest(t) == lowest(ratio))


def check(ratio=(3, 5, 7)):
    a, b, c = ratio
    return next(k for k, (p, q, r) in OPTIONS.items() if a * q == b * p and b * r == c * q)
