"""ข้อ 21 — det(adj A) = det(A)² for a 3 × 3 matrix, and det A = 3(a − 8), so 3(a − 8) = 15.

``check`` writes the adjugate out for whole a."""
PARAMS = {'value': 225}
ANSWER = 13
VARIANTS = [{'value': 144}, {'value': 324}]


def solve(value=225):
    return 8 + value ** 0.5 / 3


def check(value=225):
    for a in range(11, 100):
        A = [[1, 0, 2], [0, 3, 0], [4, 0, a]]

        def cof(M, i, j):
            r, c = [(i + 1) % 3, (i + 2) % 3], [(j + 1) % 3, (j + 2) % 3]
            return M[r[0]][c[0]] * M[r[1]][c[1]] - M[r[0]][c[1]] * M[r[1]][c[0]]
        adj = [[cof(A, j, i) for j in range(3)] for i in range(3)]
        if sum(adj[0][j] * cof(adj, 0, j) for j in range(3)) == value:
            return a
