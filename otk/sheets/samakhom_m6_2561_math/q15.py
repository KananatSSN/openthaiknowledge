"""ข้อ 15 — Aᵀ = −A gives Bᵀ = (I + A)⁻¹(I − A), and I + A, I − A change places freely: BᵀB = I, so k = 1.

The example is A = [0 a; −a 0], with B = (I + ``c``A)(I − ``d``A)⁻¹. ``check`` multiplies the matrices, and a 3 × 3 one for c = d = 1."""
from fractions import Fraction

PARAMS = {'a': 3, 'c': 1, 'd': 1}
ANSWER = 1
VARIANTS = [{'c': 2, 'a': 1}, {'d': 2}, {'a': 5, 'c': -1}]


def solve(a, c, d):
    return Fraction(1 + (c * a) ** 2, 1 + (d * a) ** 2)


def check(a, c, d):
    def scale(A):
        n = len(A)
        M = [[Fraction((i == j) - d * A[i][j]) for j in range(n)] + [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
        for k in range(n):
            r = next(i for i in range(k, n) if M[i][k])
            M[k], M[r] = M[r], M[k]
            M[k] = [v / M[k][k] for v in M[k]]
            for i in range(n):
                if i != k:
                    M[i] = [v - M[i][k] * w for v, w in zip(M[i], M[k])]
        left = [[(i == j) + c * A[i][j] for j in range(n)] for i in range(n)]
        B = [[sum(left[i][k] * M[k][n + j] for k in range(n)) for j in range(n)] for i in range(n)]
        P = [[sum(B[k][i] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        assert all(P[i][j] == (P[0][0] if i == j else 0) for i in range(n) for j in range(n))
        return P[0][0]
    if c == d == 1:
        assert scale(((0, 2, -1), (-2, 0, 4), (1, -4, 0))) == 1
    return scale(((0, a), (-a, 0)))
