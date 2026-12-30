"""ข้อ 19 — 2, 3 and 4 cubes have 2, 3 and 4 painted faces.

``check`` compares all pairs of cubes; h lists the heights of the two rows."""
from itertools import combinations

PARAMS = {'h': ((1, 2, 3), (1, 1, 2))}
ANSWER = 3
VARIANTS = [{'h': ((1, 2, 3), (1, 2, 2))}]


def solve(h=((1, 2, 3), (1, 1, 2))):
    cubes = {(r, c, z) for r in range(2) for c in range(3) for z in range(h[r][c])}
    faces = [sum((r + a, c + b, z + d) not in cubes for a, b, d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))) for r, c, z in cubes]
    return faces.count(2) - faces.count(3) + faces.count(4)


def check(h=((1, 2, 3), (1, 1, 2))):
    cubes = [(r, c, z) for r, row in enumerate(h) for c, v in enumerate(row) for z in range(v)]
    touch = dict.fromkeys(cubes, 0)
    for p, q in combinations(cubes, 2):
        if sum((a - b) ** 2 for a, b in zip(p, q)) == 1:
            touch[p] += 1
            touch[q] += 1
    return sum({4: 1, 3: -1, 2: 1}.get(t, 0) for t in touch.values())

