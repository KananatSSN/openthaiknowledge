"""ข้อ 15 — 15 times 15 degrees. The answer is the option number.

``check`` turns the hand hour by hour; o lists the angles from the top."""
from fractions import Fraction

PARAMS = {'o': [30, 90, 180, 225, 270]}
ANSWER = 4
VARIANTS = [{'o': [90, 180, 225, 270, 30]}]


def solve(o=[30, 90, 180, 225, 270]):
    return o.index(Fraction(360 * 15, 24)) + 1


def check(o=[30, 90, 180, 225, 270]):
    at = 0
    for _ in range(15):
        at += 15
    return next(k for k, x in enumerate(o, 1) if x == at)

