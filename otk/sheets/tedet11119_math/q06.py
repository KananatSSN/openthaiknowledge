"""ข้อ 6 — Bricks and grey go one part on, the dot two parts back. The answer is the option number.

``check`` finds the steps from the four figures; o lists the parts of bricks, grey and dot, counted clockwise from the top."""
PARAMS = {'o': [[4, 1, 1], [2, 6, 1], [5, 1, 1], [4, 1, 2], [4, 3, 2]]}
ANSWER = 1
VARIANTS = [{'o': [[2, 6, 1], [5, 1, 1], [4, 1, 2], [4, 3, 2], [4, 1, 1]]}]


def solve(o=[[4, 1, 1], [2, 6, 1], [5, 1, 1], [4, 1, 2], [4, 3, 2]]):
    return o.index([3 + 1, 8 + 1 - 8, (3 - 2 - 1) % 8 + 1]) + 1


def check(o=[[4, 1, 1], [2, 6, 1], [5, 1, 1], [4, 1, 2], [4, 3, 2]]):
    seen = [[8, 5, 1], [1, 6, 7], [2, 7, 5], [3, 8, 3]]
    new = []
    for row in zip(*seen):
        step = {(b - a) % 8 for a, b in zip(row, row[1:])}
        new.append((row[-1] + step.pop() - 1) % 8 + 1)
    return next(k for k, x in enumerate(o, 1) if x == new)

