"""ข้อ 8 — R₂ + 2R₁ and R₃ − R₁ give a = 5, b = 6 and c = −1, with sum 10.

``check`` solves the first system and puts the solution into the second."""
from fractions import Fraction

PARAMS = {'rhs': (5, -4, 4)}
ANSWER = 10
VARIANTS = [{'rhs': (1, 2, 3)}, {'rhs': (0, 7, -2)}, {'rhs': (-3, 5, 1)}]


def solve(rhs=(5, -4, 4)):
    u, v, w = rhs
    return u + (v + 2 * u) + (w - u)


def check(rhs=(5, -4, 4)):
    M = [[1, -2, 2], [-2, 3, -1], [1, -2, 1]]

    def det(m):
        return sum(m[0][i] * (m[1][(i + 1) % 3] * m[2][(i + 2) % 3] - m[1][(i + 2) % 3] * m[2][(i + 1) % 3])
                   for i in range(3))
    x, y, z = (Fraction(det([[rhs[i] if j == k else M[i][j] for j in range(3)] for i in range(3)]), det(M))
               for k in range(3))
    return (x - 2 * y + 2 * z) + (-y + 3 * z) - z
