"""ข้อ 8 — 4x = 7 + 2y is 2x − y = 3.5, parallel to 2x − y = −4: no solution (option 4).

The answer is "one", "none" or "many". ``solve`` uses the determinant and proportional rows; ``check`` matrix ranks."""

from fractions import Fraction

PARAMS = {'eqs': ((2, -1, -4), (4, -2, 7))}
ANSWER = "none"
VARIANTS = [{'eqs': ((2, -1, -4), (4, -2, -8))}, {'eqs': ((2, -1, -4), (4, 2, 7))}, {'eqs': ((1, 3, 2), (2, 6, 5))}]


def solve(eqs=((2, -1, -4), (4, -2, 7))):
    def kind(sys_):
        (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in sys_)
        if a * e - b * d != 0:
            return "one"
        return "many" if a * f - c * d == 0 and b * f - c * e == 0 else "none"
    return kind(eqs)


def check(eqs=((2, -1, -4), (4, -2, 7))):
    import numpy as np
    def kind(sys_):
        fl = lambda t: float(Fraction(str(t)))
        A = np.array([[fl(sys_[0][0]), fl(sys_[0][1])], [fl(sys_[1][0]), fl(sys_[1][1])]])
        M = np.array([list(map(fl, sys_[0])), list(map(fl, sys_[1]))])
        ra, rm = np.linalg.matrix_rank(A), np.linalg.matrix_rank(M)
        return "one" if ra == 2 else ("many" if ra == rm else "none")
    return kind(eqs)
