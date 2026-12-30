"""ข้อ 13 — The columns are 2, 3 and 3 cubes high. The answer is the option number.

``check`` puts the layers together; o lists the options as heights."""
PARAMS = {'o': ('322', '233', '212', '223', '221')}
ANSWER = 2
VARIANTS = [{'o': ('322', '223', '212', '233', '221')}]


def solve(o=('322', '233', '212', '223', '221')):
    layers = (('X..', 'XXX', 'XXX'), ('...', 'XXX', 'X.X'), ('...', '.X.', '..X'))
    view = [[any(row[c] == 'X' for row in layer) for c in range(3)] for layer in layers]
    return o.index(''.join(str(sum(v[c] for v in view)) for c in range(3))) + 1


def check(o=('322', '233', '212', '223', '221')):
    height = {(r, c): 0 for r in range(3) for c in range(3)}
    for z, places in enumerate(({(0, 0), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)}, {(1, 0), (1, 1), (1, 2), (2, 0), (2, 2)}, {(1, 1), (2, 2)}), 1):
        for p in places:
            assert height[p] == z - 1            # every cube stands on another one
            height[p] = z
    return next(k for k, s in enumerate(o, 1) if all(int(s[c]) == max(height[r, c] for r in range(3)) for c in range(3)))

