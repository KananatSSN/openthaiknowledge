"""ข้อ 15 — the root sum −b/a = −25/6 gives b = 25a/6; with the root −1/3, P(−1) = 60 and 13d − 4c − 40e = 55 the conditions are
linear in a, c, d, e, and eliminating c and d leaves e free with a = −6.

The answer is a. ``solve`` eliminates with exact fractions; ``check`` sets e = 0 and solves the linear system with numpy."""

from fractions import Fraction

PARAMS = {'sumr': (-25, 6), 'root': (-1, 3), 'pm1': 60, 'lin': (13, -4, -40, 55)}
ANSWER = -6
VARIANTS = [{'pm1': 70}, {'lin': (13, -4, -40, 60)}, {'sumr': (-13, 6)}]
TOL = 1e-6
NOTE = 'a does not depend on e, so the check fixes e = 0.'


def solve(sumr=(-25, 6), root=(-1, 3), pm1=60, lin=(13, -4, -40, 55)):
    s = Fraction(*sumr)
    r = Fraction(*root)
    # unknowns a, c, d, e with b = -s a; equations are linear: solve by elimination on symbolic a
    # P(r) = 0: a r^4 - s a r^3 + c r^2 + d r + e = 0
    # P(-1) = pm1: a + s a + c - d + e = pm1
    # lin: l0 d + l1 c + l2 e = l3
    l0, l1, l2, l3 = lin
    rows = [[r ** 4 - s * r ** 3, r * r, r, Fraction(1), Fraction(0)],
            [1 + s, Fraction(1), Fraction(-1), Fraction(1), Fraction(pm1)],
            [Fraction(0), Fraction(l1), Fraction(l0), Fraction(l2), Fraction(l3)]]
    # eliminate c and d, keep a and e
    def elim(M, col):
        piv = next(i for i, row in enumerate(M) if row[col] != 0)
        P = M[piv]
        out = []
        for i, row in enumerate(M):
            if i != piv:
                f = row[col] / P[col]
                out.append([x - f * y for x, y in zip(row, P)])
        return out
    M = elim(elim(rows, 1), 2)
    (ka, _, _, ke, kr), = M
    assert ke == 0
    v = kr / ka
    return int(v) if v.denominator == 1 else float(v)


def check(sumr=(-25, 6), root=(-1, 3), pm1=60, lin=(13, -4, -40, 55)):
    import numpy as np
    s = sumr[0] / sumr[1]
    r = root[0] / root[1]
    l0, l1, l2, l3 = lin
    # unknowns a, c, d with e = 0 (a does not depend on e)
    M = np.array([[r ** 4 - s * r ** 3, r * r, r], [1 + s, 1.0, -1.0], [0.0, float(l1), float(l0)]])
    a, c, d = np.linalg.solve(M, np.array([0.0, float(pm1), float(l3)]))
    v = float(a)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
