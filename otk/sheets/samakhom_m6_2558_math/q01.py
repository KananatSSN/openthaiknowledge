"""ข้อ 1 — a member of C is in the left side of choice 3 but in both A ∪ C and B ∪ C, so not in the right side: choice 3 is wrong.

``claims`` holds the equations as nested (sign, left, right), with ^ for Δ. The answer lists the wrong ones. ``solve`` uses the 8 regions
as bits; ``check`` uses sets."""
from itertools import product

PARAMS = {'claims': ((('^', 'A', 'B'), ('^', 'B', 'A')), (('^', 'A', ('^', 'B', 'C')), ('^', ('^', 'A', 'B'), 'C')),
                     (('|', ('^', 'A', 'B'), 'C'), ('^', ('|', 'A', 'C'), ('|', 'B', 'C'))),
                     (('&', ('^', 'A', 'B'), 'C'), ('^', ('&', 'A', 'C'), ('&', 'B', 'C'))))}
ANSWER = (3,)
VARIANTS = [{'claims': ((('^', 'A', 'A'), 'A'), (('^', ('|', 'A', 'B'), ('&', 'A', 'B')), ('^', 'A', 'B')))},
            {'claims': ((('^', 'A', ('|', 'B', 'C')), ('|', ('^', 'A', 'B'), ('^', 'A', 'C'))), (('^', ('^', 'A', 'B'), 'B'), 'A'))},
            {'claims': ((('&', 'A', 'B'), ('^', ('^', 'A', 'B'), ('|', 'A', 'B'))), (('^', 'A', 'B'), ('|', 'A', 'B')))}]


def value(form, sets):
    if isinstance(form, str):
        return sets[form]
    sign, p, q = form
    p, q = value(p, sets), value(q, sets)
    return p ^ q if sign == '^' else p & q if sign == '&' else p | q


def solve(claims):
    regions = {'A': 0b11110000, 'B': 0b11001100, 'C': 0b10101010}
    return tuple(i for i, (p, q) in enumerate(claims, 1) if value(p, regions) != value(q, regions))


def check(claims):
    bad = set()
    for places in product(range(8), repeat=3):            # where each of three members lies
        sets = {name: {m for m, r in enumerate(places) if r >> k & 1} for k, name in enumerate('ABC')}
        bad |= {i for i, (p, q) in enumerate(claims, 1) if value(p, sets) != value(q, sets)}
    return tuple(sorted(bad))
