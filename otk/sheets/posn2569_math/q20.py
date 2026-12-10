"""ข้อ 20 — with sides a, b, c, a, b, c the diagonals satisfy AC² = a² + ab + b² etc., and [ACE] = √3(ab + bc + ca)/4; the diagonals
8, 15, 17 make ACE right with area 60, so (ab + bc + ca)² = 16·60²/3 = 19200.

The answer is (ab + bc + ca)² for diagonals AC, CE, EA. ``solve`` uses Heron on the squares; ``check`` solves for a, b, c by
Newton's method."""

from fractions import Fraction

PARAMS = {'d': (15, 17, 8)}
ANSWER = 19200
VARIANTS = [{'d': (13, 14, 15)}, {'d': (7, 8, 9)}, {'d': (10, 10, 12)}]
TOL = 1e-6
NOTE = 'The diagonal assignment does not matter: the formula is symmetric.'


def solve(d=(15, 17, 8)):
    X, Y, Z = (x * x for x in d)
    v = Fraction(2 * (X * Y + Y * Z + Z * X) - (X * X + Y * Y + Z * Z), 3)
    return int(v) if v.denominator == 1 else float(v)


def check(d=(15, 17, 8)):
    import numpy as np
    X, Y, Z = (float(x * x) for x in d)
    s = np.array([5.0, 5.0, 5.0])
    for _ in range(200):
        a, b, c = s
        f = np.array([a * a + a * b + b * b - X, c * c + c * a + a * a - Y, b * b + b * c + c * c - Z])
        J = np.array([[2 * a + b, a + 2 * b, 0], [c + 2 * a, 0, 2 * c + a], [0, 2 * b + c, b + 2 * c]])
        s = s - np.linalg.solve(J, f)
    a, b, c = s
    assert min(s) > 0
    v = (a * b + b * c + c * a) ** 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
