"""ข้อ 1 — x − 2y = 1 and 2x − 4y = 2 are the same line, so infinitely many solutions (option 3).

The answer is the option whose system has many solution(s) ("one", "none", "many"). ``solve`` uses the determinant
and proportional rows; ``check`` matrix ranks."""

from fractions import Fraction

PARAMS = {'options': (((1, -2, 1), (1, 2, 1)), ((1, -2, 1), (2, -2, 2)), ((1, -2, 1), (2, -4, 2)), ((1, -2, 1), (2, -4, 4))), 'want': 'many'}
ANSWER = 3
VARIANTS = [{'options': (((1, -2, 1), (2, -4, 2)), ((1, -2, 1), (1, 2, 1)), ((1, -2, 1), (2, -2, 2)), ((1, -2, 1), (2, -4, 4)))}, {'options': (((1, -2, 1), (1, 2, 1)), ((1, -2, 1), (2, -2, 2)), ((1, -2, 1), (2, -4, 2)), ((1, -2, 1), (2, -4, 4))), 'want': 'none'}, {'options': (((1, -2, 1), (2, -2, 2)), ((1, -2, 1), (2, -4, 4)), ((1, -2, 1), (1, 2, 1)), ((1, -2, 1), (2, -4, 2)))}]


def solve(options=(((1, -2, 1), (1, 2, 1)), ((1, -2, 1), (2, -2, 2)), ((1, -2, 1), (2, -4, 2)), ((1, -2, 1), (2, -4, 4))), want='many'):
    def kind(sys_):
        (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in sys_)
        if a * e - b * d != 0:
            return "one"
        # parallel: same line exactly when the rows are proportional including the constants
        return "many" if a * f - c * d == 0 and b * f - c * e == 0 else "none"
    hits = [k for k, s in enumerate(options, 1) if kind(s) == want]
    assert len(hits) == 1
    return hits[0]


def check(options=(((1, -2, 1), (1, 2, 1)), ((1, -2, 1), (2, -2, 2)), ((1, -2, 1), (2, -4, 2)), ((1, -2, 1), (2, -4, 4))), want='many'):
    import numpy as np
    def kind(sys_):
        A = np.array([[float(sys_[0][0]), float(sys_[0][1])], [float(sys_[1][0]), float(sys_[1][1])]])
        M = np.array([list(map(float, sys_[0])), list(map(float, sys_[1]))])
        ra, rm = np.linalg.matrix_rank(A), np.linalg.matrix_rank(M)
        return "one" if ra == 2 else ("many" if ra == rm else "none")
    hits = [k for k, s in enumerate(options, 1) if kind(s) == want]
    return hits[0] if len(hits) == 1 else None
