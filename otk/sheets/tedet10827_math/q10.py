"""ข้อ 10 — The hidden pile has 1 or 2 cubes. The answer is the option number.

``check`` looks along the line of sight; o lists the options."""
PARAMS = {'o': ('a', 'b', 'ab', 'bc', 'abc')}
ANSWER = 4
VARIANTS = [{'o': ('bc', 'a', 'b', 'ab', 'abc')}]


def solve(o=('a', 'b', 'ab', 'bc', 'abc')):
    hidden = {'a': 0, 'b': 1, 'c': 2}
    return o.index(''.join(k for k, h in hidden.items() if 0 < h < 3)) + 1


def check(o=('a', 'b', 'ab', 'bc', 'abc')):
    # (column, row from the front): height
    seen = {(0, 0): 2, (2, 0): 1, (0, 1): 3, (1, 1): 3, (2, 1): 1}
    top_view = {(0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (0, 2)}
    def fits(h):
        pile = dict(seen)
        if h:
            pile[0, 2] = h
        if set(pile) != top_view:
            return False
        # a cube is hidden when a cube lies one step right, one step to the front and one step up
        return all(pile.get((1, 1), 0) > z + 1 for z in range(h))
    return o.index(''.join(k for k, h in (('a', 0), ('b', 1), ('c', 2)) if fits(h))) + 1

