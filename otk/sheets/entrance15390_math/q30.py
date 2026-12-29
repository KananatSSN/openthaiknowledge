"""ข้อ 30 — 4 · (−2)³ · (−2) · (−12) with det A = −2 and det(A + Aᵗ) = −12.

``check`` multiplies the matrices out."""
PARAMS = {'k': -2}
ANSWER = -768
VARIANTS = [{'k': 1}, {'k': 3}]


def solve(k=-2):
    return k ** 2 * (-2) ** 4 * -12


def check(k=-2):
    A, T = ((-1, 1), (3, -1)), ((-1, 3), (1, -1))

    def mul(P, Q):
        return tuple(tuple(sum(P[i][t] * Q[t][j] for t in (0, 1)) for j in (0, 1)) for i in (0, 1))
    S = tuple(tuple(a + b for a, b in zip(p, q)) for p, q in zip(A, T))
    M = mul(mul(mul(mul(A, A), A), T), S)
    return k * M[0][0] * k * M[1][1] - k * M[0][1] * k * M[1][0]
