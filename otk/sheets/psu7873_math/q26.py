"""ข้อ 26 — x = 0 gives P(1) + 2P(0) = 1 and x = 1 gives P(0) + 2P(1) = 11, so P(1) = 7, the sum of P's coefficients.

The answer is P(1). ``rhs`` lists the right side's coefficients (x⁹⁹, x, 1). ``check`` solves the two equations with numpy."""

from fractions import Fraction

PARAMS = {'rhs': (1, 9, 1)}
ANSWER = 7
VARIANTS = [{'rhs': (1, 3, 2)}, {'rhs': (2, 9, 1)}, {'rhs': (4, 0, 1)}]


def solve(rhs=(1, 9, 1)):
    at0 = rhs[2]
    at1 = sum(rhs)
    v = Fraction(2 * at1 - at0, 3)
    return int(v) if v.denominator == 1 else float(v)


def check(rhs=(1, 9, 1)):
    import numpy as np
    p0, p1 = np.linalg.solve([[2, 1], [1, 2]], [rhs[2], sum(rhs)])   # unknowns P(0), P(1)
    return int(round(p1)) if abs(p1 - round(p1)) < 1e-9 else float(p1)
