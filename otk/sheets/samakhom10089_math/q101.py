"""ข้อ 101 — C is 89, 15, 26 and 173 at (21, 26), (2.5, 7.5), (8, 2) and (57, 2): 173 − 15 = 158.

``check`` finds the corners itself; r is the right side of the first constraint."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'r': 120}
ANSWER = 158
VARIANTS = [{'r': 60}]


def solve(r=120):
    return 3 * (r - 6) // 2 + 2 - 15


def check(r=120):
    rows = [(2, 3, r), (-1, -1, -10), (-1, 1, 5), (0, -1, -2)]    # ax + by ≤ c
    values = []
    for (a, b, c), (d, e, f) in combinations(rows, 2):
        det = a * e - b * d
        x, y = Fraction(c * e - b * f, det), Fraction(a * f - c * d, det)
        if all(u * x + v * y <= w for u, v, w in rows):
            values.append(3 * x + y)
    return float(max(values) - min(values))
