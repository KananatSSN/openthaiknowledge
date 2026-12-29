"""ข้อ 6 — จ้อย is punctual, wears no glasses and (since ↔ is false) no watch, so only "glasses but no watch" is false.

``same`` is the truth value of the second statement. The answer lists the false options by number.
``check`` lists the cases that fit."""
from itertools import product

PARAMS = {'same': False}
ANSWER = '5'
VARIANTS = [{'same': True}]


def solve(same=False):
    glasses, watch = False, same                 # punctual is true
    options = (not watch or not glasses, not watch or glasses, glasses == watch, not glasses and not watch,
               glasses and not watch)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if not t)


def check(same=False):
    rows = [(p, g, w) for p, g, w in product((0, 1), repeat=3) if p * (1 - g) == 1 and (p == w) == same]
    options = (lambda g, w: w * g == 0, lambda g, w: w * (1 - g) == 0, lambda g, w: g == w,
               lambda g, w: g + w == 0, lambda g, w: g * (1 - w) == 1)
    return ', '.join(str(i) for i, f in enumerate(options, 1) if not any(f(g, w) for _, g, w in rows))
