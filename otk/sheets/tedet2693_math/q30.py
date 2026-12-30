"""ข้อ 30 — Four rounds of the program close the line, so a quarter of its length.

``check`` looks for the program that draws the figure; p lists the corners of the line."""
from itertools import product

PARAMS = {'p': ((4, 5), (4, 7), (1, 7), (1, 2), (7, 2), (7, 4), (5, 4), (5, 1), (10, 1), (10, 7), (8, 7), (8, 5), (11, 5), (11, 10), (5, 10), (5, 8), (7, 8), (7, 11), (2, 11), (2, 5))}
ANSWER = 18
VARIANTS = [{'p': ((4, 4), (4, 5), (1, 5), (1, 3), (2, 3), (2, 4), (1, 4), (1, 1), (3, 1), (3, 2), (2, 2), (2, 1), (5, 1), (5, 3), (4, 3), (4, 2), (5, 2), (5, 5), (3, 5), (3, 4))}]


def drawing(sides):
    """The unit steps of a line, moved to the corner of the grid."""
    left, low = min(x for s in sides for x, _ in s), min(y for s in sides for _, y in s)
    steps = set()
    for (a, b), (c, d) in sides:
        if a == c:
            steps |= {(a - left, y - low, 'up') for y in range(min(b, d), max(b, d))}
        else:
            steps |= {(x - left, b - low, 'right') for x in range(min(a, c), max(a, c))}
    return steps


def solve(p=((4, 5), (4, 7), (1, 7), (1, 2), (7, 2), (7, 4), (5, 4), (5, 1), (10, 1), (10, 7), (8, 7), (8, 5), (11, 5), (11, 10), (5, 10), (5, 8), (7, 8), (7, 11), (2, 11), (2, 5))):
    return sum(abs(p[i][0] - p[i - 1][0]) + abs(p[i][1] - p[i - 1][1]) for i in range(len(p))) // 4


def check(p=((4, 5), (4, 7), (1, 7), (1, 2), (7, 2), (7, 4), (5, 4), (5, 1), (10, 1), (10, 7), (8, 7), (8, 5), (11, 5), (11, 10), (5, 10), (5, 8), (7, 8), (7, 11), (2, 11), (2, 5))):
    goal = drawing([(p[i - 1], p[i]) for i in range(len(p))])
    sums = set()
    for m in product(range(1, 7), repeat=5):
        x = y = 0
        sides = []
        for k in range(20):
            dx, dy = ((1, 0), (0, 1), (-1, 0), (0, -1))[k % 4]
            new = (x + dx * m[k % 5], y + dy * m[k % 5])
            sides.append(((x, y), new))
            x, y = new
        if drawing(sides) == goal:
            sums.add(sum(m))
    return sums.pop() if len(sums) == 1 else None
