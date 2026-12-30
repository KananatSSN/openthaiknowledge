"""ข้อ 3 — In sixtieths: 160, 156, 110, 165, 162, so blue, green, white, black, red. The answer is the option number.

``check`` compares exact fractions; b is the 3 of the blue rope."""
from fractions import Fraction

PARAMS = {'b': 3}
ANSWER = 1
VARIANTS = [{'b': 2}]


def solve(b=3):
    v = {'white': 160, 'black': 156, 'red': 110, 'blue': 120 + 15 * b, 'green': 162}
    s = sorted(v, key=v.get, reverse=True)
    ok = (s[0] == 'blue', s[4] == 'green', s[1] == 'red', s[2] == 'black')
    return ok.index(True) + 1


def check(b=3):
    v = {'white': Fraction(8, 3), 'black': Fraction(13, 5), 'red': Fraction(11, 6), 'blue': 2 + Fraction(b, 4), 'green': Fraction(27, 10)}
    place = {a: 1 + sum(y > v[a] for y in v.values()) for a in v}
    return next(k for k, (a, p) in enumerate((('blue', 1), ('green', 5), ('red', 2), ('black', 3)), 1) if place[a] == p)

