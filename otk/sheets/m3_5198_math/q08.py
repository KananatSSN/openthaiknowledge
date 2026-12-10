"""ข้อ 8 — 6x − 4y = 16 is twice 3x − 2y = 8: infinitely many solutions (option 1).

The answer is "one", "none" or "many". ``solve`` uses the determinant and proportional rows; ``check`` matrix ranks."""

from fractions import Fraction

PARAMS = {'eqs': ((6, -4, 16), (3, -2, 8))}
ANSWER = "many"
VARIANTS = [{'eqs': ((6, -4, 16), (3, -2, 9))}, {'eqs': ((6, -4, 16), (3, 2, 8))}, {'eqs': ((2, 2, 4), (1, 1, 2))}]


def solve(eqs=((6, -4, 16), (3, -2, 8))):
    def kind(sys_):
        (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in sys_)
        if a * e - b * d != 0:
            return "one"
        # parallel: same line exactly when the rows are proportional including the constants
        return "many" if a * f - c * d == 0 and b * f - c * e == 0 else "none"
    return kind(eqs)


def check(eqs=((6, -4, 16), (3, -2, 8))):
    import numpy as np
    def kind(sys_):
        A = np.array([[float(sys_[0][0]), float(sys_[0][1])], [float(sys_[1][0]), float(sys_[1][1])]])
        M = np.array([list(map(float, sys_[0])), list(map(float, sys_[1]))])
        ra, rm = np.linalg.matrix_rank(A), np.linalg.matrix_rank(M)
        return "one" if ra == 2 else ("many" if ra == rm else "none")
    return kind(eqs)
