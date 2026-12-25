"""ข้อ 18 — the vertex is (2, 3) and (y − 3)² = 4(x − 2) passes through (3, 5): y² − 4x − 6y + 17 = 0.

The vertex lies on my = nx (``line`` = (m, n)) and on y = ``axis``. The answer is (D, E, F) of y² + Dx + Ey + F = 0.
``check`` solves for D, E, F from the vertex, the point and its mirror image."""
from fractions import Fraction

PARAMS = {'line': (2, 3), 'axis': 3, 'via': (3, 5)}
ANSWER = (-4, -6, 17)
VARIANTS = [{'via': (4, 7)}, {'line': (1, 1), 'axis': -2, 'via': (1, 1)}, {'axis': 6, 'via': (2, 2)}]


def solve(line, axis, via):
    h = Fraction(line[0] * axis, line[1])
    p = Fraction((via[1] - axis) ** 2) / (via[0] - h)
    return -p, -2 * axis, axis * axis + p * h


def check(line, axis, via):
    h = Fraction(line[0] * axis, line[1])
    pts = ((h, axis), via, (via[0], 2 * axis - via[1]))
    M = [[Fraction(x), Fraction(y), Fraction(1), Fraction(-y * y)] for x, y in pts]
    for i in range(3):
        k = next(r for r in range(i, 3) if M[r][i] != 0)
        M[i], M[k] = M[k], M[i]
        M[i] = [x / M[i][i] for x in M[i]]
        for r in range(3):
            if r != i:
                M[r] = [x - M[r][i] * y for x, y in zip(M[r], M[i])]
    return tuple(row[3] for row in M)
