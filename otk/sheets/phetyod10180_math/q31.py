"""ข้อ 31 — |Z|² = |−2 − 2√3 i| = 4 for each root, so the sum is 8.

``check`` finds the roots; re is the real part."""
from math import hypot, sqrt

PARAMS = {'re': -2}
ANSWER = 8
VARIANTS = [{'re': -6}]


def solve(re=-2):
    return 2 * hypot(re, 2 * sqrt(3))


def check(re=-2):
    w = complex(re, -2 * sqrt(3))
    z = w ** 0.5
    assert abs(z * z - w) < 1e-9
    return abs(z) ** 2 + abs(-z) ** 2
