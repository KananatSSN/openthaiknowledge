"""ข้อ 18 — 9 pairs one above the other, 10 side by side and 11 one behind the other.

``check`` compares all pairs of cubes; h lists the heights from the back row to the front."""
from itertools import combinations

PARAMS = {'h': ((1, 2, 4, 1), (4, 1, 1, 1), (3, 1, 1, 0), (1, 1, 0, 0))}
ANSWER = 30
VARIANTS = [{'h': ((1, 2, 3, 1), (4, 1, 1, 1), (3, 1, 1, 0), (1, 1, 0, 0))}]


def solve(h=((1, 2, 4, 1), (4, 1, 1, 1), (3, 1, 1, 0), (1, 1, 0, 0))):
    up = sum(max(0, v - 1) for row in h for v in row)
    side = sum(min(a, b) for row in h for a, b in zip(row, row[1:]))
    back = sum(min(a, b) for r, s in zip(h, h[1:]) for a, b in zip(r, s))
    return up + side + back


def check(h=((1, 2, 4, 1), (4, 1, 1, 1), (3, 1, 1, 0), (1, 1, 0, 0))):
    cubes = [(r, c, z) for r in range(4) for c in range(4) for z in range(h[r][c])]
    return sum(sum(abs(a - b) for a, b in zip(p, q)) == 1 for p, q in combinations(cubes, 2))

