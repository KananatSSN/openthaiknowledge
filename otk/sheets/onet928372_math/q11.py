"""ข้อ 11 — The diagonals must cross at right angles and halve each other: rhombus and square. The answer is the option number.

``check`` measures the four triangles of examples; pairs are the options."""
PARAMS = {'pairs': (('square', 'rectangle'), ('kite', 'square'), ('kite', 'rhombus'), ('rhombus', 'square'))}
ANSWER = 4
VARIANTS = [{'pairs': (('square', 'rhombus'), ('kite', 'square'), ('kite', 'rhombus'), ('rectangle', 'square'))}]


def solve(pairs=(('square', 'rectangle'), ('kite', 'square'), ('kite', 'rhombus'), ('rhombus', 'square'))):
    good = {'square', 'rhombus'}
    return next(k for k, p in enumerate(pairs, 1) if set(p) <= good)


def check(pairs=(('square', 'rectangle'), ('kite', 'square'), ('kite', 'rhombus'), ('rhombus', 'square'))):
    # half diagonals (left, up, right, down) and whether they are perpendicular
    shape = {'square': ((2, 2, 2, 2), True), 'rectangle': ((2, 2, 2, 2), False), 'kite': ((2, 1, 2, 3), True), 'rhombus': ((3, 1, 3, 1), True)}

    def four_equal(name):
        d, right = shape[name]
        return right and len({tuple(sorted((d[i], d[i - 1]))) for i in range(4)}) == 1
    return next(k for k, (a, b) in enumerate(pairs, 1) if four_equal(a) and four_equal(b))

