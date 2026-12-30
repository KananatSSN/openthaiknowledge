"""ข้อ 19 — All rows together make 53, the other columns 39.

``check`` tries the four values; z lists the sums of the rows and of the columns 1, 3 and 4."""
from itertools import product

PARAMS = {'z': (18, 16, 19, 10, 13, 16)}
ANSWER = 14
VARIANTS = [{'z': (18, 17, 16, 10, 9, 16)}]


def solve(z=(18, 16, 19, 10, 13, 16)):
    return sum(z[:3]) - sum(z[3:])


def check(z=(18, 16, 19, 10, 13, 16)):
    for d, t, s, c in product(range(1, 15), repeat=4):
        if (d + t + s + c, 2 * d + s + c, 2 * s + c + t, 2 * d + s, 2 * s + t, 2 * c + s) == z:
            return t + d + c
    return None

