"""ข้อ 7 — A² = I, so x = −1. ก: det(A − I) = 0. ข: A² − I − B = −B and det(−B) = det B = det Bᵗ for 2 × 2. Both are right.

``diag`` is the diagonal of A (opposite numbers), and the B on the left of ข is multiplied by k. ``check`` finds x by trial and
tests several B."""
PARAMS = {'diag': (1, -1), 'k': 1}
ANSWER = 'กข'
VARIANTS = [{'diag': (2, -2)}, {'k': 2}, {'diag': (2, -2), 'k': 3}]


def solve(diag, k):
    x = -diag[0] ** 2
    return ('ก' if (diag[0] + x) * (diag[1] + x) == 0 else '') + ('ข' if k * k == 1 else '') or 'ไม่มี'


def check(diag, k):
    det = lambda M: M[0][0] * M[1][1] - M[0][1] * M[1][0]
    A = ((diag[0], -2), (0, diag[1]))
    sq = [[sum(A[i][t] * A[t][j] for t in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    plus = lambda M, x: [[M[i][j] + x * (i == j) for j in (0, 1)] for i in (0, 1)]
    roots = [x for x in range(-50, 51) if det(plus(sq, x)) == 0]
    assert len(roots) == 1
    left = plus(sq, roots[0])
    second = all(det([[left[i][j] - k * B[i][j] for j in (0, 1)] for i in (0, 1)]) == det(list(zip(*B)))
                 for B in (((1, 2), (3, 4)), ((0, 5), (-2, 7)), ((3, 1), (1, 1))))
    return ('ก' if det(plus(A, roots[0])) == 0 else '') + ('ข' if second else '') or 'ไม่มี'
