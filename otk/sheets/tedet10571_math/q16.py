"""ข้อ 16 — 20(x − 2) < 25x − 52 ≤ 20(x − 1) gives x ≤ 6: 6 buses and 148 pupils.

``check`` tries the numbers of buses; c is the 50."""
from math import ceil

PARAMS = {'c': 50}
ANSWER = 154
VARIANTS = [{'c': 60}]


def solve(c=50):
    x = (c + 2 - 20) // 5
    return x + 25 * x - 2


def check(c=50):
    best = max(x for x in range(3, 100) if 25 * x - 2 - c > 0 and ceil((25 * x - 2 - c) / 20) == x - 1)
    return best + 25 * best - 2

