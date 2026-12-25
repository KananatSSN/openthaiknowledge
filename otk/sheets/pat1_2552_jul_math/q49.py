"""ข้อ 49 — ก and จ take places 1 and 5, so with ง third, ข is second and ค fourth: choice 2.

``place`` is the place of ง and ``order`` who of ข and ค comes first. The answer lists the choices that must hold. ``check`` lists all
orders."""
from itertools import permutations

PARAMS = {'place': 3, 'order': 'ขค'}
ANSWER = (2,)
VARIANTS = [{'place': 2}, {'place': 4}, {'order': 'คข'}]


def solve(place, order):
    left = [k for k in (2, 3, 4) if k != place]
    at = dict(zip(order, left))
    # ก and จ can change places, so 1 and 4 are never certain
    return tuple(i for i, r in enumerate((False, at['ข'] == 2, at['ค'] == 2, False), 1) if r)


def check(place, order):
    rows = [r for r in permutations('กขคงจ') if r[place - 1] == 'ง' and r.index(order[0]) < r.index(order[1])
            and r.index('ก') in (0, 4) and r.index('จ') in (0, 4)]
    claims = (('ก', 0), ('ข', 1), ('ค', 1), ('จ', 0))
    return tuple(i for i, (n, k) in enumerate(claims, 1) if all(r[k] == n for r in rows))
