"""ข้อ 25 — the clues give the code 324; the triangles follow middle = 2(top − left − right), and with top 10A = 30, left 5B = 10 and
right 4C = 16: X = 8.

The answer is X. 10A is read as 10 × A (reading it as the number 103 gives 14, also a choice). ``solve`` decodes by elimination;
``check`` tries every code."""

PARAMS = {'clues': (('594', 1, 0), ('572', 0, 1), ('435', 0, 2), ('109', 0, 0), ('913', 0, 1))}
ANSWER = 8
VARIANTS = [{'clues': (('594', 1, 0), ('572', 0, 1), ('435', 0, 2), ('109', 0, 0))}, {'clues': (('594', 1, 0), ('435', 0, 2), ('109', 0, 0), ('913', 0, 1))}, {'clues': (('572', 0, 1), ('435', 0, 2), ('109', 0, 0), ('913', 0, 1), ('594', 1, 0))}]
NOTE = 'The triangle rule is inferred from the three examples; 10A, 5B and 4C are read as products.'


def solve(clues=(('594', 1, 0), ('572', 0, 1), ('435', 0, 2), ('109', 0, 0), ('913', 0, 1))):
    from itertools import product
    def fb(c, g):
        right = sum(1 for i in range(3) if c[i] == g[i])
        common = sum(min(c.count(d), g.count(d)) for d in set(g))
        return right, common - right
    codes = ["".join(t) for t in product("0123456789", repeat=3) if all(fb("".join(t), g) == (r, w) for g, r, w in clues)]
    rule = lambda top, left, right: 2 * (top - left - right)
    assert rule(10, 3, 4) == 6 and rule(12, 2, 5) == 10 and rule(15, 3, 6) == 12
    out = {rule(10 * int(c[0]), 5 * int(c[1]), 4 * int(c[2])) for c in codes}
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(clues=(('594', 1, 0), ('572', 0, 1), ('435', 0, 2), ('109', 0, 0), ('913', 0, 1))):
    out = set()
    for n in range(1000):
        c = f"{n:03d}"
        ok = True
        for g, r, w in clues:
            right = sum(c[i] == g[i] for i in range(3))
            common = sum(min(c.count(d), g.count(d)) for d in set(g))
            ok &= (right, common - right) == (r, w)
        if ok:
            A, B, C = (int(ch) for ch in c)
            out.add(2 * (10 * A - 5 * B - 4 * C))
    return out.pop() if len(out) == 1 else tuple(sorted(out))
