"""ข้อ 16 — The mirror swaps left and right. The answer is the option number.

``check`` turns the points of a letter; o lists where the options send the point (x, y)."""
PARAMS = {'o': (('y', '-x'), ('x', 'y'), ('-x', 'y'), ('-x', '-y'), ('x', '-y'))}
ANSWER = 3
VARIANTS = [{'o': (('-x', 'y'), ('x', 'y'), ('y', '-x'), ('-x', '-y'), ('x', '-y'))}]


def solve(o=(('y', '-x'), ('x', 'y'), ('-x', 'y'), ('-x', '-y'), ('x', '-y'))):
    return o.index(('-x', 'y')) + 1


def check(o=(('y', '-x'), ('x', 'y'), ('-x', 'y'), ('-x', '-y'), ('x', '-y'))):
    letter = {(0, 0), (0, 1), (0, 2), (1, 2), (1, 1)}    # a P
    def drawn(w):
        return {tuple({'x': x, '-x': -x, 'y': y, '-y': -y}[s] for s in w) for x, y in letter}
    return next(k for k, w in enumerate(o, 1) if {(-x, y) for x, y in drawn(w)} == letter)

