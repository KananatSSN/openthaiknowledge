"""ข้อ 9 — The second figure has no square of four cubes left. The answer is the option number.

``check`` moves every cube to every free place; o lists the figures."""
PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 2
VARIANTS = [{'o': (0, 2, 3, 1, 4)}]


LIZ = '000 100 010 110 210 011 111'
FIGURES = ('000 100 200 010 110 210 111', '000 010 020 120 220 320 021', '000 010 110 020 120 021 121',
           '000 100 010 110 210 310 111', '000 010 110 210 011 111 012')


def cubes(text):
    return frozenset(tuple(map(int, t)) for t in text.split())


def moved(s):
    low = [min(c[i] for c in s) for i in range(3)]
    return frozenset(tuple(c[i] - low[i] for i in range(3)) for c in s)


def turns(s):
    # all 24 positions of a figure
    todo, seen = [moved(s)], set()
    while todo:
        t = todo.pop()
        if t not in seen:
            seen.add(t)
            todo += [moved({(-y, x, z) for x, y, z in t}), moved({(x, -z, y) for x, y, z in t})]
    return seen


def solve(o=(0, 1, 2, 3, 4)):
    liz = cubes(LIZ)
    def one_move(s):
        for t in turns(s):
            for a in t:
                for b in liz:
                    d = [a[i] - b[i] for i in range(3)]
                    if len(t & {tuple(c[i] + d[i] for i in range(3)) for c in liz}) >= 6:
                        return True
        return False
    bad = [k for k, i in enumerate(o, 1) if not one_move(cubes(FIGURES[i]))]
    return bad[0] if len(bad) == 1 else None


def check(o=(0, 1, 2, 3, 4)):
    liz = cubes(LIZ)
    near = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    made = set()
    for c in liz:
        rest = liz - {c}
        for x, y, z in rest:
            for a, b, d in near:
                if (x + a, y + b, z + d) not in rest:
                    made.add(moved(rest | {(x + a, y + b, z + d)}))
    bad = [k for k, i in enumerate(o, 1) if not turns(cubes(FIGURES[i])) & made]
    return bad[0] if len(bad) == 1 else None

