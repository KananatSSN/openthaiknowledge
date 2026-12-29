"""ข้อ 17 — k² − 20 < 0 gives −√20 < k < √20.

The answer is the upper end. ``check`` finds where the parabola first touches the axis."""
import math

PARAMS = {'c': 5}
ANSWER = math.sqrt(20)
VARIANTS = [{'c': 3}, {'c': 9}, {'c': 7}]


def solve(c=5):
    return math.sqrt(4 * c)


def check(c=5):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        k = (lo + hi) / 2
        lowest = (k / 2) ** 2 - k * (k / 2) + c
        lo, hi = (k, hi) if lowest > 0 else (lo, k)
    return lo
