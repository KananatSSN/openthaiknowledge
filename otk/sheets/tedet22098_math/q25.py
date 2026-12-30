"""ข้อ 25 — Water gives only 19% of 14% = 2.66%. The answer is the option number.

``check`` works in hundredths of a per cent; o lists the statements."""
from fractions import Fraction

PARAMS = {'o': ('fossil', 'water', 'sun', 'gas', 'heat')}
ANSWER = 2
VARIANTS = [{'o': ('water', 'fossil', 'sun', 'gas', 'heat')}]


def solve(o=('fossil', 'water', 'sun', 'gas', 'heat')):
    part = lambda p: Fraction(14 * p, 100)
    true = {'fossil': 31 + 22 + 27 > 50, 'water': part(19) > 3, 'sun': part(3) < Fraction(5, 10), 'gas': 22 > 2 * part(70), 'heat': part(4) > Fraction(31, 100)}
    bad = [k for k, x in enumerate(o, 1) if not true[x]]
    return bad[0] if len(bad) == 1 else None


def check(o=('fossil', 'water', 'sun', 'gas', 'heat')):
    small, large = zip((5000, 8000), (300, 14 * 19), (14 * 3, 50), (2 * 14 * 70, 2200), (31, 14 * 4))
    names = ('fossil', 'water', 'sun', 'gas', 'heat')
    bad = [n for n, a, b in zip(names, small, large) if a >= b]
    return o.index(bad[0]) + 1 if len(bad) == 1 else None

