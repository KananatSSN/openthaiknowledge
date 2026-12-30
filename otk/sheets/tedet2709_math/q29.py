"""ข้อ 29 — Each figure touches the next at one corner, as in the two example pictures.

``check`` builds the chains corner by corner; n lists the lengths and g the rows and columns."""
from itertools import combinations, permutations, product

PARAMS = {'n': (3, 2, 1), 'g': (4, 5)}
ANSWER = 32
VARIANTS = [{'n': (2, 1, 1), 'g': (3, 3)}]


def cells(t):
    return {(t[0] + a, t[1] + b) for a in range(t[2]) for b in range(t[3])}


def relation(s, t):
    """None if two figures overlap or share a side, else the number of common corners."""
    a, b = cells(s), cells(t)
    if a & b or any((r + x, c + y) in b for r, c in a for x, y in ((0, 1), (1, 0), (0, -1), (-1, 0))):
        return None
    corners = lambda u: {(u[0] + i * u[2], u[1] + j * u[3]) for i in (0, 1) for j in (0, 1)}
    return len(corners(s) & corners(t))


def form(t, g):
    """The same picture turned or mirrored gives the same value."""
    every = []
    for k in range(8 if g[0] == g[1] else 4):
        p = []
        for s in t:
            c = [(g[0] - 1 - r if k & 1 else r, g[1] - 1 - x if k & 2 else x) for r, x in cells(s)]
            p.append(tuple(sorted((x, r) if k & 4 else (r, x) for r, x in c)))
        every.append(tuple(sorted(p)))
    return min(every)


def solve(n=(3, 2, 1), g=(4, 5)):
    rows, cols = g
    places = [[(r, c, h, w) for h, w in {(1, k), (k, 1)} for r in range(rows - h + 1) for c in range(cols - w + 1)] for k in n]
    found = set()
    for t in product(*places):
        touch = [relation(a, b) for a, b in combinations(t, 2)]
        if None not in touch and touch.count(1) >= 2:
            found.add(form(t, g))
    return len(found)


def check(n=(3, 2, 1), g=(4, 5)):
    rows, cols = g
    found = set()
    for order in permutations(n):
        chains = [((r, c, h, w),) for h, w in {(1, order[0]), (order[0], 1)} for r in range(rows - h + 1) for c in range(cols - w + 1)]
        for k in order[1:]:
            new = []
            for s in chains:
                r, c, h, w = s[-1]
                for a, b in {(1, k), (k, 1)}:
                    for p in ((r - a, c - b, a, b), (r - a, c + w, a, b), (r + h, c - b, a, b), (r + h, c + w, a, b)):
                        if p[0] >= 0 <= p[1] and p[0] + a <= rows and p[1] + b <= cols and all(relation(p, x) is not None for x in s):
                            new.append((*s, p))
            chains = new
        found |= {form(s, g) for s in chains}
    return len(found)

