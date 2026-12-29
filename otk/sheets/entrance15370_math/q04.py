"""ข้อ 4 — the three minors give every entry: [[2, −1, 1], [−1, 3, 0], [1, 2, 4]].

``check`` fills the matrix in from the minors and expands along the diagonals."""
PARAMS = {'a33': 4}
ANSWER = 15
VARIANTS = [{'a33': 5}, {'a33': 0}]


def solve(a33=4):
    # M₁₃ = rows 2, 3 and columns 1, 2; M₂₁ = rows 1, 3 and columns 2, 3; M₃₂ = rows 1, 2 and columns 1, 3
    a11, a13, a21, a23 = 2, 1, -1, 0
    a22, a31, a32, a12 = 3, 1, 2, -1
    return a11 * (a22 * a33 - a23 * a32) - a12 * (a21 * a33 - a23 * a31) + a13 * (a21 * a32 - a22 * a31)


def check(a33=4):
    left, right, across = ((-1, 3), (1, 2)), ((-1, 1), (2, a33)), ((2, 1), (-1, 0))
    m = [[None] * 3 for _ in range(3)]
    for rows, cols, part in (((1, 2), (0, 1), left), ((0, 2), (1, 2), right), ((0, 1), (0, 2), across)):
        for i, r in enumerate(rows):
            for j, c in enumerate(cols):
                assert m[r][c] in (None, part[i][j])
                m[r][c] = part[i][j]
    plus = sum(m[0][j] * m[1][(j + 1) % 3] * m[2][(j + 2) % 3] for j in range(3))
    return plus - sum(m[0][j] * m[1][(j + 2) % 3] * m[2][(j + 1) % 3] for j in range(3))
