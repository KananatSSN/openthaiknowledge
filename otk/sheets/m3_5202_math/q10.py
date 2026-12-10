"""ข้อ 10 — −3x + 6y = 9 is −3 times x − 2y = −3: infinitely many solutions (option 4).

The answer is "one", "none" or "many". ``solve`` uses the determinant and proportional rows; ``check`` matrix ranks."""

from fractions import Fraction

PARAMS = {'eqs': ((1, -2, -3), (-3, 6, 9))}
ANSWER = "many"
VARIANTS = [{'eqs': ((1, -2, -3), (-3, 6, 8))}, {'eqs': ((1, -2, -3), (-3, 5, 9))}, {'eqs': ((2, 1, 4), (4, 2, 8))}]


def solve(eqs=((1, -2, -3), (-3, 6, 9))):
    def kind(sys_):
        (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in sys_)
        if a * e - b * d != 0:
            return "one"
        return "many" if a * f - c * d == 0 and b * f - c * e == 0 else "none"
    return kind(eqs)


def check(eqs=((1, -2, -3), (-3, 6, 9))):
    import numpy as np
    def kind(sys_):
        fl = lambda t: float(Fraction(str(t)))
        A = np.array([[fl(sys_[0][0]), fl(sys_[0][1])], [fl(sys_[1][0]), fl(sys_[1][1])]])
        M = np.array([list(map(fl, sys_[0])), list(map(fl, sys_[1]))])
        ra, rm = np.linalg.matrix_rank(A), np.linalg.matrix_rank(M)
        return "one" if ra == 2 else ("many" if ra == rm else "none")
    return kind(eqs)
