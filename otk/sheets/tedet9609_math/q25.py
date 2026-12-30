"""ข้อ 25 — Monday 7, Tuesday 1, Friday 2 and Saturday 5.

``check`` starts with Friday; t is the total, and Monday and Saturday have more than b."""
from itertools import product

PARAMS = {'t': 32, 'b': 10}
ANSWER = 5
VARIANTS = [{'t': 33, 'b': 9}]


def solve(t=32, b=10):
    good = {s for m, u, f, s in product(range(10), repeat=4) if f + s == 15 - 8 and 2 * u == f and m + u + 9 + 15 == t and m + s > b and len({m, u, 9, 8, f, s}) == 6}
    assert len(good) == 1
    return good.pop()


def check(t=32, b=10):
    days = []
    for half in range(4):
        fri, sat = 2 * half, 7 - 2 * half
        mon = t - 15 - 9 - half
        if 0 <= mon < 8 and mon + sat > b and len({half, fri, sat, mon}) == 4:
            days.append(sat)
    return days[0] if len(days) == 1 else None

