"""ข้อ 8 — Comparing entries gives X⁻¹ = [[0, 3], [−1, 3]] with a = 3, b = −1, c = 9, so X = [[1, −1], [1/3, 0]].

``check`` multiplies P X⁻¹ Q and tests the pattern of R; the variant doubles the entries 1 and −6."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = '[[1, −1], [1/3, 0]]'
VARIANTS = [{'k': 2}]


def inverse(M):
    (a, b), (c, d) = M
    det = Fraction(a * d - b * c)
    return ((d / det, -b / det), (-c / det, a / det))


def solve(k=1):
    # X⁻¹ = [[p, q], [r, s]]: row 1 gives 2r + s = k, 3r − s = −6k; row 3 gives p = 0, c = 3q; row 2 gives 2s − q = s
    r = Fraction(k - 6 * k, 5)
    s = k - 2 * r
    X = inverse(((0, s), (r, s)))
    return '[' + ', '.join(f'[{u}, {v}]' for u, v in X).replace('-', '−') + ']'


def check(k=1):
    P, Q = ((0, 1), (-1, 2), (3, 0)), ((2, 0, 3), (1, 1, -1))
    hits = []
    for p in range(-8, 9):
        for q in range(-8, 9):
            for r in range(-8, 9):
                for s in range(-8, 9):
                    if 2 * r + s != k or 3 * r - s != -6 * k or p * s == q * r:
                        continue
                    Y = ((p, q), (r, s))
                    PY = [[sum(P[i][m] * Y[m][j] for m in (0, 1)) for j in (0, 1)] for i in range(3)]
                    R = [[sum(PY[i][m] * Q[m][j] for m in (0, 1)) for j in range(3)] for i in range(3)]
                    c = R[2][0]
                    if R[0][1] == R[1][1] and R[1][2] == R[2][2] == -c and R[2][1] == c:
                        hits.append(inverse(Y))
    assert len(hits) == 1
    return '[' + ', '.join(f'[{u}, {v}]' for u, v in hits[0]).replace('-', '−') + ']'
