"""ข้อ 9 — 10, √14, 11/5 and √12. The answer is the option number.

``check`` looks for a fraction with the right square; o lists the options."""
from fractions import Fraction
from math import hypot, isqrt, sqrt

PARAMS = {'o': ('ab', 'ac', 'bd', 'cd', 'abd')}
ANSWER = 3
VARIANTS = [{'o': ('bd', 'ac', 'ab', 'cd', 'abd')}]


def solve(o=('ab', 'ac', 'bd', 'cd', 'abd')):
    sq = {'a': Fraction(36 + 64), 'b': Fraction(14), 'c': Fraction(121, 25), 'd': Fraction(72, 6)}
    whole = lambda n: isqrt(n) ** 2 == n
    return o.index(''.join(k for k, v in sq.items() if not (whole(v.numerator) and whole(v.denominator)))) + 1


def check(o=('ab', 'ac', 'bd', 'cd', 'abd')):
    value = {'a': hypot(6, 8), 'b': sqrt(14), 'c': sqrt(121 / 25), 'd': sqrt(72 / 6)}
    bad = [k for k, v in value.items() if all(abs(v * b - round(v * b)) > 1e-9 for b in range(1, 400))]
    return o.index(''.join(bad)) + 1

