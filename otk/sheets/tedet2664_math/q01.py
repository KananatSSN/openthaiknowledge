"""ข้อ 1 — 5 below and 1 on top.

``check`` counts layer by layer; h gives the heights seen from above."""
PARAMS = {'h': ((0, 1, 0), (1, 2, 1), (0, 1, 0))}
ANSWER = 6
VARIANTS = [{'h': ((0, 1, 0), (1, 3, 1), (0, 1, 0))}]


def solve(h=((0, 1, 0), (1, 2, 1), (0, 1, 0))):
    return sum(map(sum, h))


def check(h=((0, 1, 0), (1, 2, 1), (0, 1, 0))):
    return len([(r, c, z) for z in range(9) for r in range(3) for c in range(3) if h[r][c] > z])

