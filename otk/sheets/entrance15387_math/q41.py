"""ข้อ 41 — B⁻¹ = A, det A = −6 and det(adj A) = (det A)².

``check`` writes the adjugate out."""
PARAMS = {'c': -1}                              # the entry a₁₃
ANSWER = 36
VARIANTS = [{'c': 1}, {'c': 2}]


def solve(c=-1):
    return (3 * c - 3) ** 2


def check(c=-1):
    A = ((1, 2, c), (2, 1, 1), (-1, 1, 0))

    def det(M):
        return sum(M[0][j] * (M[1][(j + 1) % 3] * M[2][(j + 2) % 3] - M[1][(j + 2) % 3] * M[2][(j + 1) % 3]) for j in range(3))
    adj = [[A[(j + 1) % 3][(i + 1) % 3] * A[(j + 2) % 3][(i + 2) % 3] - A[(j + 1) % 3][(i + 2) % 3] * A[(j + 2) % 3][(i + 1) % 3]
            for j in range(3)] for i in range(3)]
    return det(adj)
