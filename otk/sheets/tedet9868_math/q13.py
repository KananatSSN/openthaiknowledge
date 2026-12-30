"""ข้อ 13 — A = 3, B = 6 and C = 5.

``check`` finds the opposite sides on the net; f is the face below B."""
PARAMS = {'f': 4}
ANSWER = 7
VARIANTS = [{'f': 3}]


def solve(f=4):
    # A folds up from the 2, f folds down from B: opposite; so are 1 and B, and 2 and C
    a, b, c = 7 - f, 7 - 1, 7 - 2
    return 2 * a + b - c


def check(f=4):
    cells = {(0, 1): 'A', (1, 0): 1, (1, 1): 2, (1, 2): 'B', (2, 2): f, (2, 3): 'C'}
    way = {(-1, 0): lambda t, n, e: (-n, t, e), (1, 0): lambda t, n, e: (n, -t, e), (0, 1): lambda t, n, e: (e, n, -t), (0, -1): lambda t, n, e: (-e, n, t)}
    side = {(1, 1): (1, 2, 3)}
    todo = [(1, 1)]
    while todo:
        r, c = todo.pop()
        for (a, b), roll in way.items():
            p = (r + a, c + b)
            if p in cells and p not in side:
                side[p] = roll(*side[(r, c)])
                todo.append(p)
    spots = {side[p][0]: v for p, v in cells.items()}
    value = {v: 7 - spots[-k] for k, v in spots.items() if isinstance(v, str)}
    return 2 * value['A'] + value['B'] - value['C']

