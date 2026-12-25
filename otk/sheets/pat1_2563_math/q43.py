"""ข้อ 43 — det(adj A) = (det A)² = 49 = −x² + 6x + 40 gives x = 3, so det(x adj A) = 27 · 49 = 1323.

``d`` is det A and x is the positive root. ``check`` reads the quadratic off three values of the determinant and expands
det(x adj A) entry by entry."""
import math

PARAMS = {'d': -7}
ANSWER = 1323
VARIANTS = [{'d': 6}, {'d': 5}, {'d': -2}]


def solve(d):
    x = 3 + math.sqrt(49 - d * d)
    return x ** 3 * d * d


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def check(d):
    adj = lambda x: [[-4, -1, x], [-2, x, -2], [1, -5, 1]]
    y0, y1, y2 = (det3(adj(x)) - d * d for x in (0, 1, -1))
    a, b = (y1 + y2) / 2 - y0, (y1 - y2) / 2
    x = max((-b + s * math.sqrt(b * b - 4 * a * y0)) / (2 * a) for s in (1, -1))
    return det3([[x * v for v in row] for row in adj(x)])
