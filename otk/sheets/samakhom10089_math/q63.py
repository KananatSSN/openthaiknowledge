"""ข้อ 63 — x³ − x + 6 = 0 only at x = −2, which is not in U; with r false, r → q is true: only statement 2.

``check`` evaluates both; extra adds −2 to U."""
from itertools import product

PARAMS = {'extra': False}
ANSWER = '2'
VARIANTS = [{'extra': True}]


def solve(extra=False):
    return '1, 2' if extra else '2'


def check(extra=False):
    U = [1, 2, -1] + ([-2] if extra else [])
    one = any(x ** 3 - x + 6 == 0 for x in U)
    r = False
    two = all(not p or (not r or q) for p, q in product((True, False), repeat=2))
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
