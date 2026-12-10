"""ข้อ 1.13 — (2 × 75 + 3 × 66)/5 = 69.6%, about 70% (option 3).

The answer is the nearest option. ``check`` melts grams."""

from fractions import Fraction

PARAMS = {'a': (75, 2), 'b': (66, 3), 'opts': (60, 65, 70, 85)}
ANSWER = 70
VARIANTS = [{'a': (90, 2)}, {'b': (50, 3)}, {'a': (80, 1), 'b': (60, 4)}]


def solve(a=(75, 2), b=(66, 3), opts=(60, 65, 70, 85)):
    v = Fraction(a[0] * a[1] + b[0] * b[1], a[1] + b[1])
    return min(opts, key=lambda o: abs(o - v))


def check(a=(75, 2), b=(66, 3), opts=(60, 65, 70, 85)):
    silver = a[0] / 100 * 100 * a[1] + b[0] / 100 * 100 * b[1]
    v = 100 * silver / (100 * (a[1] + b[1]))
    return min(opts, key=lambda o: abs(o - v))
