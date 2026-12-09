"""ข้อ 20 — det B = −2, det C = −10, and adding a multiple of a row keeps det D = −10. Expanding D along its middle row gives
4x − 2y = −10, so 2x − y = −5.

The answer is 2x − y. ``solve`` follows the determinant through the row operations and expands; ``check`` builds D for two values of x
with numpy and solves for y."""

from fractions import Fraction

PARAMS = {'detA': 2, 'scale': 5, 'r1': (5, 4, 3), 'r3': (2, 2, 2)}
ANSWER = -5
VARIANTS = [{'detA': 3}, {'scale': 2}, {'detA': -1}]


def solve(detA=2, scale=5, r1=(5, 4, 3), r3=(2, 2, 2)):
    dD = -1 * scale * Fraction(detA)
    al = r1[0] * r3[2] - r1[2] * r3[0]
    be = -(r1[0] * r3[1] - r1[1] * r3[0])
    assert al == -2 * be
    v = dD / Fraction(al, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(detA=2, scale=5, r1=(5, 4, 3), r3=(2, 2, 2)):
    import numpy as np
    dD = -scale * detA
    out = set()
    for x in (0.0, 1.7):
        f = lambda y: np.linalg.det(np.array([r1, (0, x, y), r3], dtype=float)) - dD
        y = -f(0.0) / (f(1.0) - f(0.0))
        out.add(round(2 * x - y, 9))
    v = out.pop()
    return int(v) if v == int(v) else v
