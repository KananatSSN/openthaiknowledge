"""ข้อ 1 — (A ∩ B) − C = A ∩ B ∩ C′ = (A − C) ∩ (B − C): choice 2. The others fail.

``op`` is what stands between A and B in choice 2: 'and' as printed, or another operation. The answer lists the true choices.
``check`` goes through all sets of two elements."""
from itertools import product

PARAMS = {'op': 'and'}
ANSWER = (2,)
VARIANTS = [{'op': 'or'}, {'op': 'minus'}, {'op': 'left'}]


def solve(op):
    f = {'and': lambda a, b: a and b, 'or': lambda a, b: a or b, 'minus': lambda a, b: a and not b, 'left': lambda a, b: a}[op]
    good = [True] * 4
    for a, b, c in product((True, False), repeat=3):      # one element, in or out of each set
        rows = ((a and not (b or c)) == ((a and not b) or (a and not c)),
                (f(a, b) and not c) == ((a and not c) and (b and not c)),
                (a and not (b and not c)) == (a and not b and not c),
                ((a or b) and not c) == (a or (b and not c)))
        good = [g and r for g, r in zip(good, rows)]
    return tuple(i for i, g in enumerate(good, 1) if g)


def check(op):
    U = frozenset((0, 1))
    subsets = [frozenset(s) for s in ((), (0,), (1,), (0, 1))]
    f = {'and': lambda a, b: a & b, 'or': lambda a, b: a | b, 'minus': lambda a, b: a - b, 'left': lambda a, b: a}[op]
    rows = (lambda a, b, c: a - (b | c) == (a - b) | (a - c), lambda a, b, c: f(a, b) - c == (a - c) & (b - c),
            lambda a, b, c: a - (b - c) == a & ((U - b) & (U - c)), lambda a, b, c: (a | b) - c == a | (b - c))
    return tuple(i for i, g in enumerate(rows, 1) if all(g(*t) for t in product(subsets, repeat=3)))
