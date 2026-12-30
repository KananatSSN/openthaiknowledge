"""ข้อ 82 — adj(2B⁻¹) = det(2B⁻¹)(2B⁻¹)⁻¹ = 2 · B/2 = B, so (A − I)B = I and det(A − I) = 1/4.

``check`` takes a B with this determinant and computes A; D is det B."""
from fractions import Fraction

PARAMS = {'D': 4}
ANSWER = 1 / 4
VARIANTS = [{'D': 2}]


def solve(D=4):
    # adj(2B⁻¹) = (4/D)B, so A = (D/4)(I + B⁻¹); for B = diag(1, 1, D)
    t = D / 4
    return (2 * t - 1) ** 2 * (t * (1 + 1 / D) - 1)


def check(D=4):
    def mul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def adj(M):
        def cof(i, j):
            a, b = [r for r in range(3) if r != i], [c for c in range(3) if c != j]
            return (-1) ** (i + j) * (M[a[0]][b[0]] * M[a[1]][b[1]] - M[a[0]][b[1]] * M[a[1]][b[0]])
        return [[cof(j, i) for j in range(3)] for i in range(3)]

    def det(M):
        return mul(M, adj(M))[0][0]

    def inv(M):
        d = Fraction(det(M))
        return [[v / d for v in r] for r in adj(M)]
    # diag(1, 1, D) turned by a matrix of determinant 1
    P = [[1, 2, 0], [0, 1, 3], [0, 0, 1]]
    B = mul(mul(P, [[1, 0, 0], [0, 1, 0], [0, 0, D]]), inv(P))
    assert det(B) == D
    right = [[B[i][j] + (i == j) for j in range(3)] for i in range(3)]
    A = mul(right, inv(adj([[2 * v for v in r] for r in inv(B)])))
    return float(det([[A[i][j] - (i == j) for j in range(3)] for i in range(3)]))
