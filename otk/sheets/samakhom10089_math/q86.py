"""ข้อ 86 — The corner of x + 2y = 10 and x − 2y = 4 is (7, 3/2): the largest P is 17/2.

``check`` finds the feasible corners; r is the right side of the first constraint."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'r': 10}
ANSWER = 17 / 2
VARIANTS = [{'r': 12}]


def solve(r=10):
    x, y = (r + 4) / 2, (r - 4) / 4
    return max(x + y, 2 * r / 3)


def check(r=10):
    rows = [(1, 2, r), (-1, -1, 0), (1, -2, 4), (-1, 1, 0)]     # ax + by ≤ c
    best = []
    for (a, b, c), (d, e, f) in combinations(rows, 2):
        det = a * e - b * d
        if det:
            x, y = Fraction(c * e - b * f, det), Fraction(a * f - c * d, det)
            if all(u * x + v * y <= w for u, v, w in rows):
                best.append(x + y)
    return float(max(best))
