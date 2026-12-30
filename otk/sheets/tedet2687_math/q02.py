"""ข้อ 2 — Inner and outer figure change places and sizes, each keeps its colour. The answer is the option number.

``check`` compares every option feature by feature; o lists outer figure, its colour, inner figure, its colour, the place of the inner one."""
PARAMS = {'o': (('hexagon', 'black', 'triangle down', 'grey', 'middle'), ('triangle down', 'black', 'hexagon', 'grey', 'middle'), ('hexagon', 'grey', 'triangle', 'black', 'middle'), ('hexagon', 'grey', 'triangle', 'black', 'bottom'), ('hexagon', 'grey', 'star', 'black', 'middle'))}
ANSWER = 3
VARIANTS = [{'o': (('hexagon', 'grey', 'triangle', 'black', 'middle'), ('triangle down', 'black', 'hexagon', 'grey', 'middle'), ('hexagon', 'black', 'triangle down', 'grey', 'middle'), ('hexagon', 'grey', 'triangle', 'black', 'bottom'), ('hexagon', 'grey', 'star', 'black', 'middle'))}]


def solve(o=(('hexagon', 'black', 'triangle down', 'grey', 'middle'), ('triangle down', 'black', 'hexagon', 'grey', 'middle'), ('hexagon', 'grey', 'triangle', 'black', 'middle'), ('hexagon', 'grey', 'triangle', 'black', 'bottom'), ('hexagon', 'grey', 'star', 'black', 'middle'))):
    outer, inner = ('triangle', 'black'), ('hexagon', 'grey')
    return o.index(inner + outer + ('middle',)) + 1


def check(o=(('hexagon', 'black', 'triangle down', 'grey', 'middle'), ('triangle down', 'black', 'hexagon', 'grey', 'middle'), ('hexagon', 'grey', 'triangle', 'black', 'middle'), ('hexagon', 'grey', 'triangle', 'black', 'bottom'), ('hexagon', 'grey', 'star', 'black', 'middle'))):
    before, after = ('square', 'grey', 'circle', 'black'), ('circle', 'black', 'square', 'grey')
    move = [before.index(x) for x in after]
    start = ('triangle', 'black', 'hexagon', 'grey')
    fit = [k for k, x in enumerate(o, 1) if all(x[i] == start[j] for i, j in enumerate(move)) and x[4] == 'middle']
    return fit[0] if len(fit) == 1 else None

