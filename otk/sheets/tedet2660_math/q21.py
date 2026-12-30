"""ข้อ 21 — 8 + 6 + 6 + 6 + 8.

``check`` walks along the corners of the line; w is the width 4."""
PARAMS = {'w': 4}
ANSWER = 34
VARIANTS = [{'w': 6}]


def solve(w=4):
    return 5 * 10 - 4 * w


def check(w=4):
    h = w // 2
    x = y = 0
    path = [(0, 0)]
    for turn, (a, b) in enumerate(((1, 0), (0, 1), (1, 0), (0, 1), (1, 0))):
        long = 10 - h * (2 if 0 < turn < 4 else 1)
        x, y = x + a * long, y + b * long
        path.append((x, y))
    assert x == 10 + 2 * (10 - w) and y == 2 * (10 - w)
    return sum(abs(p[0] - r[0]) + abs(p[1] - r[1]) for p, r in zip(path, path[1:]))

