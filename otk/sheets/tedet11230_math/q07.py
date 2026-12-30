"""ข้อ 7 — The path is 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, …, 13, 14, 15, 16, 17.

``check`` starts the search from 25 backwards; w is the wanted cell (row, column)."""
PARAMS = {'w': (4, 4)}
ANSWER = 17
VARIANTS = [{'w': (4, 2)}]


def solve(w=(4, 4)):
    given = {22: (0, 3), 21: (0, 4), 10: (1, 0), 13: (1, 3), 7: (2, 2), 14: (2, 3), 2: (3, 0), 1: (4, 0), 4: (4, 1)}
    place = {v: k for k, v in given.items()}
    out = set()
    def go(n, p, used):
        if n == 25:
            out.add(used.index(w) + 1)
            return
        r, c = p
        for t in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= t[0] < 5 and 0 <= t[1] < 5 and t not in used and given.get(n + 1, t) == t and place.get(t, n + 1) == n + 1:
                go(n + 1, t, used + [t])
    go(1, (4, 0), [(4, 0)])
    return out.pop() if len(out) == 1 else None


def check(w=(4, 4)):
    rows = ('...VU', 'J..M.', '..GN.', 'B....', 'AD...')
    fixed = {(r, c): ord(v) - 64 for r, row in enumerate(rows) for c, v in enumerate(row) if v != '.'}
    cells = [(r, c) for r in range(5) for c in range(5)]
    paths = [((c, 25),) for c in cells if fixed.get(c, 25) == 25]
    for n in range(24, 0, -1):
        new = []
        for p in paths:
            (r, c), _ = p[0]
            done = {x for x, _ in p}
            for t in cells:
                if abs(t[0] - r) + abs(t[1] - c) == 1 and t not in done and fixed.get(t, n) == n and (n not in fixed.values() or t in fixed):
                    new.append(((t, n),) + p)
        paths = new
    out = {dict(p)[w] for p in paths}
    return out.pop() if len(out) == 1 else None

