"""ข้อ 7 — (4I − A)(A − I) = 2I has corners −ab = 2, so ab = −2 and det A = 6. det(3A²AᵗA⁻¹) = 9·6² = 324: only ข.

The 2 before the inverse is ``k``; ``claims`` are 2 and 324. ``check`` picks a, finds b and works with the matrices."""
from fractions import Fraction

PARAMS = {'k': 2, 'claims': (2, 324)}
ANSWER = 'ข'
VARIANTS = [{'claims': (-2, 324)}, {'k': 1}, {'k': 1, 'claims': (-1, 225)}]


def solve(k, claims):
    return ('ก' if -k == claims[0] else '') + ('ข' if 9 * (4 + k) ** 2 == claims[1] else '') or 'ไม่มี'


def check(k, claims):
    mul = lambda X, Y: [[sum(X[i][t] * Y[t][j] for t in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    det = lambda X: X[0][0] * X[1][1] - X[0][1] * X[1][0]

    def inv(X):
        d = Fraction(det(X))
        return [[X[1][1] / d, -X[0][1] / d], [-X[1][0] / d, X[0][0] / d]]
    out = set()
    for a in (1, 2, -3):
        for n in range(-40, 41):
            b = Fraction(n, 6)
            if n == 0:
                continue
            A = [[1, a], [b, 4]]
            left = inv([[0, a], [b, 3]])
            if [[k * v for v in row] for row in left] == [[3, -a], [-b, 0]]:
                M = mul(mul(mul(A, A), list(zip(*A))), inv(A))
                out.add((a * b, det([[3 * v for v in row] for row in M])))
    assert len(out) == 1
    return ''.join(n for n, f, c in zip('กข', out.pop(), claims) if f == c) or 'ไม่มี'
