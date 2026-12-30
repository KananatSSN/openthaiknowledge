"""ข้อ 21 — Rectangles made of whole parts of the court.

``check`` looks for the four sides among the drawn lines; r lists the parts with left, top, right and bottom."""
from itertools import combinations

PARAMS = {'r': [[0, 0, 2, 1], [2, 0, 4, 1], [0, 1, 1, 3], [1, 1, 2, 2], [2, 1, 3, 2], [1, 2, 2, 3], [2, 2, 3, 3], [3, 1, 4, 3], [0, 3, 2, 4], [2, 3, 4, 4]]}
ANSWER = 31
VARIANTS = [{'r': [[0, 0, 4, 1], [0, 1, 1, 3], [1, 1, 2, 2], [2, 1, 3, 2], [1, 2, 2, 3], [2, 2, 3, 3], [3, 1, 4, 3], [0, 3, 2, 4], [2, 3, 4, 4]]}]


def solve(r=[[0, 0, 2, 1], [2, 0, 4, 1], [0, 1, 1, 3], [1, 1, 2, 2], [2, 1, 3, 2], [1, 2, 2, 3], [2, 2, 3, 3], [3, 1, 4, 3], [0, 3, 2, 4], [2, 3, 4, 4]]):
    count = 0
    for a, c in combinations(range(5), 2):
        for b, d in combinations(range(5), 2):
            parts = [p for p in r if max(a, p[0]) < min(c, p[2]) and max(b, p[1]) < min(d, p[3])]
            count += all(a <= p[0] and b <= p[1] and p[2] <= c and p[3] <= d for p in parts)
    return count


def check(r=[[0, 0, 2, 1], [2, 0, 4, 1], [0, 1, 1, 3], [1, 1, 2, 2], [2, 1, 3, 2], [1, 2, 2, 3], [2, 2, 3, 3], [3, 1, 4, 3], [0, 3, 2, 4], [2, 3, 4, 4]]):
    level = {(x, y) for a, b, c, d in r for x in range(a, c) for y in (b, d)}
    up = {(x, y) for a, b, c, d in r for y in range(b, d) for x in (a, c)}
    def drawn(a, b, c, d):
        return all((x, y) in level for x in range(a, c) for y in (b, d)) and all((x, y) in up for y in range(b, d) for x in (a, c))
    return sum(drawn(a, b, c, d) for a in range(4) for c in range(a + 1, 5) for b in range(4) for d in range(b + 1, 5))

