"""ข้อ 8 — B leaves out 2, so the only positive value is 1 and ก holds; f is not increasing and cannot be one-to-one.

A runs from −1 to ``top``, which is not in B. The answer lists the statements that must hold.
``check`` goes through every function."""
from itertools import product

PARAMS = {'top': 2, 'left': 1, 'right': -1}
ANSWER = 'ก'
VARIANTS = [{'top': 3}, {'left': 0}, {'left': 0, 'right': 1}]


def solve(top=2, left=1, right=-1):
    # B is smaller than A, so f repeats a value: no inverse, not increasing
    return 'ก' if top - 1 == 1 else 'ไม่มี'


def check(top=2, left=1, right=-1):
    A = range(-1, top + 1)
    fs = [dict(zip(A, v)) for v in product(range(-1, top), repeat=len(A))]
    fs = [f for f in fs if f[-1] == left and f[1] == right]
    first = all(f[top] == 1 for f in fs if f[top] > 0)
    second = all(all(f[x] < f[x + 1] for x in range(-1, top)) for f in fs)
    third = all(len(set(f.values())) == len(A) for f in fs)
    return ', '.join(k for k, t in (('ก', first), ('ข', second), ('ค', third)) if t) or 'ไม่มี'
