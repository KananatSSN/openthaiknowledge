"""ข้อ 20 — A² = A, so (I + 9A)⁹⁹ = I + (10⁹⁹ − 1)A and k is 99 nines: 891.

``c`` and ``n`` are the 9 and 99. ``check`` multiplies the matrices."""
PARAMS = {'c': 9, 'n': 99}
ANSWER = 891
VARIANTS = [{'c': 1, 'n': 10}, {'n': 5}, {'c': 4, 'n': 7}]


def solve(c, n):
    return sum(map(int, str((1 + c) ** n - 1)))


def check(c, n):
    def times(P, Q):
        return [[sum(P[i][k] * Q[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    A = [[2, 1], [-2, -1]]
    M = [[1 + 2 * c, c], [-2 * c, 1 - c]]
    out = [[1, 0], [0, 1]]
    for _ in range(n):
        out = times(out, M)
    B = times(A, A)
    k = out[0][1] // B[0][1]
    assert out == [[(i == j) + k * B[i][j] for j in range(2)] for i in range(2)]
    return sum(map(int, str(k)))
