"""ข้อ 44 — 72 have normal sight, 60 of them women; 48 are short-sighted, 12 of them children: 72 in all.

The ratios are normal : short, women : men and children : adults. ``check`` deals people out one group at a time."""
from fractions import Fraction

PARAMS = {'n': 120, 'sight': (3, 2), 'women': (5, 1), 'children': (1, 3)}
ANSWER = 72
VARIANTS = [{'n': 240}, {'sight': (1, 1), 'women': (2, 1), 'children': (1, 4)}, {'children': (5, 3)}]


def solve(n, sight, women, children):
    part = lambda total, r: Fraction(total * r[0], sum(r))
    normal = part(n, sight)
    return part(normal, women) + part(n - normal, children)


def check(n, sight, women, children):
    deal = lambda people, r: [i for i in people if i % sum(r) < r[0]]
    normal = deal(range(n), sight)
    short = [i for i in range(n) if i not in set(normal)]
    return len(deal(range(len(normal)), women)) + len(deal(range(len(short)), children))
