"""ข้อ 13 — 3/7, 2/7 and 4/7. The answer is the option number.

``check`` counts the cards; o lists the orders."""
from fractions import Fraction

PARAMS = {'o': ('ABC', 'ACB', 'BAC', 'CAB', 'CBA')}
ANSWER = 4
VARIANTS = [{'o': ('CAB', 'ABC', 'ACB', 'BAC', 'CBA')}]


def solve(o=('ABC', 'ACB', 'BAC', 'CAB', 'CBA')):
    cards = (15, 6, 11, 18, 24, 9, 30)
    p = {'A': sum(x % 2 for x in cards), 'B': sum(x < 10 for x in cards), 'C': sum(x % 6 == 0 for x in cards)}
    return o.index(''.join(sorted(p, key=p.get, reverse=True))) + 1


def check(o=('ABC', 'ACB', 'BAC', 'CAB', 'CBA')):
    p = {'A': Fraction(len({15, 11, 9}), 7), 'B': Fraction(len({6, 9}), 7), 'C': Fraction(len({6, 18, 24, 30}), 7)}
    return next(k for k, (x, y, z) in enumerate(o, 1) if p[x] > p[y] > p[z])

