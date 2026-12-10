"""ข้อ 6 — (3/2)x − (3/4)y = 15/4 and (4/3)x − (5/3)y = 3 give (8/3, 1/3) (option 3).

Equations are (a, b, c) for ax + by = c. The answer is (x, y). ``solve`` uses Cramer's rule exactly; ``check`` numpy."""

from fractions import Fraction

PARAMS = {'eqs': (('3/2', '-3/4', '15/4'), ('4/3', '-5/3', '3'))}
ANSWER = (2.6666666666666665, 0.3333333333333333)
VARIANTS = [{'eqs': (('3/2', '-3/4', '3/2'), ('4/3', '-5/3', '-1'))}, {'eqs': (('1/2', '-3/4', '1/4'), ('4/3', '-5/3', '3'))}, {'eqs': (('3/2', '1/4', '5'), ('1/3', '-5/3', '-1'))}]
TOL = 1e-9


def solve(eqs=(('3/2', '-3/4', '15/4'), ('4/3', '-5/3', '3'))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=(('3/2', '-3/4', '15/4'), ('4/3', '-5/3', '3'))):
    import numpy as np
    fl = lambda t: float(Fraction(str(t)))
    A = np.array([[fl(eqs[0][0]), fl(eqs[0][1])], [fl(eqs[1][0]), fl(eqs[1][1])]])
    x, y = np.linalg.solve(A, np.array([fl(eqs[0][2]), fl(eqs[1][2])]))
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(x), num(y))
