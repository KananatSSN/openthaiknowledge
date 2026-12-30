"""ข้อ 10 — A hidden cube has a cube in front, on the right and above.

``check`` looks along the free directions of every cube; k is the height of the third pile in the second row."""
PARAMS = {'k': 2}
ANSWER = 14
VARIANTS = [{'k': 1}]


def solve(k=2):
    H = [[3, 3, 3, 3], [3, 3, k, 1], [3, 2, 1, 1], [3, 1, 1, 1]]
    return sum(max(min(H[r][c] - 1, H[r + 1][c], H[r][c + 1]), 0) for r in range(3) for c in range(3))


def check(k=2):
    H = [[3, 3, 3, 3], [3, 3, k, 1], [3, 2, 1, 1], [3, 1, 1, 1]]
    solid = {(r, c, z) for r in range(4) for c in range(4) for z in range(H[r][c])}
    seen = {(r, c, z) for r, c, z in solid if (r + 1, c, z) not in solid or (r, c + 1, z) not in solid or (r, c, z + 1) not in solid}
    return len(solid) - len(seen)

