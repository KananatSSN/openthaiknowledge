"""ข้อ 12 — A + I is singular when −1 is an eigenvalue: possible only for A³ = A, for example A = −I.

``check`` tests diagonal, block and nilpotent matrices of each kind; m is the number added to A on the diagonal."""
PARAMS = {'m': 1}
ANSWER = '4'
VARIANTS = [{'m': -1}]


def solve(m=1):
    # the eigenvalue −m must satisfy t³ = 0, 1, −t, t
    t = -m
    return ', '.join(k for k, ok in (('1', t ** 3 == 0), ('2', t ** 3 == 1), ('3', t ** 3 == -t), ('4', t ** 3 == t)) if ok)


def check(m=1):
    def mul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def det(M):
        (a, b, c), (p, q, r), (x, y, z) = M
        return a * (q * z - r * y) - b * (p * z - r * x) + c * (p * y - q * x)
    unit = [[int(i == j) for j in range(3)] for i in range(3)]
    base = [[[a, 0, 0], [0, b, 0], [0, 0, c]] for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)]
    base += [[[0, 1, 0], [0, 0, 1], [0, 0, 0]], [[0, 1, 0], [0, 0, 1], [1, 0, 0]], [[0, -1, 0], [1, 0, 0], [0, 0, 0]]]
    P, Q = [[1, 2, 0], [0, 1, 3], [0, 0, 1]], [[1, -2, 6], [0, 1, -3], [0, 0, 1]]
    base += [mul(mul(P, A), Q) for A in base]
    rules = {'1': lambda A: [[0] * 3] * 3, '2': lambda A: unit, '3': lambda A: [[-v for v in r] for r in A], '4': lambda A: A}
    bad = []
    for k, right in rules.items():
        found = [A for A in base if mul(A, mul(A, A)) == right(A)]
        assert found
        if any(det([[A[i][j] + m * unit[i][j] for j in range(3)] for i in range(3)]) == 0 for A in found):
            bad.append(k)
    return ', '.join(bad)
