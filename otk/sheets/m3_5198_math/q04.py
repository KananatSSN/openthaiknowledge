"""ข้อ 4 — 0.2x − 0.3y = 0.4 and 1.4x + 1.1y = 1.2 give (1.25, −0.5) (option 1).

The answer is (x, y). ``solve`` uses Cramer's rule exactly; ``check`` numpy."""

from fractions import Fraction

PARAMS = {'eqs': (('0.2', '-0.3', '0.4'), ('1.4', '1.1', '1.2'))}
ANSWER = (1.25, -0.5)
VARIANTS = [{'eqs': (('0.2', '-0.3', '0.4'), ('1.4', '1.1', '3.7'))}, {'eqs': (('0.5', '-0.3', '0.4'), ('1.4', '1.1', '1.2'))}, {'eqs': (('2', '3', '8'), ('1', '-1', '-1'))}]
TOL = 1e-9


def solve(eqs=(('0.2', '-0.3', '0.4'), ('1.4', '1.1', '1.2'))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=(('0.2', '-0.3', '0.4'), ('1.4', '1.1', '1.2'))):
    import numpy as np
    A = np.array([[float(eqs[0][0]), float(eqs[0][1])], [float(eqs[1][0]), float(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([float(eqs[0][2]), float(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(x), num(y))
