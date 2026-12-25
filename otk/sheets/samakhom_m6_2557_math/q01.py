"""ข้อ 1 — the set is the part of A that is outside B or inside C: A − (B − C), choice 3.

``left`` is the set in the stem as nested (sign, left, right). The answer lists the equal choices. ``solve`` uses the 8 regions as bits;
``check`` uses sets."""
from itertools import product

PARAMS = {'left': ('|', ('-', ('-', 'A', 'B'), 'C'), ('&', 'A', 'C'))}
ANSWER = (3,)
VARIANTS = [{'left': ('-', 'A', ('|', 'B', 'C'))}, {'left': ('|', ('-', 'A', 'C'), ('&', 'A', 'B'))},
            {'left': ('|', ('-', 'A', 'B'), ('-', 'A', 'C'))}]
CHOICES = (('-', ('-', 'A', 'C'), 'B'), ('-', 'A', ('-', 'C', 'B')), ('-', 'A', ('-', 'B', 'C')), ('-', 'A', ('&', 'B', 'C')))


def value(form, sets, minus):
    if isinstance(form, str):
        return sets[form]
    sign, p, q = form
    p, q = value(p, sets, minus), value(q, sets, minus)
    return minus(p, q) if sign == '-' else p & q if sign == '&' else p | q


def solve(left):
    regions = {'A': 0b11110000, 'B': 0b11001100, 'C': 0b10101010}
    minus = lambda p, q: p & ~q
    return tuple(i for i, c in enumerate(CHOICES, 1) if value(c, regions, minus) == value(left, regions, minus))


def check(left):
    good = [True] * 4
    for places in product(range(8), repeat=3):            # where each of three members lies
        sets = {name: {m for m, r in enumerate(places) if r >> k & 1} for k, name in enumerate('ABC')}
        for i, c in enumerate(CHOICES):
            good[i] &= value(c, sets, set.difference) == value(left, sets, set.difference)
    return tuple(i for i, g in enumerate(good, 1) if g)
