"""ข้อ 51 — The corners are (1, 1), (7, 3), (6, 7) and (3, 5): P runs from 2 to 13, sum 15.

``check`` finds the feasible intersections itself; q is the coefficient of y in P."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'q': 1}
ANSWER = 15
VARIANTS = [{'q': 3}]


def solve(q=1):
    values = [x + q * y for x, y in ((1, 1), (7, 3), (6, 7), (3, 5))]
    return max(values) + min(values)


def check(q=1):
    rows = [(2, -1, 1), (2, -3, -9), (-1, 3, 2), (-4, -1, -31)]   # ax + by ≥ c
    values = []
    for (a, b, c), (d, e, f) in combinations(rows, 2):
        det = a * e - b * d
        x, y = Fraction(c * e - b * f, det), Fraction(a * f - c * d, det)
        if all(u * x + v * y >= w for u, v, w in rows):
            values.append(x + q * y)
    assert len(values) == 4
    return int(max(values) + min(values))
