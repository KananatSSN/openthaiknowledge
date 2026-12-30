"""ข้อ 10 — In a kite only one diagonal is halved. The answer is the option number.

``check`` tests examples given by the four half diagonals; names are the options."""
PARAMS = {'names': ('square', 'rectangle', 'kite', 'rhombus')}
ANSWER = 3
VARIANTS = [{'names': ('kite', 'rectangle', 'square', 'rhombus')}]


def solve(names=('square', 'rectangle', 'kite', 'rhombus')):
    return names.index('kite') + 1


def check(names=('square', 'rectangle', 'kite', 'rhombus')):
    half = {'square': (2, 2, 2, 2, True), 'rectangle': (3, 3, 3, 3, False), 'kite': (2, 1, 2, 4, True), 'rhombus': (3, 1, 3, 1, True)}
    return next(k for k, n in enumerate(names, 1) if half[n][4] and (half[n][0] == half[n][2]) != (half[n][1] == half[n][3]))

