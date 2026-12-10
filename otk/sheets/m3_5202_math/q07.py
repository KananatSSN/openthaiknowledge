"""ข้อ 7 — 0.2x + 0.3y = 0.5 and 0.7x + 0.4y = −0.2 give (−2, 3) (option 1).

Equations are (a, b, c) for ax + by = c. The answer is (x, y). ``solve`` uses Cramer's rule exactly; ``check`` numpy."""

from fractions import Fraction

PARAMS = {'eqs': (('0.2', '0.3', '0.5'), ('0.7', '0.4', '-0.2'))}
ANSWER = (-2, 3)
VARIANTS = [{'eqs': (('0.2', '0.3', '0.8'), ('0.7', '0.4', '1.1'))}, {'eqs': (('0.2', '0.3', '0.5'), ('0.7', '0.4', '0.3'))}, {'eqs': (('0.5', '0.3', '0.2'), ('0.7', '0.4', '0.3'))}]
TOL = 1e-9


def solve(eqs=(('0.2', '0.3', '0.5'), ('0.7', '0.4', '-0.2'))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=(('0.2', '0.3', '0.5'), ('0.7', '0.4', '-0.2'))):
    import numpy as np
    fl = lambda t: float(Fraction(str(t)))
    A = np.array([[fl(eqs[0][0]), fl(eqs[0][1])], [fl(eqs[1][0]), fl(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([fl(eqs[0][2]), fl(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(x), num(y))
