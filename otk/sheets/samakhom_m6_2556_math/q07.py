"""ข้อ 7 — both sides of choice 3 are the part of A and B outside C. The others fail: A∩B, A and, for choice 4, the part of A.

``claims`` holds the equations as nested (sign, left, right). The answer lists the true ones. ``solve`` uses the 8 regions as bits;
``check`` uses sets."""
from itertools import product

PARAMS = {'claims': ((('-', 'A', ('-', 'A', 'B')), 'B'), (('-', 'A', ('-', 'B', 'A')), ('-', 'A', 'B')),
                     (('&', 'A', ('-', 'B', 'C')), ('-', ('&', 'A', 'B'), ('&', 'A', 'C'))),
                     (('|', 'A', ('-', 'B', 'C')), ('-', ('|', 'A', 'B'), ('|', 'A', 'C'))))}
ANSWER = (3,)
VARIANTS = [{'claims': ((('-', 'A', ('-', 'A', 'B')), ('&', 'A', 'B')), (('-', 'A', ('-', 'B', 'A')), 'A'))},
            {'claims': ((('-', ('-', 'A', 'B'), 'C'), ('-', 'A', ('|', 'B', 'C'))), (('-', 'A', ('-', 'B', 'C')), ('-', 'A', 'B')))},
            {'claims': ((('|', 'A', ('-', 'B', 'A')), ('|', 'A', 'B')), (('&', 'A', 'B'), 'A'))}]


def value(form, sets, minus):
    if isinstance(form, str):
        return sets[form]
    sign, p, q = form
    p, q = value(p, sets, minus), value(q, sets, minus)
    return minus(p, q) if sign == '-' else p & q if sign == '&' else p | q


def solve(claims):
    regions = {'A': 0b11110000, 'B': 0b11001100, 'C': 0b10101010}
    minus = lambda p, q: p & ~q
    return tuple(i for i, (p, q) in enumerate(claims, 1) if value(p, regions, minus) == value(q, regions, minus))


def check(claims):
    good = [True] * len(claims)
    for places in product(range(8), repeat=3):            # where each of three members lies
        sets = {name: {m for m, r in enumerate(places) if r >> k & 1} for k, name in enumerate('ABC')}
        for i, (p, q) in enumerate(claims):
            good[i] &= value(p, sets, set.difference) == value(q, sets, set.difference)
    return tuple(i for i, g in enumerate(good, 1) if g)
