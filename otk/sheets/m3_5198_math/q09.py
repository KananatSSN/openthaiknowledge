"""ข้อ 9 — 2x + 3y = 12 and 3x − 2y = 5 give (3, 2) (option 1).

The answer is (x, y). ``solve`` uses Cramer's rule exactly; ``check`` numpy."""

from fractions import Fraction

PARAMS = {'eqs': ((2, 3, 12), (3, -2, 5))}
ANSWER = (3, 2)
VARIANTS = [{'eqs': ((2, 3, 13), (3, -2, 0))}, {'eqs': ((2, 3, 12), (3, -2, 18))}, {'eqs': ((1, 3, 7), (3, -2, 10))}]
TOL = 1e-9


def solve(eqs=((2, 3, 12), (3, -2, 5))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=((2, 3, 12), (3, -2, 5))):
    import numpy as np
    A = np.array([[float(eqs[0][0]), float(eqs[0][1])], [float(eqs[1][0]), float(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([float(eqs[0][2]), float(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(x), num(y))
