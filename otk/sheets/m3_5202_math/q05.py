"""ข้อ 5 — 7x + 3y = 25 and 2x − 3y = 11 give (4, −1) (option 2).

Equations are (a, b, c) for ax + by = c. The answer is (x, y). ``solve`` uses Cramer's rule exactly; ``check`` numpy."""

from fractions import Fraction

PARAMS = {'eqs': ((7, 3, 25), (2, -3, 11))}
ANSWER = (4, -1)
VARIANTS = [{'eqs': ((7, 3, 17), (2, -3, 1))}, {'eqs': ((7, 3, 25), (2, -3, 2))}, {'eqs': ((7, 1, 15), (2, -3, 1))}]
TOL = 1e-9


def solve(eqs=((7, 3, 25), (2, -3, 11))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=((7, 3, 25), (2, -3, 11))):
    import numpy as np
    fl = lambda t: float(Fraction(str(t)))
    A = np.array([[fl(eqs[0][0]), fl(eqs[0][1])], [fl(eqs[1][0]), fl(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([fl(eqs[0][2]), fl(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(x), num(y))
