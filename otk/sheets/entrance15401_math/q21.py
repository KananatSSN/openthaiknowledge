"""ข้อ 21 — y² = −16x has its focus at (−4, 0) and the directrix x = 4. In 2, r² = −2; in 3 the foci are on the X axis; in 4 they are (±√13, 0).

``check`` tests points of the curves."""
from math import hypot, sqrt

PARAMS = {'c': 97}                              # the foci (±√c, 0) in statement 4
ANSWER = '1'
VARIANTS = [{'c': 13}]


def solve(c=97):
    return '5' if c == 13 else '1'              # with 13, more than one is right


def check(c=97):
    one = all(abs(hypot(-y * y / 16 + 4, y) - abs(-y * y / 16 - 4)) < 1e-9 for y in (-6, 0, 3, 10))
    two = 1 + 4 - 7 == 2 ** 2
    f = 3 * sqrt(3) / 2
    P = [(x, sqrt((9 - x * x) / 4)) for x in (0, 1, 2.5, 3)]
    three = len({round(hypot(x, y - f) + hypot(x, y + f), 6) for x, y in P}) == 1
    Q = [(x, 3 * sqrt(x * x / 4 - 1)) for x in (2, 3, 5)]
    four = all(abs(abs(hypot(x - sqrt(c), y) - hypot(x + sqrt(c), y)) - 4) < 1e-9 for x, y in Q)
    good = [str(i) for i, v in enumerate((one, two, three, four), 1) if v]
    return '5' if len(good) > 1 else good[0]
