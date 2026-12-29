"""ข้อ 15 — 1/x is a real number, and x + 1 takes any. √x can be 0, and x + 1 can be negative or 0.

``check`` compares values and domains on a grid."""
from math import sqrt

PARAMS = {'rule': 'inside'}                     # the range must lie inside the domain, or only meet it
ANSWER = '1'
VARIANTS = [{'rule': 'meets'}]


def solve(rule='inside'):
    return '1' if rule == 'inside' else '1, 2, 3, 4'


def check(rule='inside'):
    G = [k / 2 for k in range(-10, 11)]
    F = {'f': (lambda x: True, lambda x: x + 1), 'g': (lambda x: x >= 0, sqrt), 'h': (lambda x: x != 0, lambda x: 1 / x)}
    test = all if rule == 'inside' else any
    return ', '.join(str(i) for i, (outer, inner) in enumerate(('fh', 'hg', 'gf', 'hf'), 1)
                     if test(F[outer][0](F[inner][1](x)) for x in G if F[inner][0](x)))
