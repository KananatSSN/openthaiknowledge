"""ข้อ 24 — 48 less twice the four sides in common.

``check`` builds a row of the shapes that touch at one side only; s lists the shapes."""
from itertools import combinations

PARAMS = {'s': [((0, 0), (1, 0), (2, 0), (3, 0)), ((0, 0), (1, 0), (0, 1), (1, 1)), ((0, 0), (1, 0), (1, 1), (2, 1)), ((0, 0), (1, 0), (2, 0), (2, 1)), ((0, 0), (1, 0), (2, 0), (1, 1))]}
ANSWER = 40
VARIANTS = [{'s': [((0, 0), (1, 0), (2, 0), (3, 0)), ((0, 0), (1, 0), (0, 1), (1, 1)), ((0, 0), (1, 0), (1, 1), (2, 1)), ((0, 0), (1, 0), (2, 0), (2, 1))]}]


def solve(s=[((0, 0), (1, 0), (2, 0), (3, 0)), ((0, 0), (1, 0), (0, 1), (1, 1)), ((0, 0), (1, 0), (1, 1), (2, 1)), ((0, 0), (1, 0), (2, 0), (2, 1)), ((0, 0), (1, 0), (2, 0), (1, 1))]):
    total = 0
    for cells in s:
        inside = sum(abs(a - c) + abs(b - d) == 1 for (a, b), (c, d) in combinations(cells, 2))
        total += 16 - 2 * inside
    return total - 2 * (len(s) - 1)


def check(s=[((0, 0), (1, 0), (2, 0), (3, 0)), ((0, 0), (1, 0), (0, 1), (1, 1)), ((0, 0), (1, 0), (1, 1), (2, 1)), ((0, 0), (1, 0), (2, 0), (2, 1)), ((0, 0), (1, 0), (2, 0), (1, 1))]):
    border = lambda c: sum((x + a, y + b) not in c for x, y in c for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    plane = set()
    least = 0
    for cells in s:
        cells = {tuple(p) for p in cells}
        best = None
        for dx in range(-6, 24):
            for dy in range(-6, 12):
                put = {(x + dx, y + dy) for x, y in cells}
                if plane and (put & plane or not any((x + a, y + b) in plane for x, y in put for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))):
                    continue
                new = border(plane | put)
                if best is None or new > best[0]:
                    best = (new, plane | put)
        least, plane = best
    return least

