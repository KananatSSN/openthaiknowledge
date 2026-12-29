"""ข้อ 42 — P = 3x + (x − 2)³(4x − 3) has remainder 2x on division by (x − 1)²; −27 + 66 = 39.

``check`` solves the five conditions on the coefficients; r is the multiple of x in the first remainder."""
from fractions import Fraction

PARAMS = {'r': 2}
ANSWER = 39
VARIANTS = [{'r': 1}]


def solve(r=2):
    p = 12 - 4 * r
    q = 3 - r - p
    return (q - 6 * p) + (-6 * q + 12 * p)


def check(r=2):
    # P(1) = r, P'(1) = r, P(2) = 6, P'(2) = 3, P''(2) = 0; coefficients from x⁰ to x⁴
    rows = [[1, 1, 1, 1, 1, r], [0, 1, 2, 3, 4, r], [1, 2, 4, 8, 16, 6], [0, 1, 4, 12, 32, 3], [0, 0, 2, 12, 48, 0]]
    rows = [[Fraction(x) for x in row] for row in rows]
    for i in range(5):
        k = next(j for j in range(i, 5) if rows[j][i])
        rows[i], rows[k] = rows[k], rows[i]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for j in range(5):
            if j != i:
                rows[j] = [x - rows[j][i] * y for x, y in zip(rows[j], rows[i])]
    return rows[3][5] + rows[2][5]
