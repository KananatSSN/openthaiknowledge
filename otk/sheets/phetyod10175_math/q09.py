"""ข้อ 9 — The diagonal gives 2x = −2 and 2y = 2; x² + 3 = 4 and y² − 1 = 0 agree: x + y = 0.

``check`` tests integer pairs in the whole matrix equation."""
PARAMS = {'d': 1}
ANSWER = 0
VARIANTS = [{'d': -1}]


def solve(d=1):
    return -1 + d


def check(d=1):
    right = ((-2, 0, 4), (0, 2, 4), (4, 4, 2 * d))
    hits = []
    for x in range(-9, 10):
        for y in range(-9, 10):
            A = ((x, -1, x * x), (y * y, 1, 3), (3, x * x, y))
            if all(A[i][j] + A[j][i] == right[i][j] for i in range(3) for j in range(3)):
                hits.append(x + y)
    assert len(hits) == 1
    return hits[0]
