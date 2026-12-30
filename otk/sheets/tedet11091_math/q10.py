"""ข้อ 10 — ■ is 3 and ▲ is 1.

``check`` fills square by square; v is the number at the bottom left."""
from itertools import product

PARAMS = {'v': 2}
ANSWER = 3
VARIANTS = [{'v': 1}]


def solve(v=2):
    fixed = {0: 1, 1: 2, 5: 3, 6: 4, 12: 2, 20: v}
    found = set()


    def fill(g):
        k = len(g)
        if k == 25:
            found.add(g[9] * g[23])
            return
        r, c = divmod(k, 5)
        near = set()
        if c:
            near.add(g[k - 1])
        if r:
            near |= {g[t] for t in range(k - 5 - (c > 0), k - 4 + (c < 4))}
        for x in (fixed[k],) if k in fixed else (1, 2, 3, 4):
            if x not in near:
                fill([*g, x])


    fill([])
    assert len(found) == 1
    return found.pop()


def check(v=2):
    rows = [p for p in product((1, 2, 3, 4), repeat=5) if all(a != b for a, b in zip(p, p[1:]))]
    fits = lambda p, r: all(len({p[k], p[k + 1], r[k], r[k + 1]}) == 4 for k in range(4))
    fixed = [{0: 1, 1: 2}, {0: 3, 1: 4}, {2: 2}, {}, {0: v}]
    choice = [[p for p in rows if all(p[c] == x for c, x in f.items())] for f in fixed]
    ways = [(p, None) for p in choice[0]]
    for k in range(1, 5):
        ways = {(r, r[4] if k == 1 else square) for p, square in ways for r in choice[k] if fits(p, r)}
    found = {p[3] * square for p, square in ways}
    return found.pop() if len(found) == 1 else None

