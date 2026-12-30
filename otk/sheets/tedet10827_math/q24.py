"""ข้อ 24 — Opposite are 1 and 3, 2 and 4, 5 and 6.

``check`` folds the net; f lists the numbers in front."""
PARAMS = {'f': (2, 5, 3, 6, 1, 4, 1, 3, 6)}
ANSWER = 30
VARIANTS = [{'f': (2, 5, 3, 6, 1, 4, 1, 3, 2)}]


def solve(f=(2, 5, 3, 6, 1, 4, 1, 3, 6)):
    pair = {1: 3, 3: 1, 2: 4, 4: 2, 5: 6, 6: 5}
    return sum(pair[v] for v in f)


def check(f=(2, 5, 3, 6, 1, 4, 1, 3, 6)):
    net = {(1, 0): 1, (1, 1): 2, (1, 2): 3, (1, 3): 4, (0, 2): 5, (2, 2): 6}
    neg = lambda v: tuple(-x for x in v)
    # every face has an outer direction, a direction to the right and a direction down
    place = {(1, 0): ((0, 0, 1), (1, 0, 0), (0, -1, 0))}
    todo = [(1, 0)]
    while todo:
        r, c = todo.pop()
        out, right, down = place[r, c]
        for cell, new in (((r, c + 1), (right, neg(out), down)), ((r, c - 1), (neg(right), out, down)), ((r + 1, c), (down, right, neg(out))), ((r - 1, c), (neg(down), right, out))):
            if cell in net and cell not in place:
                place[cell] = new
                todo.append(cell)
    at = {place[cell][0]: v for cell, v in net.items()}
    assert len(at) == 6
    behind = {v: at[neg(d)] for d, v in at.items()}
    return sum(behind[v] for v in f)

