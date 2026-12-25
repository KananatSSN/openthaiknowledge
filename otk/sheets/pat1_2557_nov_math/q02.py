"""ข้อ 2 — ก asks for x with x² + x < y² + y for every y in (0, 1), which fails at y = x. ข: 1 − xy − (x − y) = (1 − x)(1 + y) > 0
and the same with x and y exchanged: only ข.

The universe is (0, u). ``order`` 'EA' is ∃x∀y as printed and 'AE' is ∀y∃x. ``check`` tests a grid, with y = x or x = y/2 as
the deciding case for ก."""
from fractions import Fraction

PARAMS = {'u': 1, 'order': 'EA'}
ANSWER = 'ข'
VARIANTS = [{'order': 'AE'}, {'u': 2}, {'u': 2, 'order': 'AE'}]


def solve(u, order):
    return ('ก' if order == 'AE' else '') + ('ข' if u <= 1 else '') or 'ไม่มี'


def check(u, order):
    grid = [Fraction(u * k, 60) for k in range(1, 60)]
    less = lambda x, y: x * x - y * y < y - x
    if order == 'EA':
        first = any(all(less(x, y) for y in grid + [x / 2]) for x in grid)
    else:
        first = all(any(less(x, y) for x in grid + [y / 2]) for y in grid)
    second = all(abs(x - y) < 1 - x * y for x in grid for y in grid)
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
