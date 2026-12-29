"""ข้อ 18 — g sends 1, 3, 6, 5 to 3, 7, 13, 11: y = 2x + 1.

``check`` tests the pairs on each rule."""
PARAMS = {'gf': (3, 7, 13, 11)}
ANSWER = '2'
VARIANTS = [{'gf': (3, 5, 8, 7)}, {'gf': (3, 11, 23, 19)}]


def solve(gf=(3, 7, 13, 11)):
    m = (gf[1] - gf[0]) // 2                    # from the inputs 1 and 3
    return {(1, 2): '1', (2, 1): '2', (4, -1): '3', (5, -2): '4'}[m, gf[0] - m]


def check(gf=(3, 7, 13, 11)):
    f = {-1: 1, 0: 3, 3: 6, 4: 5}
    g = {f[x]: y for x, y in zip(f, gf)}
    rules = (lambda x: x + 2, lambda x: 2 * x + 1, lambda x: 4 * x - 1, lambda x: 5 * x - 2)
    return ', '.join(str(i) for i, r in enumerate(rules, 1) if all(r(x) == y for x, y in g.items()))
