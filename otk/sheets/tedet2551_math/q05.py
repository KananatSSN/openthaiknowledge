"""ข้อ 5 — B is opposite 5, A opposite 3 and C opposite 1.

``check`` folds the net; k is the factor 3 of c."""
PARAMS = {'k': 3}
ANSWER = 26
VARIANTS = [{'k': 2}]


def solve(k=3):
    return (7 - 3) + 2 * (7 - 5) + k * (7 - 1)


def check(k=3):
    net = {(0, 0): 1, (1, 0): 5, (1, 1): 'A', (2, 1): 'C', (3, 1): 3, (1, 2): 'B'}
    neg = lambda v: tuple(-x for x in v)
    frame = {(1, 1): ((1, 0, 0), (0, 1, 0), (0, 0, 1))}     # right, down, out
    todo = [(1, 1)]
    while todo:
        x, y = todo.pop()
        r, d, n = frame[x, y]
        for cell, f in (((x + 1, y), (neg(n), d, r)), ((x - 1, y), (n, d, neg(r))), ((x, y + 1), (r, neg(n), d)), ((x, y - 1), (r, n, neg(d)))):
            if cell in net and cell not in frame:
                frame[cell] = f
                todo.append(cell)
    side = {frame[c][2]: net[c] for c in net}
    value = {side[n]: 7 - side[neg(n)] for n in side if side[n] in ('A', 'B', 'C')}
    return value['A'] + 2 * value['B'] + k * value['C']

