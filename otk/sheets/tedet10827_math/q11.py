"""ข้อ 11 — 14 cells with 13 common sides: 56 − 26 = 30 sides.

``check`` walks along the edge; g lists the rows."""
PARAMS = {'g': ('XXXX', '...X', 'XXXX', 'X...', 'XXXX')}
ANSWER = 540
VARIANTS = [{'g': ('XXXX', '..XX', 'XXXX', 'X...', 'XXXX')}]


def solve(g=('XXXX', '...X', 'XXXX', 'X...', 'XXXX')):
    cells = {(r, c) for r, row in enumerate(g) for c, v in enumerate(row) if v == 'X'}
    pairs = sum(((r + 1, c) in cells) + ((r, c + 1) in cells) for r, c in cells)
    return 18 * (4 * len(cells) - 2 * pairs)


def check(g=('XXXX', '...X', 'XXXX', 'X...', 'XXXX')):
    inside = lambda r, c: 0 <= r < 5 and 0 <= c < 4 and g[r][c] == 'X'
    next_to = {}
    for r in range(5):
        for c in range(4):
            if inside(r, c):
                for (a, b), s, t in (((r - 1, c), (r, c), (r, c + 1)), ((r, c + 1), (r, c + 1), (r + 1, c + 1)), ((r + 1, c), (r + 1, c + 1), (r + 1, c)), ((r, c - 1), (r + 1, c), (r, c))):
                    if not inside(a, b):
                        next_to[s] = t
    start = p = (5, 0)
    steps = 0
    while steps == 0 or p != start:
        p = next_to[p]
        steps += 1
    return 18 * steps if steps == len(next_to) else None

