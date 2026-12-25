"""ข้อ 7 — (det A)³ = 0, so A has no inverse; (I − A)(I + A + A²) = I, so det(I − A) ≠ 0. Both are right.

``inverse`` and ``zero`` are the claims "A has an inverse" and "det(I − A) = 0", both denied in print. The answer is (1, 2). ``check`` uses
a matrix N with N³ = 0 seen in other bases."""
PARAMS = {'inverse': False, 'zero': False}
ANSWER = (True, True)
VARIANTS = [{'inverse': True}, {'zero': True}, {'inverse': True, 'zero': True}]


def solve(inverse, zero):
    # the eigenvalues of A are 0, those of I − A are 1
    det_a, det_rest = 0 ** 3, (1 - 0) ** 3
    return (det_a != 0) == inverse, (det_rest == 0) == zero


def check(inverse, zero):
    def mul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def det(M):
        (a, b, c), (d, e, f), (g, h, i) = M
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    ones, twos = set(), set()
    for s in range(1, 5):
        P, Q = [[1, 0, 0], [s, 1, 0], [0, s, 1]], [[1, 0, 0], [-s, 1, 0], [s * s, -s, 1]]
        A = mul(mul(P, [[0, s, 1], [0, 0, 2], [0, 0, 0]]), Q)
        square = mul(A, A)
        assert any(map(any, square)) and not any(map(any, mul(square, A)))
        ones.add((det(A) != 0) == inverse)
        twos.add((det([[(i == j) - A[i][j] for j in range(3)] for i in range(3)]) == 0) == zero)
    return ones == {True}, twos == {True}
