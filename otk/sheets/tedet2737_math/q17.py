"""ข้อ 17 — The middle square touches three others.

``check`` puts the digits in one after another; c lists the squares by row and column."""
from itertools import permutations

PARAMS = {'c': ((0, 1), (0, 2), (1, 0), (1, 1), (2, 1))}
ANSWER = 8
VARIANTS = [{'c': ((0, 0), (0, 1), (0, 2), (0, 3), (0, 4))}]


def solve(c=((0, 1), (0, 2), (1, 0), (1, 1), (2, 1))):
    touch = [(i, j) for i in range(5) for j in range(i) if abs(c[i][0] - c[j][0]) + abs(c[i][1] - c[j][1]) == 1]
    return sum(all(abs(v[i] - v[j]) > 1 for i, j in touch) for v in permutations(range(1, 6)))


def check(c=((0, 1), (0, 2), (1, 0), (1, 1), (2, 1))):
    def fill(done):
        if len(done) == 5:
            return 1
        total = 0
        x, y = c[len(done)]
        for d in range(1, 6):
            near = [v for p, v in done.items() if p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))]
            if d not in done.values() and all(v not in (d - 1, d + 1) for v in near):
                total += fill({**done, (x, y): d})
        return total


    return fill({})

