"""ข้อ 30 — A zero determinant means two parallel lines, or the same line twice: no solution, or endlessly many.

``check`` goes through small coefficients and counts solutions by elimination."""
from itertools import product

PARAMS = {'singular': True}
ANSWER = '4'
VARIANTS = [{'singular': False}]


def solve(singular=True):
    return '4' if singular else 'ไม่มี'          # only one solution otherwise


def check(singular=True):
    kinds = set()
    R = (-2, -1, 0, 1, 2)
    for a, b, c, d, u, v in product(R, repeat=6):
        if (a * d - b * c == 0) != singular:
            continue
        if singular:
            bad = a * v != c * u or b * v != d * u or (not (a or b) and u) or (not (c or d) and v)
            kinds.add(1 if bad else 3)
        else:
            kinds.add(2)
    return {(1,): '1', (3,): '2', (1, 2): '3', (1, 3): '4'}.get(tuple(sorted(kinds)), 'ไม่มี')
