"""ข้อ 2 — 25² − 24² = 49.

``check`` tries whole distances; h is the height 24."""
from math import isqrt

PARAMS = {'h': 24}
ANSWER = 7
VARIANTS = [{'h': 20}]


def solve(h=24):
    return isqrt((25 - h) * (25 + h))


def check(h=24):
    return next(x for x in range(1, 26) if abs(complex(x, h)) == 25)

