"""ข้อ 29 — a₈ ≥ 6, a₇ ≥ 5, …, a₃ ≥ 1: choosing from a₈ down there are 4 digits each time for six places, then 3!: 4⁶ · 6 = 24576.

``check`` counts by dynamic programming over the sets of used digits; g is the 2."""
from functools import lru_cache

PARAMS = {'g': 2}
ANSWER = 24576
VARIANTS = [{'g': 1}]


def solve(g=2):
    total = 1
    for k in range(8, -1, -1):
        total *= 9 - max(k - g, 1) + 1 - (8 - k)
    return total


def check(g=2):
    @lru_cache(None)
    def count(k, used):
        if k == 9:
            return 1
        return sum(count(k + 1, used | 1 << d) for d in range(1, 10) if not used >> d & 1 and k - d <= g)
    return count(0, 0)
