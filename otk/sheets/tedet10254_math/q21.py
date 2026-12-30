"""ข้อ 21 — 9 + 8 + … + 1.

``check`` counts the pairs; s is the number of segments."""
from itertools import combinations
from math import isqrt

PARAMS = {'s': 45}
ANSWER = 10
VARIANTS = [{'s': 36}]


def solve(s=45):
    return (1 + isqrt(1 + 8 * s)) // 2


def check(s=45):
    return next(n for n in range(2, 99) if len(list(combinations(range(n), 2))) == s)

