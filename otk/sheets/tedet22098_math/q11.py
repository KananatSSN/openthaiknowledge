"""ข้อ 11 — The diagonals of a rhombus halve each other. The answer is the option number.

``check`` tests an example of each shape; o lists the statements."""
PARAMS = {'o': ('rhombus', 'trapezium', 'kite', 'rectangle', 'parallelogram')}
ANSWER = 1
VARIANTS = [{'o': ('trapezium', 'kite', 'rhombus', 'rectangle', 'parallelogram')}]


def solve(o=('rhombus', 'trapezium', 'kite', 'rectangle', 'parallelogram')):
    always = {'rhombus'}                       # the other statements hold only for special shapes
    return next(k for k, x in enumerate(o, 1) if x in always)


def check(o=('rhombus', 'trapezium', 'kite', 'rectangle', 'parallelogram')):
    shape = {'rhombus': (-5j, 2, 5j, -2), 'trapezium': (0, 9, 6 + 4j, 1 + 4j), 'kite': (-3j, 2, 1j, -2), 'rectangle': (0, 5, 5 + 2j, 2j), 'parallelogram': (0, 5, 7 + 3j, 2 + 3j)}
    dot = lambda u, v: (complex(u) * complex(v).conjugate()).real


    def holds(x):
        a, b, c, d = map(complex, shape[x])
        if x == 'rhombus':
            return a + c == b + d
        if x == 'trapezium':
            return abs(a - c) == abs(b - d)
        if x == 'rectangle':
            return abs(a - b) == abs(b - c)
        one, two = dot(b - a, d - a) / abs(b - a) / abs(d - a), dot(a - b, c - b) / abs(a - b) / abs(c - b)
        return abs(one + two) < 1e-9 if x == 'kite' else abs(one - two) < 1e-9


    fit = [k for k, x in enumerate(o, 1) if holds(x)]
    return fit[0] if len(fit) == 1 else None

