"""ข้อ 20 — The flag with two stripes and the six-pointed star. The answer is the option number.

``check`` turns the points of each emblem over; o lists the emblems."""
from math import cos, pi, sin

PARAMS = {'o': ('panama', 'uk', 'star5', 'star6', 'korea')}
ANSWER = 4
VARIANTS = [{'o': ('panama', 'uk', 'star6', 'star5', 'korea')}]


def solve(o=('panama', 'uk', 'star5', 'star6', 'korea')):
    # (left and right match, top and bottom match)
    folds = {'panama': (False, False), 'uk': (False, False), 'star5': (True, False), 'star6': (True, True), 'korea': (False, False)}
    return [folds[w] for w in o].index((True, True)) + 1


def check(o=('panama', 'uk', 'star5', 'star6', 'korea')):
    # emblems as points with a colour
    ring = lambda n: {(round(1000 * cos(pi / 2 + 2 * pi * k / n)), round(1000 * sin(pi / 2 + 2 * pi * k / n)), 0) for k in range(n)}
    marks = {'panama': {(-1, 1, 1), (1, 1, 2), (-1, -1, 3), (1, -1, 4)}, 'uk': {(-4, 3, 1), (-3, 4, 2), (4, 3, 2), (3, 4, 1), (-4, -3, 2), (-3, -4, 1), (4, -3, 1), (3, -4, 2)},
             'star5': ring(5), 'star6': ring(6), 'korea': {(0, 1, 1), (0, -1, 2), (-2, 2, 3), (2, 2, 4), (-2, -2, 5), (2, -2, 6)}}
    def same(s):
        return s == {(-x, y, c) for x, y, c in s} == {(x, -y, c) for x, y, c in s}
    return next(k for k, w in enumerate(o, 1) if same(marks[w]))

