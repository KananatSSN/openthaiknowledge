"""ข้อ 10 — The top becomes the bottom and the long side stays on the left. The answer is the option number.

``check`` turns the four corners over; o lists the level side and the longer side."""
PARAMS = {'o': (('top', 'left'), ('top', 'right'), ('bottom', 'right'), ('bottom', 'left'))}
ANSWER = 4
VARIANTS = [{'o': (('top', 'left'), ('bottom', 'left'), ('bottom', 'right'), ('top', 'right'))}]


def solve(o=(('top', 'left'), ('top', 'right'), ('bottom', 'right'), ('bottom', 'left'))):
    level, longer = 'top', 'left'
    level = {'top': 'bottom', 'bottom': 'top'}[level]
    return o.index((level, longer)) + 1


def check(o=(('top', 'left'), ('top', 'right'), ('bottom', 'right'), ('bottom', 'left'))):
    corners = [(0, 6), (6, 6), (6, 3), (0, 0)]
    turned = [(x, -y) for x, y in corners]
    left = [y for x, y in turned if x == 0]
    right = [y for x, y in turned if x == 6]
    name = ('bottom' if min(left) == min(right) else 'top', 'left' if max(left) - min(left) > max(right) - min(right) else 'right')
    return next(k for k, w in enumerate(o, 1) if w == name)

