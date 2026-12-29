"""ข้อ 15 — X = A⁻¹(A − B) = [[−6, 6], [5, −4]].

``check`` tries whole entries column by column."""
PARAMS = {'B': ((1, 2), (-1, 3))}
ANSWER = 11
VARIANTS = [{'B': ((3, 0), (0, 3))}, {'B': ((1, 1), (1, 1))}]


def solve(B=((1, 2), (-1, 3))):
    # A⁻¹ = [[3, −4], [−2, 3]]
    D = ((3 - B[0][0], 4 - B[0][1]), (2 - B[1][0], 3 - B[1][1]))
    return (3 * D[0][1] - 4 * D[1][1]) + (-2 * D[0][0] + 3 * D[1][0])


def check(B=((1, 2), (-1, 3))):
    A, R = ((3, 4), (2, 3)), range(-40, 41)
    cols = [next((p, q) for p in R for q in R if (3 * p + 4 * q + B[0][j], 2 * p + 3 * q + B[1][j]) == (A[0][j], A[1][j])) for j in range(2)]
    return cols[1][0] + cols[0][1]
