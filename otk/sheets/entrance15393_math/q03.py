"""ข้อ 3 — f ∩ g = {(2, 0)}, which is not in h, and joins h to a function; f ∩ h = {(−2, 0)} clashes with g(−2) = −4.

``check`` builds the relations on a grid of quarters."""
from math import sqrt

PARAMS = {'left': True}                         # h on x ≤ 0, or on x ≥ 0
ANSWER = '2'
VARIANTS = [{'left': False}]


def solve(left=True):
    return '2' if left else '3'                 # on x ≥ 0 h meets x = 2 with −4, and f ∩ h is empty


def check(left=True):
    X = [k / 4 for k in range(-16, 17)]
    f = {(x, sqrt(4 - x * x)) for x in X if abs(x) <= 2}
    g = {(x, x - 2) for x in X}
    h = {(x, -x - 2) for x in X if (x <= 0 if left else x >= 0)}
    opts = ((f & g) & h, (f & g) | h, (f & h) | g, (f | g) | h)
    return ', '.join(str(i) for i, r in enumerate(opts, 1) if r and len({x for x, _ in r}) == len(r))
