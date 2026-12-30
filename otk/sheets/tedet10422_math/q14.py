"""ข้อ 14 — Two nails of each row, with the last nail of the upper row.

``check`` tests the four sides; x is the place of the sign, in halves of the distance."""
from itertools import combinations

PARAMS = {'x': 3}
ANSWER = 6
VARIANTS = [{'x': 2}]


def solve(x=3):
    # the sign is a quarter of the way down; work in eighths of the distance
    count = 0
    for a, b in combinations(range(3), 2):
        for c, d in combinations(range(3), 2):
            left, right = 8 * a + 2 * (c - a), 8 * b + 2 * (d - b)
            count += left < 4 * x < right
    return count


def check(x=3):
    s = (x / 2, 0.25)
    count = 0
    for p in combinations([(a, y) for y in (0, 1) for a in range(3)], 4):
        top = sorted(t for t in p if t[1] == 0)
        low = sorted((t for t in p if t[1] == 1), reverse=True)
        if len(top) != 2:
            continue
        ring = top + low
        turns = [(c - a) * (s[1] - b) - (d - b) * (s[0] - a) for (a, b), (c, d) in zip(ring, ring[1:] + ring[:1])]
        count += min(turns) > 0
    return count

