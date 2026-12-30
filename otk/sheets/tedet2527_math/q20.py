"""ข้อ 20 — Three cubes show exactly four faces.

``check`` counts the free sides from the piles; k is the 6 in the middle."""
PARAMS = {'k': 6}
ANSWER = 3
VARIANTS = [{'k': 7}]


def solve(k=6):
    H = [[1, 4, 3, 0], [0, 5, k, 2], [0, 2, 3, 4]]
    solid = {(r, c, z) for r in range(3) for c in range(4) for z in range(H[r][c])}
    n = 0
    for r, c, z in solid:
        free = sum((r + a, c + b, z + d) not in solid for a, b, d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1)))
        n += free == 4
    return n


def check(k=6):
    piles = {(0, 0): 1, (0, 1): 4, (0, 2): 3, (1, 1): 5, (1, 2): k, (1, 3): 2, (2, 1): 2, (2, 2): 3, (2, 3): 4}
    n = 0
    for (r, c), h in piles.items():
        near = sorted(piles.get(p, 0) for p in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)))
        # the top cube needs one neighbour as high, a lower cube none
        n += near[-1] >= h > near[-2]
        n += max(h - 1 - near[-1], 0)
    return n

