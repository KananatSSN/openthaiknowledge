"""ข้อ 6 — The right angle moves from the lower right to the lower left. The answer is the option number.

``check`` follows the corner of the right angle; o lists the options by their corners."""
PARAMS = {'o': (((0, 0), (2, 0), (2, 2)), ((0, 2), (2, 2), (2, 0)), ((0, 0), (2, 0), (0, 2)), ((1, 0), (1, 2), (0, 1)), ((0, 1), (2, 1), (1, 0)))}
ANSWER = 3
VARIANTS = [{'o': (((0, 0), (2, 0), (0, 2)), ((0, 2), (2, 2), (2, 0)), ((0, 0), (2, 0), (2, 2)), ((1, 0), (1, 2), (0, 1)), ((0, 1), (2, 1), (1, 0)))}]


def solve(o=(((0, 0), (2, 0), (2, 2)), ((0, 2), (2, 2), (2, 0)), ((0, 0), (2, 0), (0, 2)), ((1, 0), (1, 2), (0, 1)), ((0, 1), (2, 1), (1, 0)))):
    turned = {(2 - x, y) for x, y in ((0, 0), (2, 0), (2, 2))}
    return next(k for k, t in enumerate(o, 1) if set(t) == turned)


def check(o=(((0, 0), (2, 0), (2, 2)), ((0, 2), (2, 2), (2, 0)), ((0, 0), (2, 0), (0, 2)), ((1, 0), (1, 2), (0, 1)), ((0, 1), (2, 1), (1, 0)))):
    def corner(t):
        for i in range(3):
            (a, b), (c, d), (e, f) = t[i], t[i - 1], t[i - 2]
            if (c - a) * (e - a) + (d - b) * (f - b) == 0:
                level = b in (d, f) and a in (c, e)
                return ('left' if a < max(c, e) else 'right', 'low' if b < max(d, f) else 'high') if level else None
    return [corner(t) for t in o].index(('left', 'low')) + 1

