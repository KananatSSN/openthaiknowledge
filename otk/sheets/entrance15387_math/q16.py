"""ข้อ 16 — 5 − x²(6 − x) = (x − 1)(x² − 5x − 5).

``check`` puts the members of each option in the matrix."""
from math import sqrt

PARAMS = {'e': 5}                               # the corner entry
ANSWER = '1'
VARIANTS = [{'e': 8}]


def _sets():
    return ((1, (5 + 3 * sqrt(5)) / 2, (5 - 3 * sqrt(5)) / 2), (1, 5 + 3 * sqrt(3), 5 - 3 * sqrt(3)),
            (1, (3 + sqrt(5)) / 4, (3 - sqrt(5)) / 4), (1, 3 + sqrt(5), 3 - sqrt(5)))


def solve(e=5):
    return ', '.join(str(i) for i, s in enumerate(_sets(), 1) if all(abs(x ** 3 - 6 * x * x + e) < 1e-9 for x in s)) or 'ไม่มี'


def check(e=5):
    def det(x):
        M = ((1, 0, -x * x), (2, 1, 0), (x, 3, e))
        return sum(M[0][j] * (M[1][(j + 1) % 3] * M[2][(j + 2) % 3] - M[1][(j + 2) % 3] * M[2][(j + 1) % 3]) for j in range(3))
    return ', '.join(str(i) for i, s in enumerate(_sets(), 1) if all(abs(det(x)) < 1e-9 for x in s)) or 'ไม่มี'
