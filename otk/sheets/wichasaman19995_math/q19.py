"""ข้อ 19 — the two Cramer numerators give A = [1 −1 3; 2 1 −1; 1 1 1] (det 8) and B = (0, 1, 2); the
numerator for z is 4, so z = 1/2.

The answer is z. ``check`` solves the system by Gaussian elimination."""

from fractions import Fraction

PARAMS = {'col1': (1, 2, 1), 'col2': (-1, 1, 1), 'col3': (3, -1, 1), 'rhs': (0, 1, 2)}
ANSWER = Fraction(1, 2)
VARIANTS = [{'rhs': (4, 1, 3)}, {'col1': (2, 0, 1)}, {'col3': (1, 1, -2), 'rhs': (5, -1, 0)}]


def _det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def solve(col1=(1, 2, 1), col2=(-1, 1, 1), col3=(3, -1, 1), rhs=(0, 1, 2)):
    rows = lambda *cols: [list(r) for r in zip(*cols)]
    return Fraction(_det3(rows(col1, col2, rhs)), _det3(rows(col1, col2, col3)))


def check(col1=(1, 2, 1), col2=(-1, 1, 1), col3=(3, -1, 1), rhs=(0, 1, 2)):
    m = [[Fraction(v) for v in row] for row in zip(col1, col2, col3, rhs)]
    for i in range(3):
        piv = next(r for r in range(i, 3) if m[r][i] != 0)
        m[i], m[piv] = m[piv], m[i]
        for r in range(3):
            if r != i:
                f = m[r][i] / m[i][i]
                m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return m[2][3] / m[2][2]
