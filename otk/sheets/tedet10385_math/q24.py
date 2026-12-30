"""ข้อ 24 — 14 cubes with 40 faces and 11 cubes with 42 faces, 4 cm² each.

``check`` tries all heights that give the three views; s is the edge 2 cm."""
from itertools import product

PARAMS = {'s': 2}
ANSWER = 328
VARIANTS = [{'s': 3}]


def solve(s=2):
    return (40 + 42) * s * s


def check(s=2):
    best = {}
    for h in product((1, 2, 3), repeat=6):       # front row, then back row
        front, back = h[:3], h[3:]
        if tuple(map(max, zip(front, back))) == (3, 2, 3) and (max(front), max(back)) == (3, 2):
            cubes = {(x, y, z) for y, row in enumerate((front, back)) for x, t in enumerate(row) for z in range(t)}
            free = sum((x + a, y + b, z + c) not in cubes for x, y, z in cubes for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
            best.setdefault(len(cubes), set()).add(free)
    low, high = best[min(best)], best[max(best)]
    return (low.pop() + high.pop()) * s * s if len(low) == len(high) == 1 else None

