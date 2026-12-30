"""ข้อ 9 — 25.92 km in 72 minutes.

``check`` takes the last piece from the whole road; t is the length of the road in metres."""
from fractions import Fraction

PARAMS = {'t': 29000}
ANSWER = 360
VARIANTS = [{'t': 30440}]


def solve(t=29000):
    piece = (t - 12600 - 10240) // 2
    return Fraction(12600 + piece + 10240, 72)


def check(t=29000):
    return next(v for v in range(100, 999) if 2 * (72 * v - 12600 - 10240) + 12600 + 10240 == t)

