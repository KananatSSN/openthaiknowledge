"""ข้อ 11 — det A = 2(5 − 6) = −2 and det(2I₃) = 8, so det B = −4.

``check`` finds B column by column."""
from fractions import Fraction

PARAMS = {'k': 2, 'corner': 2}
ANSWER = -4
VARIANTS = [{'k': 3}, {'corner': 4}, {'k': -1, 'corner': 5}]


def solve(k=2, corner=2):
    return Fraction(k ** 3, (1 * 5 - 2 * 3) * corner)


def check(k=2, corner=2):
    A = [[1, 2, 0], [3, 5, 0], [0, 0, corner]]
    rows = [[Fraction(v) for v in A[i]] + [Fraction(k * (i == j)) for j in range(3)] for i in range(3)]
    for i in range(3):
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for j in range(3):
            if j != i:
                rows[j] = [v - rows[j][i] * w for v, w in zip(rows[j], rows[i])]
    (a, b, c), (d, e, f), (g, h, i) = (r[3:] for r in rows)
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
