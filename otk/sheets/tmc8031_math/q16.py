"""ข้อ 16 — f(3) = 3 gives g(3) = 1; following both compositions, g = {(1, 2), (2, 5), (3, 1), (4, 3), (5, 4)}: g(2) = 5 is the largest.

``check`` tries all pairs of permutations; v is the value f(3). The answer is the argument of the largest g."""
from itertools import permutations

PARAMS = {'v': 3}
ANSWER = 2
VARIANTS = [{'v': 1}]


def solve(v=3):
    fg, gf = {1: 4, 2: 1, 3: 5, 4: 3, 5: 2}, {1: 4, 2: 3, 3: 1, 4: 5, 5: 2}
    # f(gf(x)) = fg(f(x)): walk along the cycle of gf from 3
    f, x = {}, 3
    y = v
    for _ in range(5):
        f[x] = y
        x, y = gf[x], fg[y]
    return next(b for b in f.values() if [gf[a] for a in f if f[a] == b] == [5])


def check(v=3):
    fg, gf = {1: 4, 2: 1, 3: 5, 4: 3, 5: 2}, {1: 4, 2: 3, 3: 1, 4: 5, 5: 2}
    found = set()
    for p in permutations(range(1, 6)):
        f = dict(zip(range(1, 6), p))
        if f[3] != v:
            continue
        for q in permutations(range(1, 6)):
            g = dict(zip(range(1, 6), q))
            if all(f[g[x]] == fg[x] and g[f[x]] == gf[x] for x in f):
                found.add(max(g, key=g.get))
    assert len(found) == 1
    return found.pop()
