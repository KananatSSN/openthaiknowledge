"""ข้อ 17 — Five parts, two pairs, the right side and the whole.

``check`` tests all rectangles of the drawing; p lists the parts by their corners."""
from itertools import combinations

PARAMS = {'p': [(0, 0, 1, 2), (0, 2, 1, 3), (1, 0, 2, 1), (2, 0, 3, 1), (1, 1, 3, 3)]}
ANSWER = 9
VARIANTS = [{'p': [(0, 0, 1, 1), (0, 1, 1, 3), (1, 0, 2, 1), (2, 0, 3, 1), (1, 1, 3, 3)]}]


def solve(p=[(0, 0, 1, 2), (0, 2, 1, 3), (1, 0, 2, 1), (2, 0, 3, 1), (1, 1, 3, 3)]):
    count = 0
    for k in range(1, 6):
        for t in combinations(p, k):
            a, b, c, d = min(x[0] for x in t), min(x[1] for x in t), max(x[2] for x in t), max(x[3] for x in t)
            count += (c - a) * (d - b) == sum((x[2] - x[0]) * (x[3] - x[1]) for x in t)
    return count


def check(p=[(0, 0, 1, 2), (0, 2, 1, 3), (1, 0, 2, 1), (2, 0, 3, 1), (1, 1, 3, 3)]):
    count = 0
    for a, c in combinations(range(4), 2):
        for b, d in combinations(range(4), 2):
            # no part may stick out of the rectangle
            inside = [max(a, x) < min(c, u) and max(b, y) < min(d, v) for x, y, u, v in p]
            count += all(not i or (a <= x and b <= y and u <= c and v <= d) for i, (x, y, u, v) in zip(inside, p))
    return count

