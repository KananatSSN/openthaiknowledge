"""ข้อ 32 — The equation in t = n² has roots 4, 16, 36, 64; comparing the t³ coefficients, x² + y² + z² + w² = 120 − 84 = 36.

``check`` solves the four linear equations."""
from fractions import Fraction

PARAMS = {'last': 8}
ANSWER = 36
VARIANTS = [{'last': 10}]


def solve(last=8):
    return 4 + 16 + 36 + last ** 2 - (1 + 9 + 25 + 49)


def check(last=8):
    rows = [[Fraction(1, n * n - k * k) for k in (1, 3, 5, 7)] + [Fraction(1)] for n in (2, 4, 6, last)]
    for i in range(4):
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for j in range(4):
            if j != i:
                rows[j] = [x - rows[j][i] * y for x, y in zip(rows[j], rows[i])]
    squares = [r[4] for r in rows]
    assert min(squares) >= 0
    return sum(squares)
