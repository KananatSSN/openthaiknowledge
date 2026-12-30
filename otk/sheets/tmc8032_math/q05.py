"""ข้อ 5 — Without row 3 and column 4 the last row is zero: the minor is 0.

``check`` expands with permutations; i and j are the row and the column removed."""
from itertools import permutations

PARAMS = {'i': 3, 'j': 4}
ANSWER = 0
VARIANTS = [{'i': 4, 'j': 4}]


def solve(i=3, j=4):
    # the rest of a triangular matrix is triangular
    diagonal = [1, 2, 3, 6]
    if i == j:
        diagonal.pop(i - 1)
        return diagonal[0] * diagonal[1] * diagonal[2]
    return 0


def check(i=3, j=4):
    A = [[1, 2, 3, 4], [0, 2, 3, 4], [0, 0, 3, 4], [0, 0, 0, 6]]
    m = [[v for k, v in enumerate(row, 1) if k != j] for r, row in enumerate(A, 1) if r != i]
    total = 0
    for p in permutations(range(3)):
        sign = (-1) ** sum(p[a] > p[b] for a in range(3) for b in range(a + 1, 3))
        total += sign * m[0][p[0]] * m[1][p[1]] * m[2][p[2]]
    return total
