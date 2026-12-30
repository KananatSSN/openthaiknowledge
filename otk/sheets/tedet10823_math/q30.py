"""ข้อ 30 — f + g = (x − a)(2x − b − c). The answer is the option number.

``check`` tests the options with numbers; order lists the options."""
from fractions import Fraction

PARAMS = {'order': ('a', 'ab/2', 'a,bc/2', 'a+b,b+c', 'a/2,2/bc')}
ANSWER = 3
VARIANTS = [{'order': ('a,bc/2', 'ab/2', 'a', 'a+b,b+c', 'a/2,2/bc')}]


def solve(order=('a', 'ab/2', 'a,bc/2', 'a+b,b+c', 'a/2,2/bc')):
    return order.index('a,bc/2') + 1


def check(order=('a', 'ab/2', 'a,bc/2', 'a+b,b+c', 'a/2,2/bc')):
    keep = set(order)
    for a, b, c in ((1, 4, 7), (2, 3, 9), (1, 2, 5)):
        zeros = {Fraction(x, 2) for x in range(-60, 61) if (Fraction(x, 2) - a) * (Fraction(x, 2) - b) + (Fraction(x, 2) - a) * (Fraction(x, 2) - c) == 0}
        sets = {'a': {a}, 'ab/2': {Fraction(a + b, 2)}, 'a,bc/2': {a, Fraction(b + c, 2)}, 'a+b,b+c': {a + b, b + c}, 'a/2,2/bc': {Fraction(a, 2), Fraction(2, b + c)}}
        keep = {k for k in keep if sets[k] == zeros}
    return order.index(keep.pop()) + 1 if len(keep) == 1 else None
