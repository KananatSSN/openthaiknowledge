"""ข้อ 7 — det A = −x² − 2x − 2 > −10 gives −4 < x < 2: five whole numbers.

``check`` evaluates the determinant for many x; b is the bound."""
from math import ceil, sqrt

PARAMS = {'b': -10}
ANSWER = 5
VARIANTS = [{'b': -26}]


def solve(b=-10):
    # (x + 1)² < −1 − b
    return 2 * (ceil(sqrt(-1 - b)) - 1) + 1


def check(b=-10):
    def det(m):
        return sum(m[0][k] * (m[1][(k + 1) % 3] * m[2][(k + 2) % 3] - m[1][(k + 2) % 3] * m[2][(k + 1) % 3]) for k in range(3))
    return sum(det([[x * x, -x, 1], [-x, 2, 1], [1, 1, 0]]) > b for x in range(-100, 101))
