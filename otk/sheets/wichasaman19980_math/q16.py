"""ข้อ 16 — det B = −3 det A (row swap, row × 3), det C = 0, and det(A + C) = 2 det A, so only ข holds.

The answer lists the true statements for a sample A with det A ≠ 0. ``check`` builds B and C and
expands every determinant."""

PARAMS = {'A': ((2, 1, 0), (1, 3, 1), (0, 1, 4))}
ANSWER = 'ข'
VARIANTS = [{'A': ((1, 2, 3), (0, 1, 4), (5, 6, 0))}, {'A': ((1, 2, 3), (4, 5, 6), (7, 8, 9))},
            {'A': ((0, 1, 0), (1, 0, 0), (0, 0, 1))}]


def det(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def solve(A=((2, 1, 0), (1, 3, 1), (0, 1, 4))):
    d = det(A)
    # A + C has rows 2a, b, c + 3b, so its determinant is 2d; C has a zero row.
    truth = {'ก': -3 * d == 3 * d, 'ข': True, 'ค': 2 * d == d + 0}
    return ', '.join(k for k, t in truth.items() if t)


def check(A=((2, 1, 0), (1, 3, 1), (0, 1, 4))):
    a, b, c = A
    B = (b, a, tuple(3 * v for v in c))
    C = (a, (0, 0, 0), tuple(3 * v for v in b))
    AC = tuple(tuple(sum(A[i][k] * C[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    plus = tuple(tuple(x + y for x, y in zip(r, s)) for r, s in zip(A, C))
    truth = {'ก': det(B) == 3 * det(A), 'ข': det(AC) == 0, 'ค': det(plus) == det(A) + det(C)}
    return ', '.join(k for k, t in truth.items() if t)
