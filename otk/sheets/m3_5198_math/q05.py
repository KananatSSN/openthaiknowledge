"""ข้อ 5 — x + y = 4 and 3x + 4y = 6 give (10, −6) (option 4).

The answer is (x, y). ``solve`` uses Cramer's rule exactly; ``check`` numpy."""

from fractions import Fraction

PARAMS = {'eqs': ((1, 1, 4), (3, 4, 6))}
ANSWER = (10, -6)
VARIANTS = [{'eqs': ((1, 1, 5), (3, 4, 6))}, {'eqs': ((1, 1, 4), (3, 4, 14))}, {'eqs': ((1, -1, 2), (2, 3, 9))}]
TOL = 1e-9


def solve(eqs=((1, 1, 4), (3, 4, 6))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=((1, 1, 4), (3, 4, 6))):
    import numpy as np
    A = np.array([[float(eqs[0][0]), float(eqs[0][1])], [float(eqs[1][0]), float(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([float(eqs[0][2]), float(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(x), num(y))
