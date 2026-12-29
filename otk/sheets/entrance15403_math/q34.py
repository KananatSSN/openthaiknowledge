"""ข้อ 34 — n(n − 1)/2 = 21: n = 7.

``check`` counts pairs."""
from itertools import combinations
from math import isqrt

PARAMS = {'shakes': 21}
ANSWER = 7
VARIANTS = [{'shakes': 45}]


def solve(shakes=21):
    return (1 + isqrt(1 + 8 * shakes)) // 2


def check(shakes=21):
    return next(n for n in range(2, 60) if sum(1 for _ in combinations(range(n), 2)) == shakes)
