"""ข้อ 12 — Two pairs of parallel sides make a parallelogram; a trapezium has only one pair. The answer is the option number.

``check`` tests examples; names are the options."""
PARAMS = {'names': ('square', 'rectangle', 'trapezium', 'rhombus')}
ANSWER = 3
VARIANTS = [{'names': ('trapezium', 'rectangle', 'square', 'rhombus')}]


def solve(names=('square', 'rectangle', 'trapezium', 'rhombus')):
    return names.index('trapezium') + 1


def check(names=('square', 'rectangle', 'trapezium', 'rhombus')):
    shape = {'square': (0, 2, 2 + 2j, 2j), 'rectangle': (0, 3, 3 + 2j, 2j), 'trapezium': (0, 4, 3 + 2j, 1 + 2j), 'rhombus': (0, 5, 8 + 4j, 3 + 4j)}

    def halves(p):
        return p[0] + p[2] == p[1] + p[3]
    return next(k for k, n in enumerate(names, 1) if not halves(shape[n]))

