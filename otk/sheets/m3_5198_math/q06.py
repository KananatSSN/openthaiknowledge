"""ข้อ 6 — 2x − y = 3 and 2x + 3y = −1 give y = −1, x = 1, so a + b = 0 (option 1).

The answer is a + b. ``check`` uses numpy."""

from fractions import Fraction

PARAMS = {'eqs': ((2, -1, 3), (2, 3, -1))}
ANSWER = 0
VARIANTS = [{'eqs': ((2, -1, 3), (2, 3, 7))}, {'eqs': ((1, 1, 6), (1, -1, 2))}, {'eqs': ((3, 1, 7), (1, 2, 4))}]
TOL = 1e-9


def solve(eqs=((2, -1, 3), (2, 3, -1))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return num(x + y)


def check(eqs=((2, -1, 3), (2, 3, -1))):
    import numpy as np
    A = np.array([[float(eqs[0][0]), float(eqs[0][1])], [float(eqs[1][0]), float(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([float(eqs[0][2]), float(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return num(x + y)
