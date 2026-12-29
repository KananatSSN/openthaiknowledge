"""ข้อ 11 — The whole solutions are 1, 2, 3, so a = 1, b = 3; |x − 1| ≥ 3 means x ≥ 4 or x ≤ −2, 6 apart.

The inequality is x² − px + q < 0. ``check`` tries whole numbers."""
import math

PARAMS = {'p': 4, 'q': 1}
ANSWER = 6
VARIANTS = [{'p': 6}, {'p': 5}, {'p': 8, 'q': 14}]


def solve(p=4, q=1):
    d = math.sqrt(p * p - 4 * q)
    a, b = math.floor((p - d) / 2) + 1, math.ceil((p + d) / 2) - 1
    assert a - b < 0
    return (a + b) - (a - b)


def check(p=4, q=1):
    sol = [x for x in range(-100, 101) if x * x - p * x + q < 0]
    a, b = min(sol), max(sol)
    far = [x for x in range(-100, 101) if abs(x - a) >= b]
    return min(x for x in far if x > 0) - max(x for x in far if x < 0)
