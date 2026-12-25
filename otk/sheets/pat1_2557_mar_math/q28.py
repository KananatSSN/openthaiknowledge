"""ข้อ 28 — take A = 2, B = 3. The corners (0, 5), (0, 10), (6, 7), (15, 0), (3, 0) give 15, 30, 33, 30, 6: M = 33, N = 6 and 2M = 11N.

``cost`` is (A, B), known up to a factor. The answer is M/N. ``check`` tries all whole points of the region, which include
every corner."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'cost': (2, 3)}
ANSWER = Fraction(11, 2)
VARIANTS = [{'cost': (1, 1)}, {'cost': (3, 1)}, {'cost': (1, 3)}]
ROWS = ((-1, -2, -20), (-7, -9, -105), (5, 3, 15), (1, 0, 0), (0, 1, 0))      # px + qy ≥ r


def solve(cost):
    values = []
    for (a, b, c), (d, e, f) in combinations(ROWS, 2):
        den = a * e - b * d
        if den:
            x, y = Fraction(c * e - b * f, den), Fraction(a * f - c * d, den)
            if all(p * x + q * y >= r for p, q, r in ROWS):
                values.append(cost[0] * x + cost[1] * y)
    return max(values) / min(values)


def check(cost):
    values = [cost[0] * x + cost[1] * y for x in range(21) for y in range(21) if all(p * x + q * y >= r for p, q, r in ROWS)]
    return Fraction(max(values), min(values))
