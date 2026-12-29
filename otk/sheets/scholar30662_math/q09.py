"""ข้อ 9 — A²⁵ = [[1, 100], [0, 1]]; X = B⁻¹AB, so X²⁵ = B⁻¹A²⁵B = [[−1399, 400], [−4900, 1401]].

``check`` multiplies the powers out."""
PARAMS = {'n': 25}
ANSWER = '(1) [[1, 100], [0, 1]]; (2) [[−1399, 400], [−4900, 1401]]'
VARIANTS = [{'n': 10}]


def show(M, N):
    return f'(1) {[list(r) for r in M]}; (2) {[list(r) for r in N]}'.replace('-', '−')


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]


def solve(n=25):
    # I + 4n·B⁻¹EB with E = [[0, 1], [0, 0]]
    k = 4 * n
    return show([[1, k], [0, 1]], [[1 - 14 * k, 4 * k], [-49 * k, 1 + 14 * k]])


def check(n=25):
    A, B, inverse = [[1, 4], [0, 1]], [[3, -1], [7, -2]], [[-2, 1], [-7, 3]]
    X = mul(inverse, mul(A, B))
    assert mul(B, X) == mul(A, B)
    P, Q = A, X
    for _ in range(n - 1):
        P, Q = mul(P, A), mul(Q, X)
    return show(P, Q)
