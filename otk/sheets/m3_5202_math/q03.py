"""ข้อ 3 — 2x − 5y = 1 and 7x + 3y = 24 give (3, 1) (option 1).

Equations are (a, b, c) for ax + by = c. The answer is (x, y). ``solve`` uses Cramer's rule exactly; ``check`` numpy."""

from fractions import Fraction

PARAMS = {'eqs': ((2, -5, 1), (7, 3, 24))}
ANSWER = (3, 1)
VARIANTS = [{'eqs': ((2, -5, -1), (7, 3, 34))}, {'eqs': ((2, -5, 1), (7, 3, 65))}, {'eqs': ((1, -1, 1), (7, 3, 17))}]
TOL = 1e-9


def solve(eqs=((2, -5, 1), (7, 3, 24))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=((2, -5, 1), (7, 3, 24))):
    import numpy as np
    fl = lambda t: float(Fraction(str(t)))
    A = np.array([[fl(eqs[0][0]), fl(eqs[0][1])], [fl(eqs[1][0]), fl(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([fl(eqs[0][2]), fl(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(x), num(y))
