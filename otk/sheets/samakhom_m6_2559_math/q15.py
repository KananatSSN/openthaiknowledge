"""ข้อ 15 — taking the first row from the others leaves three rows of 0 and ±3, so 27 divides the determinant: −135 = −5·27.

``values`` holds the choices. The answer lists the ones that occur. ``check`` works out all 65,536 determinants."""
from itertools import product

PARAMS = {'values': (-135, -136, -137, -138)}
ANSWER = (1,)
VARIANTS = [{'values': (27, 40, 54, -81)}, {'values': (0, 9, 108)}, {'values': (100, 200, -27)}]


def solve(values):
    return tuple(i for i, v in enumerate(values, 1) if v % 27 == 0 and abs(v) <= 135)


def check(values):
    rows = list(product((2, -1), repeat=4))
    pair = lambda r, s: tuple(r[i] * s[j] - r[j] * s[i] for i, j in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)))
    minors = {pair(r, s) for r in rows for s in rows}
    D = {p[0] * q[5] - p[1] * q[4] + p[2] * q[3] + p[3] * q[2] - p[4] * q[1] + p[5] * q[0] for p in minors for q in minors}
    return tuple(i for i, v in enumerate(values, 1) if v in D)
