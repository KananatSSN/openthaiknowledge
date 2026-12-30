"""ข้อ 10 — Parallel opposite sides and perpendicular diagonals: the rhombus. The answer is the option number.

``check`` tests examples with coordinates; names are the options."""
PARAMS = {'names': ('rectangle', 'kite', 'parallelogram', 'rhombus')}
ANSWER = 4
VARIANTS = [{'names': ('rhombus', 'kite', 'parallelogram', 'rectangle')}]


def solve(names=('rectangle', 'kite', 'parallelogram', 'rhombus')):
    return names.index('rhombus') + 1


def check(names=('rectangle', 'kite', 'parallelogram', 'rhombus')):
    shape = {'rectangle': (0, 3, 3 + 2j, 2j), 'kite': (0, 2 - 1j, 6, 2 + 1j), 'parallelogram': (0, 5, 6 + 2j, 1 + 2j), 'rhombus': (0, 5, 8 + 4j, 3 + 4j)}

    def fits(p):
        u, v = p[2] - p[0], p[3] - p[1]
        return p[0] + p[2] == p[1] + p[3] and abs(u.real * v.real + u.imag * v.imag) < 1e-9
    return next(k for k, n in enumerate(names, 1) if fits(shape[n]))

