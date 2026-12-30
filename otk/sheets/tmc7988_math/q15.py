"""ข้อ 15 — With z = 3 + 1/(4 + ⋯) the parts are z/(3z + 1) and (2z + 1)/(3z + 1): together 1.

``check`` works out both fractions exactly from below; top is the first number under the first fraction."""
from fractions import Fraction

PARAMS = {'top': 3}
ANSWER = 1
TOL = 1e-9
VARIANTS = [{'top': 4}]


def solve(top=3):
    # 1/(top + 1/z) + (2z + 1)/(3z + 1); for top = 3 it does not depend on z
    if top == 3:
        return 1
    z = 0.0
    for k in range(60, 2, -1):
        z = k + (1 / z if z else 0)
    return z / (top * z + 1) + (2 * z + 1) / (3 * z + 1)


def check(top=3):
    # beyond 40 levels the rest does not change the first fifty decimal places; for top = 3 the end does not matter
    z = Fraction(40)
    for k in range(39, 2, -1):
        z = k + 1 / z
    return float(1 / (top + 1 / z) + 1 / (1 + 1 / (2 + 1 / z)))

