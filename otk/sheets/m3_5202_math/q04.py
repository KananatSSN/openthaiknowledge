"""ข้อ 4 — 3x + 2y = 9 and x + y = 3 give (3, 0) (option 4).

Equations are (a, b, c) for ax + by = c. The answer is (x, y). ``solve`` uses Cramer's rule exactly; ``check`` numpy."""

from fractions import Fraction

PARAMS = {'eqs': ((3, 2, 9), (1, 1, 3))}
ANSWER = (3, 0)
VARIANTS = [{'eqs': ((3, 2, 13), (1, 1, 5))}, {'eqs': ((3, 2, 9), (1, 1, 4))}, {'eqs': ((5, 2, 9), (1, 1, 3))}]
TOL = 1e-9


def solve(eqs=((3, 2, 9), (1, 1, 3))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=((3, 2, 9), (1, 1, 3))):
    import numpy as np
    fl = lambda t: float(Fraction(str(t)))
    A = np.array([[fl(eqs[0][0]), fl(eqs[0][1])], [fl(eqs[1][0]), fl(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([fl(eqs[0][2]), fl(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(x), num(y))
