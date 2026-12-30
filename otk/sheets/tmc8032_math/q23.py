"""ข้อ 23 — AB + CA = [[2a − b, a], [4c − d, c + 2d]] gives A = [[0, −1], [2, 5]], and AC + BA = [[2, 1], [0, 11]].

``check`` searches whole-number matrices; p is the entry 12."""
PARAMS = {'p': 12}
ANSWER = (2, 1, 0, 11)
VARIANTS = [{'p': 21}]


def solve(p=12):
    a, b = 0, -1
    c = (6 + p) // 9
    d = 4 * c - 3
    return a + a + c, 3 * b + b + d, c - a - c, 3 * d - b - d


def check(p=12):
    B, C = [[1, 1], [-1, -1]], [[1, 0], [0, 3]]

    def mul(x, y):
        return [[sum(x[i][k] * y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

    def add(x, y):
        return [[x[i][j] + y[i][j] for j in range(2)] for i in range(2)]
    found = []
    for a in range(-10, 11):
        for b in range(-10, 11):
            if 2 * a - b != 1:                       # first entry
                continue
            for c in range(-10, 11):
                for d in range(-10, 11):
                    A = [[a, b], [c, d]]
                    if add(mul(A, B), mul(C, A)) == [[1, 0], [3, p]]:
                        found.append(add(mul(A, C), mul(B, A)))
    assert len(found) == 1
    return tuple(found[0][0] + found[0][1])
