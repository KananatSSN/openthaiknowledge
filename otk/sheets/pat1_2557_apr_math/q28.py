"""ข้อ 28 — 2x + 3y ≥ 18, x + 3y ≥ 12, 80x + 60y ≥ 480. The corners (0, 8), (3, 4), (6, 2), (12, 0) cost 96, 78, 84, 120: 78 baht.

``cost`` are the prices of a bag of A and of B. ``check`` tries whole numbers of bags, which include every corner."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'cost': (10, 12)}
ANSWER = 78
VARIANTS = [{'cost': (10, 20)}, {'cost': (20, 12)}, {'cost': (5, 30)}]
ROWS = ((2, 3, 18), (1, 3, 12), (80, 60, 480), (1, 0, 0), (0, 1, 0))


def solve(cost):
    best = None
    for (a, b, c), (d, e, f) in combinations(ROWS, 2):
        den = a * e - b * d
        if den:
            x, y = Fraction(c * e - b * f, den), Fraction(a * f - c * d, den)
            if all(p * x + q * y >= r for p, q, r in ROWS):
                value = cost[0] * x + cost[1] * y
                best = value if best is None else min(best, value)
    return best


def check(cost):
    return min(cost[0] * x + cost[1] * y for x in range(40) for y in range(40) if all(p * x + q * y >= r for p, q, r in ROWS))
