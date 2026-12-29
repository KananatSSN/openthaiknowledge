"""ข้อ 23 — f(x) = 1/(1 − x) − 1 is one-to-one with inverse 1 − 1/(1 + x), the determinant of choice 2.

``top`` is the upper right entry of f. The answer lists the true choices. ``check`` tests the claims at sample points."""
from fractions import Fraction

PARAMS = {'top': 1}
ANSWER = '2'
VARIANTS = [{'top': 2}]
POINTS = [Fraction(n, 7) for n in range(-30, 31) if n not in (0, 7, -7)]


def solve(top=1):
    # y = 1/(1 − x) − top, so x = 1 − 1/(y + top); f is always one-to-one, which rules out 3 and 4
    return '2' if top == 1 else 'ไม่มี'


def check(top=1):
    def f(x):
        return 1 / (1 - x) - top
    values = [f(x) for x in POINTS]
    one = len(set(values)) == len(values)

    def undoes(g):
        return all(1 + y != 0 and y != 0 and g(y) == x for x, y in zip(POINTS, values) if y not in (0, -1))
    true = []
    if one and undoes(lambda y: 1 / f(y) if y != 1 and f(y) else None):
        true.append('1')
    if one and undoes(lambda y: 1 - 1 / (1 + y)):
        true.append('2')
    if not one:
        true += ['3', '4']
    return ', '.join(true) or 'ไม่มี'
