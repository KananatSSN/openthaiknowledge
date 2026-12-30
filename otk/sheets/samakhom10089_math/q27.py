"""ข้อ 27 — (I − A)B = I − A¹⁰ = (I + A)C, so k = det(I + A)/det(I − A) = 6/2 = 3.

``check`` adds up the powers; e is the entry −2."""
PARAMS = {'e': -2}
ANSWER = 3
VARIANTS = [{'e': -4}]


def solve(e=-2):
    return (4 - e) / -e


def check(e=-2):
    def det(M):
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    A, P = [[1, e], [1, 1]], [[1, 0], [0, 1]]
    B, C = [[0, 0], [0, 0]], [[0, 0], [0, 0]]
    for k in range(10):
        for i in (0, 1):
            for j in (0, 1):
                B[i][j] += P[i][j]
                C[i][j] += (-1) ** k * P[i][j]
        P = [[sum(P[i][m] * A[m][j] for m in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    return det(B) / det(C)
