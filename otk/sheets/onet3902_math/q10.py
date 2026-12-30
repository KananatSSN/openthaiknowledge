"""ข้อ 10 — Equal diagonals that halve each other make a rectangle, and it is no square. The answer is the option number.

``check`` tests examples with coordinates; names are the options."""
PARAMS = {'names': ('rhombus', 'trapezium', 'kite', 'rectangle')}
ANSWER = 4
VARIANTS = [{'names': ('rectangle', 'trapezium', 'kite', 'rhombus')}]


def solve(names=('rhombus', 'trapezium', 'kite', 'rectangle')):
    return names.index('rectangle') + 1


def check(names=('rhombus', 'trapezium', 'kite', 'rectangle')):
    shape = {'rhombus': (0, 5, 8 + 4j, 3 + 4j), 'trapezium': (0, 4, 3 + 2j, 1 + 2j), 'kite': (0, 2 - 1j, 6, 2 + 1j), 'rectangle': (0, 3, 3 + 2j, 2j)}

    def fits(p):
        u, v = p[2] - p[0], p[3] - p[1]
        return abs(abs(u) - abs(v)) < 1e-9 and p[0] + p[2] == p[1] + p[3] and abs(u.real * v.real + u.imag * v.imag) > 1e-9
    return next(k for k, n in enumerate(names, 1) if fits(shape[n]))

