"""ข้อ 4 — From u < v comes −v < −u, and adding s < t gives s − v < t − u; s − u < t − v can fail (s = 0, t = 1, u = 0, v = 5).

``turned`` replaces u < v by u > v. The answer lists the statements that always hold. ``check`` tries small whole numbers."""
from itertools import product

PARAMS = {'turned': False}
ANSWER = 'ข'
VARIANTS = [{'turned': True}]


def solve(turned=False):
    return 'ก' if turned else 'ข'


def check(turned=False):
    cases = [(s, t, u, v) for s, t, u, v in product(range(-4, 5), repeat=4) if s < t and (u > v if turned else u < v)]
    true = [n for n, f in (('ก', lambda s, t, u, v: s - u < t - v), ('ข', lambda s, t, u, v: s - v < t - u))
            if all(f(*c) for c in cases)]
    return ', '.join(true)
