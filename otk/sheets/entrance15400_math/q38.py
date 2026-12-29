"""ข้อ 38 — c in row i and column j is the entry of AB in row j and column i.

``check`` multiplies two matrices of different numbers."""
PARAMS = {'transpose': True}
ANSWER = '1'
VARIANTS = [{'transpose': False}]


def solve(transpose=True):
    return '1' if transpose else '2'


def check(transpose=True):
    A, B = ((2, 3), (5, 7)), ((11, 13), (17, 19))
    P = [[sum(x * y for x, y in zip(r, c)) for c in zip(*B)] for r in A]
    C = [list(r) for r in zip(*P)] if transpose else P
    opts = (lambda i, j: A[j][0] * B[0][i] + A[j][1] * B[1][i], lambda i, j: A[i][0] * B[0][j] + A[i][1] * B[1][j],
            lambda i, j: A[0][j] * B[i][0] + A[1][j] * B[i][1], lambda i, j: A[0][i] * B[j][0] + A[1][i] * B[j][1])
    return ', '.join(str(k) for k, o in enumerate(opts, 1) if all(o(i, j) == C[i][j] for i in (0, 1) for j in (0, 1)))
