"""ข้อ 11 — 57,300 m in 1,146 s is 50 m a second.

``check`` tries the speeds; t is the 1146."""
from fractions import Fraction

PARAMS = {'t': 1146}
ANSWER = 180
VARIANTS = [{'t': 955}]


def solve(t=1146):
    return Fraction(57300 * 3600, t * 1000)


def check(t=1146):
    return next(v for v in range(1, 1000) if abs(v * t / 3600 - 57 - 0.3) < 1e-9)

