"""ข้อ 3 — The largest card of every place.

``check`` makes all numbers; a, b, c list the cards."""
from itertools import product

PARAMS = {'a': (4, 7, 5, 6, 3, 9), 'b': (3, 1, 6, 4, 8, 5), 'c': (2, 6, 5, 3, 4, 7)}
ANSWER = 987
VARIANTS = [{'c': (2, 6, 5, 3, 4, 1)}]


def solve(a=(4, 7, 5, 6, 3, 9), b=(3, 1, 6, 4, 8, 5), c=(2, 6, 5, 3, 4, 7)):
    return 100 * max(a) + 10 * max(b) + max(c)


def check(a=(4, 7, 5, 6, 3, 9), b=(3, 1, 6, 4, 8, 5), c=(2, 6, 5, 3, 4, 7)):
    return max(100 * x + 10 * y + z for x, y, z in product(a, b, c))

