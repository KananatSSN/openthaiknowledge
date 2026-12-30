"""ข้อ 4 — Buttons 3, 9 and 11.

``check`` crosses out the buttons that do not fit; b lists the shapes (c round, s square) with the holes."""
PARAMS = {'b': ('c2', 's2', 's4', 'c4', 's2', 'c2', 'c2', 's2', 's4', 'c2', 's4', 'c4')}
ANSWER = 3
VARIANTS = [{'b': ('c2', 's2', 's4', 'c4', 's2', 'c2', 'c2', 's2', 's4', 'c2', 'c4', 'c4')}]


def solve(b=('c2', 's2', 's4', 'c4', 's2', 'c2', 'c2', 's2', 's4', 'c2', 's4', 'c4')):
    return sum(x[0] == 's' and int(x[1]) > 3 for x in b)


def check(b=('c2', 's2', 's4', 'c4', 's2', 'c2', 'c2', 's2', 's4', 'c2', 's4', 'c4')):
    left = list(b)
    for x in b:
        if x.startswith('c') or x[1] in '123':
            left.remove(x)
    return len(left)

