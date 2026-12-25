"""ข้อ 24 — A is x² + 2x − 3 ≥ 0 (x ≤ −3 or x ≥ 1) and B is [−4, 3], so A ∩ B = [−4, −3] ∪ [1, 3].

The constants 3 and 12 are c and d. The answer is the ends of the two intervals in order. ``check`` tests a grid of
eighths, which holds all the ends used."""
import math
from fractions import Fraction

PARAMS = {'c': 3, 'd': 12}
ANSWER = (-4, -3, 1, 3)
VARIANTS = [{'d': 20}, {'c': 8, 'd': 20}, {'c': 0, 'd': 6}]


def solve(c, d):
    p, q = math.isqrt(1 + c), math.isqrt(1 + 4 * d)
    assert p * p == 1 + c and q * q == 1 + 4 * d
    return Fraction(-1 - q, 2), -1 - p, -1 + p, Fraction(-1 + q, 2)


def check(c, d):
    grid = [Fraction(k, 8) for k in range(-80, 81)]
    inside = [abs(c - 2 * x - x * x) == x * x + 2 * x - c and abs(x * x + x) <= d for x in grid]
    ends = []
    for k in range(1, len(grid)):
        if inside[k] and not inside[k - 1]:
            ends.append(grid[k])
        if inside[k - 1] and not inside[k]:
            ends.append(grid[k - 1])
    return tuple(ends)
