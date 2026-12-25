"""ข้อ 18 — the corners are (3, 0), (5, 0), (6, 3), (1, 5), (0, 4), (0, 2). P₁ runs from 4 to 36 and P₂ from 6 to 33, so M₁ > M₂
and N₁ < N₂: both are right.

``check`` uses every whole point of the region, which includes all the corners."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'p1': (5, 2), 'p2': (4, 3)}
ANSWER = 'กข'
VARIANTS = [{'p1': (3, 5)}, {'p2': (6, 1)}, {'p1': (1, 1), 'p2': (1, 0)}]
ROWS = ((-2, -3, -6), (3, -1, 15), (-1, 1, 4), (2, 5, 27), (-1, 0, 0), (0, -1, 0))


def compare(points, p1, p2):
    one, two = ([p[0] * x + p[1] * y for x, y in points] for p in (p1, p2))
    return ('ก' if max(one) > max(two) else '') + ('ข' if min(one) < min(two) else '') or 'ไม่มี'


def solve(p1, p2):
    corners = []
    for (a, b, c), (d, e, f) in combinations(ROWS, 2):
        den = a * e - b * d
        if den:
            x, y = Fraction(c * e - b * f, den), Fraction(a * f - c * d, den)
            if all(p * x + q * y <= r for p, q, r in ROWS):
                corners.append((x, y))
    return compare(corners, p1, p2)


def check(p1, p2):
    inside = [(x, y) for x in range(20) for y in range(20) if all(p * x + q * y <= r for p, q, r in ROWS)]
    return compare(inside, p1, p2)
