"""ข้อ 20 — Pictures 1, 2 and 5.

``check`` uses matrices for the turns; f lists the sheet and the five pictures."""
from itertools import product

PARAMS = {'f': ['.\\ \\\\ /.', './ \\\\ \\.', '.\\\\ /\\.', '//. .\\\\', '/\\. .//', '.\\/ \\\\.']}
ANSWER = 8
VARIANTS = [{'f': ['//. .\\\\', './ \\\\ \\.', '.\\\\ /\\.', '//. .\\\\', '/\\. .//', '.\\/ \\\\.']}]


def solve(f=['.\\ \\\\ /.', './ \\\\ \\.', '.\\\\ /\\.', '//. .\\\\', '/\\. .//', '.\\/ \\\\.']):
    swap = {'/': '\\', '\\': '/', '.': '.'}


    def turn(p):
        return tuple(''.join(swap[p[r][c]] for r in reversed(range(len(p)))) for c in range(len(p[0])))


    def flip(p):
        return tuple(''.join(swap[c] for c in reversed(row)) for row in p)


    same, p = set(), tuple(f[0].split())
    for _ in range(4):
        p = turn(p)
        same |= {p, flip(p)}
    return sum(k for k in range(1, 6) if tuple(f[k].split()) in same)


def check(f=['.\\ \\\\ /.', './ \\\\ \\.', '.\\\\ /\\.', '//. .\\\\', '/\\. .//', '.\\/ \\\\.']):
    def lines(t):
        out = set()
        for y, row in enumerate(t.split()):
            for x, c in enumerate(row):
                if c != '.':
                    out.add(frozenset({(x, y), (x + 1, y + 1)} if c == '\\' else {(x + 1, y), (x, y + 1)}))
        return out


    def shape(s):
        a, b = min(x for t in s for x, _ in t), min(y for t in s for _, y in t)
        return {frozenset((x - a, y - b) for x, y in t) for t in s}


    total = 0
    for k in range(1, 6):
        goal = shape(lines(f[k]))
        total += k * any(shape({frozenset((a * x + b * y, c * x + d * y) for x, y in t) for t in lines(f[0])}) == goal for a, b, c, d in product((-1, 0, 1), repeat=4) if abs(a) + abs(b) == abs(c) + abs(d) == 1 and abs(a * d - b * c) == 1)
    return total

