"""ข้อ 7 — 6x + 8y = 9 halves to 3x + 4y = 4.5, parallel to 3x + 4y = 10: no solution (option 2).

The answer is "one", "none" or "many". ``solve`` uses the determinant and proportional rows; ``check`` matrix ranks."""

from fractions import Fraction

PARAMS = {'eqs': ((3, 4, 10), (6, 8, 9))}
ANSWER = "none"
VARIANTS = [{'eqs': ((3, 4, 10), (6, 8, 20))}, {'eqs': ((3, 4, 10), (6, 7, 9))}, {'eqs': ((1, 2, 3), (2, 4, 5))}]


def solve(eqs=((3, 4, 10), (6, 8, 9))):
    def kind(sys_):
        (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in sys_)
        if a * e - b * d != 0:
            return "one"
        # parallel: same line exactly when the rows are proportional including the constants
        return "many" if a * f - c * d == 0 and b * f - c * e == 0 else "none"
    return kind(eqs)


def check(eqs=((3, 4, 10), (6, 8, 9))):
    import numpy as np
    def kind(sys_):
        A = np.array([[float(sys_[0][0]), float(sys_[0][1])], [float(sys_[1][0]), float(sys_[1][1])]])
        M = np.array([list(map(float, sys_[0])), list(map(float, sys_[1]))])
        ra, rm = np.linalg.matrix_rank(A), np.linalg.matrix_rank(M)
        return "one" if ra == 2 else ("many" if ra == rm else "none")
    return kind(eqs)
