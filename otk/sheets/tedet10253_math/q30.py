"""ข้อ 30 — Two boys and nine girls.

``check`` tests all pairs of unknown numbers; b is the number of boys."""
from itertools import product

PARAMS = {'b': 35}
ANSWER = 11
VARIANTS = [{'b': 37}]


def solve(b=35):
    girls_d = 43 - 9 - 8 - 6 - 7
    boys = b - 10 - 5 - (17 - girls_d)
    good = []
    for x in range(boys + 1):
        table = [x, 9, x + 9, boys - x, 8, boys - x + 8, 10, 6, 16, 17 - girls_d, girls_d, 17, 5, 7, 12, b, 43, b + 43]
        if len(set(table)) == len(table):
            good.append(x + 9)
    assert len(good) == 1
    return good[0]


def check(b=35):
    found = []
    for x, y, z, w in product(range(30), range(30), range(18), range(13)):
        if x + y + 10 + (17 - z) + 5 == b and 9 + 8 + 6 + z + w == 43 and 5 + w == 12:
            cells = {x, 9, x + 9, y, 8, y + 8, 10, 6, 16, 17 - z, z, 17, 5, w, 12, b, 43, b + 43}
            if len(cells) == 18:
                found.append(x + 9)
    return found[0] if len(found) == 1 else None
