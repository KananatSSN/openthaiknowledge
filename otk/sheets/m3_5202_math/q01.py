"""ข้อ 1 — 3x − y = 3 and 2x + y = 2 meet at (1, 0), the crossing lines of graph ก (option 1).

Equations are (a, b, c) for ax + by = c. The answer is (x, y). ``solve`` uses Cramer's rule exactly; ``check`` numpy."""

from fractions import Fraction

PARAMS = {'eqs': ((3, -1, 3), (2, 1, 2))}
ANSWER = (1, 0)
VARIANTS = [{'eqs': ((3, -1, 5), (2, 1, 5))}, {'eqs': ((3, -1, 0), (2, 1, 5))}, {'eqs': ((1, -1, 1), (1, 1, 5))}]
TOL = 1e-9
NOTE = 'The options are graphs; the answer is the crossing point that picks graph ก.'


def solve(eqs=((3, -1, 3), (2, 1, 2))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=((3, -1, 3), (2, 1, 2))):
    import numpy as np
    fl = lambda t: float(Fraction(str(t)))
    A = np.array([[fl(eqs[0][0]), fl(eqs[0][1])], [fl(eqs[1][0]), fl(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([fl(eqs[0][2]), fl(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(x), num(y))
