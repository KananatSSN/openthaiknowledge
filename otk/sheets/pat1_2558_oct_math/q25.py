"""ข้อ 25 — the corners are (1, 0), (2, 1), (0, 2), (0, 1). The greatest values are 6, 8, 7, 8 and 9, so z = 4x + y, choice 5.

``aims`` are the five objectives. The answer is (choice, its greatest value). ``check`` scans a grid of tenths."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'aims': ((2, 2), (3, 2), (2, 3), (1, 4), (4, 1))}
ANSWER = (5, 9)
VARIANTS = [{'aims': ((2, 2), (3, 2), (2, 3), (1, 5), (4, 1))}, {'aims': ((1, 1), (5, 0), (0, 4), (2, 2), (3, 3))},
            {'aims': ((1, 1), (2, 1), (4, 3), (1, 2), (3, 2))}]
ROWS = ((1, 2, 4), (1, -1, 1), (-1, -1, -1), (-1, 0, 0), (0, -1, 0))


def solve(aims):
    corners = []
    for (a, b, c), (d, e, f) in combinations(ROWS, 2):
        den = a * e - b * d
        if den:
            x, y = Fraction(c * e - b * f, den), Fraction(a * f - c * d, den)
            if all(p * x + q * y <= r for p, q, r in ROWS):
                corners.append((x, y))
    best = [max(p * x + q * y for x, y in corners) for p, q in aims]
    return best.index(max(best)) + 1, max(best)


def check(aims):
    inside = [(x, y) for x in range(41) for y in range(41) if all(p * x + q * y <= 10 * r for p, q, r in ROWS)]
    best = [Fraction(max(p * x + q * y for x, y in inside), 10) for p, q in aims]
    return best.index(max(best)) + 1, max(best)
