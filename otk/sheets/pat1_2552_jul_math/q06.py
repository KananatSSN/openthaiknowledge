"""ข้อ 6 — with u = x²: u² − 4u − 12 ≤ 0, so u ≤ 6, b = −a = √6 and (2√6)² = 24.

15 is ``c``. ``check`` finds the outer edge by bisection."""
import math

PARAMS = {'c': 15}
ANSWER = 24
VARIANTS = [{'c': 3}, {'c': 8}, {'c': 0}]


def solve(c):
    return 4 * (2 + math.sqrt(1 + c))


def check(c):
    lo, hi = math.sqrt(3), 50.0                           # from √3 on the product only grows
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (x * x - 1) * (x * x - 3) <= c else (lo, x)
    return (2 * lo) ** 2
