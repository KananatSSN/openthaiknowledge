"""ข้อ 9 — the arrows, read from the figure: X→A, X→B, X→C, B→A, B→C, A→D, B→D, B→E, C→E, D→Y, E→Y. Counting
back from Y: D 1, E 1, A 1, C 1, B = A + C + D + E = 4, X = A + B + C = 6.

The answer is the number of X → Y routes. ``solve`` counts by dynamic programming; ``check`` lists the
routes by depth-first search."""

from functools import lru_cache

EDGES = (('X', 'A'), ('X', 'B'), ('X', 'C'), ('B', 'A'), ('B', 'C'), ('A', 'D'), ('B', 'D'), ('B', 'E'),
         ('C', 'E'), ('D', 'Y'), ('E', 'Y'))
PARAMS = {'edges': EDGES}
ANSWER = 6
VARIANTS = [{'edges': EDGES + (('A', 'E'),)}, {'edges': EDGES + (('X', 'D'), ('C', 'Y'))},
            {'edges': tuple(e for e in EDGES if e != ('B', 'A'))}]


def solve(edges=EDGES):
    out = {}
    for a, b in edges:
        out.setdefault(a, []).append(b)

    @lru_cache(None)
    def ways(v):
        return 1 if v == 'Y' else sum(ways(w) for w in out.get(v, []))
    return ways('X')


def check(edges=EDGES):
    routes, stack = [], [('X',)]
    while stack:
        path = stack.pop()
        if path[-1] == 'Y':
            routes.append(path)
            continue
        stack.extend(path + (b,) for a, b in edges if a == path[-1] and b not in path)
    return len(set(routes))
