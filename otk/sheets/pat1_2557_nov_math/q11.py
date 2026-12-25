"""ข้อ 11 — touching the y axis gives F = E²/4, so the parabola is Dx = (y + E/2)² with |D| = 4, D = −4. Through (−4, −1):
E = −6 and F = 9. 16 + 36 + 81 = 133 (ก); the centre (2, 3) is 2 from the line, the radius (ข): both are right.

``p`` is the focal length, P the given point, ``claim`` the 133 and ``c`` the 7 of the line. ``check`` searches for the centre
(h, k) in quarters."""
import math
from fractions import Fraction

PARAMS = {'p': 1, 'P': (-4, -1), 'claim': 133, 'c': 7}
ANSWER = 'กข'
VARIANTS = [{'claim': 100}, {'c': 5}, {'p': 4, 'c': 3}]


def solve(p, P, claim, c):
    D, k = -4 * p, P[1] + math.isqrt(-4 * p * P[0])
    E, F = -2 * k, k * k
    return ('ก' if D * D + E * E + F * F == claim else '') + ('ข' if abs(8 * p + 3 * k - c) == 10 * p else '') or 'ไม่มี'


def check(p, P, claim, c):
    fits = []
    for i in range(1, 80):
        for j in range(1, 80):
            h, k = Fraction(i, 4), Fraction(j, 4)
            D, E, F = -2 * h, -2 * k, k * k              # the radius is h
            if abs(D) == 4 * p and D * P[0] == P[1] ** 2 + E * P[1] + F:
                fits.append((h, k, D, E, F))
    assert len(fits) == 1
    h, k, D, E, F = fits[0]
    # on the line, x² + y² + Dx + Ey + F with y = (c − 4x)/3 has a double root
    m, n = Fraction(-4, 3), Fraction(c, 3)
    qa, qb, qc = 1 + m * m, 2 * m * n + D + E * m, n * n + E * n + F
    return ('ก' if D ** 2 + E ** 2 + F ** 2 == claim else '') + ('ข' if qb * qb == 4 * qa * qc else '') or 'ไม่มี'
