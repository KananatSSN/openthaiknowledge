"""ข้อ 21 — the determinant is (x + 2)(x² + x + 1), zero only at x = −2; swap and change signs in B.

``check`` tries whole x and multiplies B by the adjugate."""
PARAMS = {'c': 2, 'd': 3}
ANSWER = '3, 1, 4, -2'
VARIANTS = [{'d': 5}, {'c': 3}]


def solve(c=2, d=3):
    x = -c
    return ', '.join(map(str, (d, -(x + 1), -2 * x, x)))


def check(c=2, d=3):
    def det(x):
        A = [[x + c, x, x + 1], [0, x, x + 1], [x + 1, -1, x]]
        return sum(A[0][i] * (A[1][(i + 1) % 3] * A[2][(i + 2) % 3] - A[1][(i + 2) % 3] * A[2][(i + 1) % 3])
                   for i in range(3))
    x, = [x for x in range(-50, 51) if det(x) == 0]
    B = (x, x + 1, 2 * x, d)
    size = B[0] * B[3] - B[1] * B[2]
    span = range(-12, 13)
    # rows of the adjugate, found from adj(B)·B = det(B)·I
    top = next((p, q) for p in span for q in span if p * B[0] + q * B[2] == size and p * B[1] + q * B[3] == 0)
    low = next((p, q) for p in span for q in span if p * B[0] + q * B[2] == 0 and p * B[1] + q * B[3] == size)
    return ', '.join(map(str, (*top, *low)))
