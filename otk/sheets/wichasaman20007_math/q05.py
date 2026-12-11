"""ข้อ 5 — the echelon form gives z = 2, y = 5 − 3·2 = −1, x = 9 + 2(−1) − 3·2 = 1; then c = 2x − 5y + 5z = 17.

Row operations keep the solution, so the echelon right side ``e`` fixes (x, y, z). ``check`` solves the triangular
system by Cramer's rule instead of back substitution."""
from fractions import Fraction

U = ((1, -2, 3), (0, 1, 3), (0, 0, 1))
ROW3 = (2, -5, 5)
PARAMS = {'e': (9, 5, 2)}
ANSWER = 17
VARIANTS = [{'e': (0, 0, 1)}, {'e': (4, -2, 3)}, {'e': (1, 1, 1)}]


def solve(e=(9, 5, 2)):
    z = e[2]
    y = e[1] - 3 * z
    x = e[0] + 2 * y - 3 * z
    return ROW3[0] * x + ROW3[1] * y + ROW3[2] * z


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def check(e=(9, 5, 2)):
    D = det3(U)
    sol = [Fraction(det3([[e[i] if k == j else U[i][k] for k in range(3)] for i in range(3)]), D) for j in range(3)]
    return sum(r * s for r, s in zip(ROW3, sol))
