"""ข้อ 21 — The fewer times, the larger the glass. The answer is the option number.

``check`` compares the parts of the bucket; c lists the counts of A to E and o the options."""
from fractions import Fraction

PARAMS = {'c': (17, 99, 89, 21, 97), 'o': ('ADECB', 'ADCEB', 'ADCBE', 'BCEDA', 'BECDA')}
ANSWER = 2
VARIANTS = [{'c': (17, 95, 89, 21, 97), 'o': ('ADECB', 'ADCEB', 'ADCBE', 'BCEDA', 'BECDA')}]


def solve(c=(17, 99, 89, 21, 97), o=('ADECB', 'ADCEB', 'ADCBE', 'BCEDA', 'BECDA')):
    return o.index(''.join(sorted('ABCDE', key=lambda g: c['ABCDE'.index(g)]))) + 1


def check(c=(17, 99, 89, 21, 97), o=('ADECB', 'ADCEB', 'ADCBE', 'BCEDA', 'BECDA')):
    size = {g: Fraction(1, k) for g, k in zip('ABCDE', c)}
    return next(k for k, w in enumerate(o, 1) if all(size[a] > size[b] for a, b in zip(w, w[1:])))

