"""ข้อ 5 — The least common multiple of 88 and 226. The answer is the option number.

``check`` looks for whole numbers of rounds of both."""
from math import gcd

PARAMS = {'o': [2, 44, 88, 4972, 9944]}
ANSWER = 5
VARIANTS = [{'o': [44, 88, 4972, 9944, 2]}]


def solve(o=[2, 44, 88, 4972, 9944]):
    return o.index(88 * 226 // gcd(88, 226)) + 1


def check(o=[2, 44, 88, 4972, 9944]):
    return next(k for k, d in enumerate(o, 1) if d % 88 == 0 and d % 226 == 0)

