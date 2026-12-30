"""ข้อ 24 — All but 800 g. The answer is the option number.

``check`` builds the sums weight by weight; o lists the options."""
from itertools import product

PARAMS = {'o': [100, 500, 600, 800, 900]}
ANSWER = 4
VARIANTS = [{'o': [500, 600, 800, 900, 100]}]


def solve(o=[100, 500, 600, 800, 900]):
    can = {abs(200 * a + 400 * b + 700 * c) for a, b, c in product((-1, 0, 1), repeat=3)}
    return next(k for k, x in enumerate(o, 1) if x not in can)


def check(o=[100, 500, 600, 800, 900]):
    can = {0}
    for w in (200, 400, 700):
        can |= {x + w for x in can} | {x - w for x in can}
    bad = [k for k, x in enumerate(o, 1) if x not in can]
    return bad[0] if len(bad) == 1 else None

