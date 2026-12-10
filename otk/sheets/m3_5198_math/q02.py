"""ข้อ 2 — −6x + 9y = −12 is 2x − 3y = 4, parallel to 2x − 3y = 5, so no solution (option 2).

The answer is the option whose system has none solution(s) ("one", "none", "many"). ``solve`` uses the determinant
and proportional rows; ``check`` matrix ranks."""

from fractions import Fraction

PARAMS = {'options': (((3, -5, -16), (5, 3, 30)), ((2, -3, 5), (-6, 9, -12)), ((2, 3, 1), (3, 2, 1)), ((6, 5, 13), (10, -12, 13))), 'want': 'none'}
ANSWER = 2
VARIANTS = [{'options': (((2, -3, 5), (-6, 9, -12)), ((3, -5, -16), (5, 3, 30)), ((2, 3, 1), (3, 2, 1)), ((6, 5, 13), (10, -12, 13)))}, {'options': (((3, -5, -16), (5, 3, 30)), ((2, 3, 1), (3, 2, 1)), ((6, 5, 13), (10, -12, 13)), ((2, -3, 5), (-6, 9, -12)))}, {'options': (((6, 5, 13), (10, -12, 13)), ((2, -3, 5), (-6, 9, -12)), ((3, -5, -16), (5, 3, 30)), ((2, 3, 1), (3, 2, 1)))}]


def solve(options=(((3, -5, -16), (5, 3, 30)), ((2, -3, 5), (-6, 9, -12)), ((2, 3, 1), (3, 2, 1)), ((6, 5, 13), (10, -12, 13))), want='none'):
    def kind(sys_):
        (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in sys_)
        if a * e - b * d != 0:
            return "one"
        # parallel: same line exactly when the rows are proportional including the constants
        return "many" if a * f - c * d == 0 and b * f - c * e == 0 else "none"
    hits = [k for k, s in enumerate(options, 1) if kind(s) == want]
    assert len(hits) == 1
    return hits[0]


def check(options=(((3, -5, -16), (5, 3, 30)), ((2, -3, 5), (-6, 9, -12)), ((2, 3, 1), (3, 2, 1)), ((6, 5, 13), (10, -12, 13))), want='none'):
    import numpy as np
    def kind(sys_):
        A = np.array([[float(sys_[0][0]), float(sys_[0][1])], [float(sys_[1][0]), float(sys_[1][1])]])
        M = np.array([list(map(float, sys_[0])), list(map(float, sys_[1]))])
        ra, rm = np.linalg.matrix_rank(A), np.linalg.matrix_rank(M)
        return "one" if ra == 2 else ("many" if ra == rm else "none")
    hits = [k for k, s in enumerate(options, 1) if kind(s) == want]
    return hits[0] if len(hits) == 1 else None
