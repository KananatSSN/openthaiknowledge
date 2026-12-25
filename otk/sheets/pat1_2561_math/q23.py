"""ข้อ 23 — the centre is (1, 2) with a = 1; the ellipse is centred at (3, 0), so 4 − 4/b² = 1 and b² = 4/3:
4x² − 3y² − 8x + 12y − 12 = 0.

The answer is (A, C, D, E, F) of Ax² + Cy² + Dx + Ey + F = 0 in lowest whole numbers, A > 0. The ellipse is
px² + qx + ry² = 0, centre (−q/2p, 0). ``check`` solves for the coefficients from the centre and two points."""
from fractions import Fraction
from math import gcd, lcm

PARAMS = {'axis': 1, 'vertex': (0, 2), 'ellipse': (5, -30, 9)}
ANSWER = (4, -3, -8, 12, -12)
VARIANTS = [{'vertex': (0, 1)}, {'axis': 2, 'ellipse': (5, -60, 9)}, {'vertex': (-1, 3), 'ellipse': (2, -20, 7)}]


def whole(coefs):
    m = lcm(*[c.denominator for c in coefs])
    ints = [int(c * m) for c in coefs]
    g = gcd(*ints)
    return tuple(i // g for i in ints)


def solve(axis, vertex, ellipse):
    h, k = axis, vertex[1]
    a2 = Fraction((vertex[0] - h) ** 2)
    x = Fraction(-ellipse[1], 2 * ellipse[0])
    b2 = k * k / ((x - h) ** 2 / a2 - 1)
    if b2 <= 0:
        return None
    A, C = 1 / a2, -1 / b2
    return whole((A, C, -2 * h * A, -2 * k * C, A * h * h + C * k * k - 1))


def check(axis, vertex, ellipse):
    vx, vy = vertex
    x = Fraction(-ellipse[1], 2 * ellipse[0])
    # A = 1, D = −2h, E = −2kC; F is fixed by the vertex, then the point (x, 0) fixes C.
    D = -2 * axis
    F_plus_C = lambda C: -(vx * vx + D * vx) - C * vy * vy + 2 * vy * C * vy
    at = lambda C: x * x + D * x + F_plus_C(C)
    C = Fraction(at(0), at(0) - at(1))                 # linear in C
    assert at(C) == 0
    return whole((Fraction(1), C, Fraction(D), -2 * vy * C, Fraction(F_plus_C(C))))
