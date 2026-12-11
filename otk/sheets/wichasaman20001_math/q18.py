"""ข้อ 18 — row-equivalent augmented matrices have the same solution: z = 5, y = −3, x = 3 − 2(−3) − 5 = 4. Each row of A then
gives its unknown: 4a − 6 + 5 = 3 (a = 1), 4b − 5 = 3 (b = 2), 4c − 6 − 10 = −4 (c = 3), and det A = 8.

The answer is det A. ``solve`` back-substitutes and expands along the first column; ``check`` searches
a, b, c over a grid of small fractions and takes det by the permutation formula."""

from fractions import Fraction
from itertools import permutations

PARAMS = {'rows': ((None, 2, 1, 3), (None, 0, -1, 3), (None, 2, -2, -4)),
          'reduced': ((1, 2, 1, 3), (0, 1, 0, -3), (0, 0, 1, 5))}
ANSWER = 8
VARIANTS = [{'reduced': ((1, 2, 1, 3), (0, 1, 0, -1), (0, 0, 1, 2))},
            {'reduced': ((1, 0, 0, 2), (0, 1, 0, 1), (0, 0, 1, -1))},
            {'rows': ((None, 1, 1, 4), (None, 3, 0, 5), (None, -1, 2, 7)), 'reduced': ((1, 0, 0, 1), (0, 1, 0, 2), (0, 0, 1, 3))}]


def _solution(reduced):
    z = Fraction(reduced[2][3], reduced[2][2])
    y = (reduced[1][3] - reduced[1][2] * z) / reduced[1][1]
    x = (reduced[0][3] - reduced[0][1] * y - reduced[0][2] * z) / reduced[0][0]
    return x, y, z


def solve(rows=PARAMS['rows'], reduced=PARAMS['reduced']):
    x, y, z = _solution(reduced)
    col = [(r[3] - r[1] * y - r[2] * z) / x for r in rows]
    m = [[col[i], rows[i][1], rows[i][2]] for i in range(3)]
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[1][0] * (m[0][1] * m[2][2] - m[0][2] * m[2][1])
            + m[2][0] * (m[0][1] * m[1][2] - m[0][2] * m[1][1]))


def check(rows=PARAMS['rows'], reduced=PARAMS['reduced']):
    x, y, z = _solution(reduced)
    col = []
    for r in rows:
        grid = {Fraction(k, q) for q in range(1, 13) for k in range(-12 * q, 12 * q + 1)}
        hits = [t for t in grid if t * x + r[1] * y + r[2] * z == r[3]]
        assert len(hits) == 1
        col.append(hits[0])
    m = [[col[i], rows[i][1], rows[i][2]] for i in range(3)]
    total = 0
    for p in permutations(range(3)):
        sign = (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
        total += sign * m[0][p[0]] * m[1][p[1]] * m[2][p[2]]
    return total
