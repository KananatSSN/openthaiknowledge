"""ข้อ 16 — Touching faces 6, 5, 6, 5 leave 12 on the sides, and the tops are 3, 4, 3, 4.

``check`` turns four real dice in all ways; e is added to every face, 0 for ordinary dice."""
from itertools import product

PARAMS = {'e': 0}
ANSWER = 26
VARIANTS = [{'e': 1}]


def solve(e=0):
    # the value v lies on axis 1, 2 or 3 and has a sign; the three axes of a real die have a fixed sense
    axis = lambda v: (min(v, 7 - v), 1 if v < 4 else -1)


    def top(u, v, mirror):
        (a, s), (b, t) = axis(u), axis(v)
        if a == b:
            return None
        third = 6 - a - b
        sense = 1 if (a, b) in ((1, 2), (2, 3), (3, 1)) else -1
        return third if s * t * sense * mirror == 1 else 7 - third


    best = 999
    for p, r, s, t in product(range(1, 7), repeat=4):
        tops = [top(p, t, 1), top(p, r, -1), top(s, r, 1), top(s, t, -1)]
        if None not in tops:
            best = min(best, 4 * 14 - 2 * (p + r + s + t) + sum(tops))
    return best + 12 * e


def check(e=0):
    dice, todo = set(), [tuple(v + e for v in (3, 4, 2, 5, 1, 6))]     # +x, -x, +y, -y, +z, -z
    while todo:
        d = todo.pop()
        if d not in dice:
            dice.add(d)
            a, b, c, f, g, h = d
            todo += [(c, f, b, a, g, h), (g, h, c, f, b, a)]
    best = 999
    for a in dice:
        for b in dice:
            if a[0] == b[1]:
                for c in dice:
                    if a[2] == c[3]:
                        for d in dice:
                            if c[0] == d[1] and b[2] == d[3]:
                                side = a[1] + a[3] + b[0] + b[3] + c[1] + c[2] + d[0] + d[2]
                                best = min(best, side + a[4] + b[4] + c[4] + d[4])
    return best

