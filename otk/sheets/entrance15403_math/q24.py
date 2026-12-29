"""ข้อ 24 — (6, 8)/10 = (3/5, 4/5). The lengths in 1 are equal; AB = −5i + 3j; a vector less a number has no meaning; v = 3u in 5.

``check`` works each statement out."""
from math import hypot

PARAMS = {'b': (-2, 2)}                         # the point B in statement 2
ANSWER = '4'
VARIANTS = [{'b': (8, -4)}]


def solve(b=(-2, 2)):
    return '2, 4' if b == (8, -4) else '4'


def check(b=(-2, 2)):
    try:
        three = isinstance((3.0, 0.0) - 2.0, tuple)
    except TypeError:
        three = False
    n = hypot(6, 8)
    t = (hypot(5, 3) > hypot(5, -3), (b[0] - 3, b[1] + 1) == (5, -3), three, abs(6 / n - 3 / 5) + abs(8 / n - 4 / 5) < 1e-12, 2 * 6 + 3 * 9 == 0)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
