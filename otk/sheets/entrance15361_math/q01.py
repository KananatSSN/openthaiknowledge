"""ข้อ 1 — g(f(x)) = √(c − k·10²ˣ) and 10ˣ takes every positive value, so the range is [0, √c), without √c.

``check`` looks for a positive 10ˣ giving each whole number."""
from math import isqrt

PARAMS = {'c': 100, 'k': 3}
ANSWER = 9
VARIANTS = [{'c': 50}, {'c': 26, 'k': 2}]


def solve(c=100, k=3):
    return isqrt(c - 1)


def check(c=100, k=3):
    return max(m for m in range(c + 1) if (c - m * m) / k > 0)
