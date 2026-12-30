"""ข้อ 21 — Six holes. The answer is the option number.

``check`` unfolds the paper step by step; o describes the options."""
PARAMS = {'o': ['corners middle', 'middle', 'corners', 'four one', 'top middle']}
ANSWER = 5
VARIANTS = [{'o': ['middle', 'corners', 'four one', 'top middle', 'corners middle']}]


def solve(o=['corners middle', 'middle', 'corners', 'four one', 'top middle']):
    # the paper is 8 by 8 with the middle at (4, 4); the hole is 1 left of and 1 below the middle
    def folded(x, y):
        if x + 8 - y < 4:
            x, y = y - 4, x + 4
        if 8 - x + 8 - y < 4:
            x, y = 12 - y, 12 - x
        if y > 4:
            y = 8 - y
        return min(x, 8 - x), y


    holes = {(x, y) for x in range(9) for y in range(9) if folded(x, y) == (3, 3)}
    middle, top, low = {(3, 3), (3, 5), (5, 3), (5, 5)}, {(1, 7), (7, 7)}, {(1, 1), (7, 1)}
    name = {'corners middle': middle | top | low, 'middle': middle, 'corners': top | low, 'four one': {(2, 2), (2, 6), (6, 2), (6, 6), (4, 4)}, 'top middle': middle | top}
    return next(k for k, w in enumerate(o, 1) if name[w] == holes)


def check(o=['corners middle', 'middle', 'corners', 'four one', 'top middle']):
    holes = {(-1, -1)}
    holes |= {(-x, y) for x, y in holes}
    upper = {(x, -y) for x, y in holes}
    # under the upper holes lie the two folded corners; their creases are y = x + 4 and y = 4 − x
    flaps = {(y - 4, x + 4) if x < 0 else (4 - y, 4 - x) for x, y in upper}
    holes |= upper | flaps
    near = sum(abs(x) + abs(y) == 2 for x, y in holes)
    top = sum(y == 3 for _, y in holes)
    low = sum(y == -3 for _, y in holes)
    fits = {(4, 2, 2): 'corners middle', (4, 0, 0): 'middle', (0, 2, 2): 'corners', (4, 2, 0): 'top middle'}
    return o.index(fits[near, top, low]) + 1

