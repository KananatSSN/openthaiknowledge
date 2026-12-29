"""ข้อ 41 — 2x = −2 and 2y = 2 give x = −1, y = 1, which fit the other places too: x − y = −2, option 2. (The key has "none".)

``check`` searches for x and y and tests the options."""
PARAMS = {'corner': (-1, 1)}                    # the first and the last number on the diagonal
ANSWER = '2'
VARIANTS = [{'corner': (1, -1)}]


def _pick(x, y):
    return ', '.join(str(i) for i, v in enumerate((x + y == 2, x - y == -2, x + y == -2, x - y == 2), 1) if v) or '5'


def solve(corner=(-1, 1)):
    x, y = corner
    return _pick(x, y) if x * x == y * y == 1 else '5'


def check(corner=(-1, 1)):
    R = ((corner[0], 0, 2), (0, 1, 2), (2, 2, corner[1]))
    r = []
    for x in range(-5, 6):
        for y in range(-5, 6):
            A = ((x, -1, x * x), (y * y, 1, 3), (3, x * x, y))
            if all(A[i][j] + A[j][i] == 2 * R[i][j] for i in range(3) for j in range(3)):
                r.append((x, y))
    return _pick(*r[0]) if len(r) == 1 else '5'
