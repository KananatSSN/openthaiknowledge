"""ข้อ 4 — 2x² − 4x + 2 = L(4x + 9) with L = ln 3/ln 2, so the sum is (4 + 4L)/2 = 2 + 2L.

``check`` finds the two roots."""
from math import sqrt

PARAMS = {'L': 1.58}
ANSWER = 5.16
VARIANTS = [{'L': 1.6}]


def solve(L=1.58):
    return 2 + 2 * L


def check(L=1.58):
    def g(x):
        return 2 * x * x - 4 * x + 2 - L * (4 * x + 9)
    b, c = -(4 + 4 * L), 2 - 9 * L
    root = sqrt(b * b - 8 * c)
    roots = [(-b - root) / 4, (-b + root) / 4]
    assert all(abs(g(x)) < 1e-9 for x in roots) and roots[0] < roots[1]
    return sum(roots)
