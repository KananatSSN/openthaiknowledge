"""ข้อ 19 — Two turns show the front again; the corner goes to the upper left. The answer is the option number.

``check`` turns the corner points of the sheet; o lists the shape, the corner and whether the flap shows."""
PARAMS = {'o': (('wide', 'upper right', False), ('high', 'lower left', True), ('wide', 'upper left', True), ('high', 'upper left', False), ('wide', 'upper right', True))}
ANSWER = 3
VARIANTS = [{'o': (('wide', 'upper left', True), ('high', 'lower left', True), ('wide', 'upper right', False), ('high', 'upper left', False), ('wide', 'upper right', True))}]


def solve(o=(('wide', 'upper right', False), ('high', 'lower left', True), ('wide', 'upper left', True), ('high', 'upper left', False), ('wide', 'upper right', True))):
    level, side, flap = 'lower', 'right', True
    side, flap = 'left', not flap
    level, flap = 'upper', not flap
    return o.index(('wide', f'{level} {side}', flap)) + 1


def check(o=(('wide', 'upper right', False), ('high', 'lower left', True), ('wide', 'upper left', True), ('high', 'upper left', False), ('wide', 'upper right', True))):
    sheet = [(0, 0), (6, 0), (6, 4), (0, 4)]
    mark, turns = (6, 0), 0
    for line in ('upright', 'level'):
        move = (lambda p: (14 - p[0], p[1])) if line == 'upright' else (lambda p: (p[0], -4 - p[1]))
        sheet, mark, turns = [move(p) for p in sheet], move(mark), turns + 1
    xs, ys = [x for x, _ in sheet], [y for _, y in sheet]
    shape = 'wide' if max(xs) - min(xs) > max(ys) - min(ys) else 'high'
    place = ('upper ' if mark[1] == max(ys) else 'lower ') + ('right' if mark[0] == max(xs) else 'left')
    return o.index((shape, place, turns % 2 == 0)) + 1

