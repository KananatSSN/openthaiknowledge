"""ข้อ 9 — 5x + 3y = −7 and x + 4y = 2 give (a, b) = (−2, 1), so a + b = −1 (option 2).

The answer is a + b. ``check`` uses numpy."""

from fractions import Fraction

PARAMS = {'eqs': ((5, 3, -7), (1, 4, 2))}
ANSWER = -1
VARIANTS = [{'eqs': ((5, 3, 13), (1, 4, 6))}, {'eqs': ((5, 3, -7), (1, 4, 19))}, {'eqs': ((2, 3, 7), (1, -1, 1))}]
TOL = 1e-9


def solve(eqs=((5, 3, -7), (1, 4, 2))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return num(x + y)


def check(eqs=((5, 3, -7), (1, 4, 2))):
    import numpy as np
    fl = lambda t: float(Fraction(str(t)))
    A = np.array([[fl(eqs[0][0]), fl(eqs[0][1])], [fl(eqs[1][0]), fl(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([fl(eqs[0][2]), fl(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return num(x + y)
