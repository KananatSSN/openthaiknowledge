"""ข้อ 8 — Eight endings (12, 16, 24, 32, 36, 52, 56, 64) with 4 · 3 ways in front: 96.

``check`` lists the numbers; d is the divisor."""
from itertools import permutations

PARAMS = {'d': 4}
ANSWER = 96
VARIANTS = [{'d': 5}]


def solve(d=4):
    endings = sum((10 * a + b) % d == 0 for a in range(1, 7) for b in range(1, 7) if a != b)
    return endings * 12


def check(d=4):
    return sum(int(''.join(p)) % d == 0 for p in permutations('123456', 4))
