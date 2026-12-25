"""ข้อ 1 — choice 3 is a tautology. 1: the implication is true. 2 fails for A true, B and C false. 4 needs A ∨ B on the right.

``end`` is the last letter of choice 3, ``join`` the word between A and B in choice 4. The answer lists the right choices.
``check`` works with 0 and 1."""
from itertools import product

PARAMS = {'end': 'C', 'join': 'and'}
ANSWER = (3,)
VARIANTS = [{'join': 'or'}, {'end': 'not C'}, {'end': 'B', 'join': 'or'}]


def solve(end, join):
    imp = lambda u, v: not u or v
    rows = list(product((True, False), repeat=3))
    last = {'B': lambda b, c: b, 'C': lambda b, c: c, 'not C': lambda b, c: not c}[end]
    mix = (lambda a, b: a and b) if join == 'and' else (lambda a, b: a or b)
    right = (all(not imp(b and c, imp(not a, c)) for a, b, c in rows if a == b),
             all(imp(a, (a and b) or b or c) for a, b, c in rows),
             all(imp(imp(a and b, c), imp(imp(a, b), imp(a, last(b, c)))) for a, b, c in rows),
             all((imp(a, c) and imp(b, c)) == imp(mix(a, b), c) for a, b, c in rows))
    return tuple(i for i, r in enumerate(right, 1) if r)


def check(end, join):
    good = [1] * 4
    for a, b, c in product((0, 1), repeat=3):
        e = {'B': b, 'C': c, 'not C': 1 - c}[end]
        if a == b:
            good[0] *= not b * c <= max(a, c)
        good[1] *= a <= max(b, c)
        good[2] *= (a * b <= c) <= ((a <= b) <= (a <= e))
        good[3] *= (max(a, b) <= c) == ((a * b if join == 'and' else max(a, b)) <= c)
    return tuple(i for i, g in enumerate(good, 1) if g)
