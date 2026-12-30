"""ข้อ 10 — 1 + 1 + 1 + 4.

``check`` looks along every line of cubes; k is the height of the front right pile."""
PARAMS = {'k': 4}
ANSWER = 7
VARIANTS = [{'k': 2}]


def solve(k=4):
    H = [[4, 3, 1, 2], [1, 2, 4, 3], [2, 4, 3, 1], [3, 1, 2, k]]
    n = 0
    for c in range(4):
        top = 0
        for r in (3, 2, 1, 0):
            if H[r][c] > top:
                n += (H[r][c] - top) * ((r + c) % 2 == 0)
                top = H[r][c]
    return n


def check(k=4):
    H = [[4, 3, 1, 2], [1, 2, 4, 3], [2, 4, 3, 1], [3, 1, 2, k]]
    black = 0
    for c in range(4):
        for z in range(1, 5):
            hit = [r for r in range(4) if H[r][c] >= z]
            black += bool(hit) and (max(hit) + c) % 2 == 0
    return black

