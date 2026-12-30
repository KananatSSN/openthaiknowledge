"""ข้อ 23 — The returns are about 13.9%, 4.4% and −5%. The answer is the option number.

``check`` compares the ratios crosswise; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ('ABC', 'ACB', 'BCA', 'CAB', 'CBA')}
ANSWER = 2
VARIANTS = [{'o': ('ABC', 'BCA', 'CAB', 'ACB', 'CBA')}]


def solve(o=('ABC', 'ACB', 'BCA', 'CAB', 'CBA')):
    gain = {'A': Fraction(205, 180), 'B': Fraction(95, 100), 'C': Fraction(355, 340)}
    return o.index(''.join(sorted(gain, key=gain.get, reverse=True))) + 1


def check(o=('ABC', 'ACB', 'BCA', 'CAB', 'CBA')):
    p = {'A': (205, 180), 'B': (95, 100), 'C': (355, 340)}
    above = lambda x, y: p[x][0] * p[y][1] > p[y][0] * p[x][1]
    ok = [k for k, s in enumerate(o, 1) if above(s[0], s[1]) and above(s[1], s[2])]
    return ok[0] if len(ok) == 1 else None

