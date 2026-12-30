"""ข้อ 8 — All rows together give 58, so A = 58 − 17 − 10 − 13 = 18.

``check`` finds the four numbers first."""
from itertools import product

PARAMS = {'rows': (13, 15, 11, 19), 'cols': (17, 10, 13)}
ANSWER = 18
VARIANTS = [{'rows': (12, 14, 13, 15), 'cols': (16, 13, 12)}]


def solve(rows=(13, 15, 11, 19), cols=(17, 10, 13)):
    return sum(rows) - sum(cols)


def check(rows=(13, 15, 11, 19), cols=(17, 10, 13)):
    out = set()
    for s, x, o in product(range(1, 20), repeat=3):   # square, star, ring; the triangle follows
        v = rows[2] - o - 2 * s
        table = ((s, x, x, o), (o, s, v, x), (v, o, s, s), (v, o, x, x))
        c = [sum(r[k] for r in table) for k in range(4)]
        if tuple(map(sum, table)) == rows and (c[0], c[1], c[3]) == cols:
            out.add(c[2])
    return out.pop() if len(out) == 1 else None

