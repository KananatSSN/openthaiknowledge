"""ข้อ 30 — xy = 6 and x − y = 1 meet at (3, 2) and (−2, −3); M = (½, −½) and the distance is |3 + 4 + 13|/10 = 2.

The curve is xy = p and the line x − y = d. ``check`` finds the points first."""
import math
from fractions import Fraction

PARAMS = {'p': 6, 'd': 1}
ANSWER = 2
VARIANTS = [{'d': 5}, {'p': 12, 'd': -1}, {'p': 10, 'd': 3}]


def solve(p, d):
    m = Fraction(d, 2)                                   # x² − dx − p = 0 has the sum d
    return abs(6 * m + 8 * m + 13) / 10


def check(p, d):
    r = math.sqrt(d * d + 4 * p)
    points = [((d + e * r) / 2, (-d + e * r) / 2) for e in (1, -1)]
    assert all(abs(x * y - p) < 1e-9 for x, y in points)
    x, y = (sum(v) / 2 for v in zip(*points))
    return abs(6 * x - 8 * y + 13) / math.hypot(6, 8)
