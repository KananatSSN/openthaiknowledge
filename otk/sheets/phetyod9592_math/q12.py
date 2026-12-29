"""ข้อ 12 — b − d = m(a − c), so the distance is |a − c|√(1 + m²), here evaluated at a = 1, c = 4, m = 2.

``check`` measures between two points of the line."""
from math import dist, sqrt

PARAMS = {'a': 1, 'c': 4, 'm': 2}
ANSWER = 3 * 5 ** 0.5
VARIANTS = [{'m': 3}]


def solve(a=1, c=4, m=2):
    return abs(a - c) * sqrt(1 + m * m)


def check(a=1, c=4, m=2):
    values = [dist((a, m * a + k), (c, m * c + k)) for k in (-2, 0, 7)]
    assert max(values) - min(values) < 1e-9
    return values[0]
