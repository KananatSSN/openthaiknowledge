"""ข้อ 3 — r₁ sends 1 to both 2 and 3 and r₄ (|y| = x) sends 1 to ±1; r₂ and r₃ are functions: 2.

The answer is how many of the relations are functions. ``solve`` reasons per kind (finite pairs, y = x² + 1,
|y| = x); ``check`` samples x on a grid and collects every y for each x."""

PARAMS = {'finite': (((1, 2), (1, 3), (2, 4), (3, 6), (5, 10)), ((1, 1), (2, 1), (3, 1), (4, 4), (5, 5))),
          'formulas': ('y=x^2+1', '|y|=x')}
ANSWER = 2
VARIANTS = [{'finite': (((1, 2), (2, 2)),)}, {'formulas': ('y=x^2+1', 'y^2=x', 'y=|x|')},
            {'finite': (((0, 0), (0, 0), (1, 5)), ((2, 3), (2, 4))), 'formulas': ()}]

SOLVE_Y = {'y=x^2+1': lambda x: {x * x + 1}, '|y|=x': lambda x: {x, -x} if x >= 0 else set(),
           'y^2=x': lambda x: {x ** 0.5, -x ** 0.5} if x >= 0 else set(), 'y=|x|': lambda x: {abs(x)}}
IS_FUNCTION = {'y=x^2+1': True, '|y|=x': False, 'y^2=x': False, 'y=|x|': True}


def solve(finite=PARAMS['finite'], formulas=PARAMS['formulas']):
    n = sum(1 for r in finite if len({x for x, _ in r}) == len(set(r)))
    return n + sum(IS_FUNCTION[f] for f in formulas)


def check(finite=PARAMS['finite'], formulas=PARAMS['formulas']):
    n = 0
    for r in finite:
        ys = {}
        for x, y in r:
            ys.setdefault(x, set()).add(y)
        n += all(len(v) == 1 for v in ys.values())
    for f in formulas:
        n += all(len(SOLVE_Y[f](x / 4)) <= 1 for x in range(-40, 41))
    return n
