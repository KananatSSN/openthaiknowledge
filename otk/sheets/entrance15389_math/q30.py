"""ข้อ 30 — det(A² + A) is det(A + I) det A, and det(A + I) is not det A + 1.

``check`` tests the statements on many matrices."""
from itertools import product

PARAMS = {'third': 'det + 1'}                   # or det(A + I)
ANSWER = '3'
VARIANTS = [{'third': 'det(A + I)'}]


def solve(third='det + 1'):
    return '3' if third == 'det + 1' else 'ไม่มี'


def check(third='det + 1'):
    left = {1, 2, 3, 4}

    def det(M):
        return M[0] * M[3] - M[1] * M[2]

    def mul(M, N):
        return (M[0] * N[0] + M[1] * N[2], M[0] * N[1] + M[1] * N[3], M[2] * N[0] + M[3] * N[2], M[2] * N[1] + M[3] * N[3])
    for A in product(range(-2, 3), repeat=4):
        a, b, c, d = A
        D, sq, adj = det(A), mul(A, A), (d, -b, -c, a)
        third_side = (D + 1 if third == 'det + 1' else det((a + 1, b, c, d + 1))) * D
        truth = (det(mul(A, (a, c, b, d))) == det(sq), all(det(tuple(k * x for x in A)) ** 2 == k ** 4 * det(sq) for k in (-2, 3)),
                 det(tuple(x + y for x, y in zip(sq, A))) == third_side, mul(A, adj) == mul(adj, A) == (D, 0, 0, D))
        left &= {i for i, t in enumerate(truth, 1) if t}
    return ', '.join(str(i) for i in (1, 2, 3, 4) if i not in left) or 'ไม่มี'
