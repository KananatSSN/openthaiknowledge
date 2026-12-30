"""ข้อ 11 — 69 = 64 + 4 + 1 = 1000101₂: three vessels.

``check`` tries all sets of vessels; v is the volume."""
from itertools import combinations

PARAMS = {'v': 69}
ANSWER = 3
VARIANTS = [{'v': 63}]


def solve(v=69):
    return bin(v).count('1')


def check(v=69):
    sizes = [2 ** k for k in range(7)]
    return next(k for k in range(1, 8) if any(sum(c) == v for c in combinations(sizes, k)))

