"""ข้อ 2 — ณภัทร does not play, อาคม boxes, so วิทยา does not play table tennis: option 5 is the true one.

``same`` is the truth value of the second statement. The answer lists the true options by number.
``check`` lists the cases that fit."""
from itertools import product

PARAMS = {'same': True}
ANSWER = '5'
VARIANTS = [{'same': False}]


def solve(same=True):
    n, a, w = False, True, not same
    options = (not a or n, (not n) == w, not a and not w, w or n, n or not w)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if t)


def check(same=True):
    rows = [(n, a, w) for n, a, w in product((0, 1), repeat=3) if max(n, 1 - a) == 0 and (a == 1 - w) == same]
    options = (lambda n, a, w: a <= n, lambda n, a, w: 1 - n == w, lambda n, a, w: a + w == 0,
               lambda n, a, w: w + n > 0, lambda n, a, w: 1 - n <= 1 - w)
    return ', '.join(str(i) for i, f in enumerate(options, 1) if all(f(*r) for r in rows))
