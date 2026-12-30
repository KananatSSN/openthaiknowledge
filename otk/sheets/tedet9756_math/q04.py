"""ข้อ 4 — a = 7, b = 1, c = 3 and d = 2 give MATS. The answer is the option number.

``check`` tries the numbers of the table in each equation; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ('MATH', 'STAR', 'RAST', 'MATS', 'MASH')}
ANSWER = 4
VARIANTS = [{'o': ('MATS', 'STAR', 'RAST', 'MATH', 'MASH')}]


def solve(o=('MATH', 'STAR', 'RAST', 'MATS', 'MASH')):
    key = {0: 'R', 1: 'A', 2: 'S', 3: 'T', 4: 'H', 7: 'M'}
    roots = (Fraction(14, 2), Fraction(4, 4), Fraction(10 - 4 + 12, 6), (3 - 2) / Fraction(1, 2))
    return o.index(''.join(key[r] for r in roots)) + 1


def check(o=('MATH', 'STAR', 'RAST', 'MATS', 'MASH')):
    tests = (lambda a: 5 * a - 10 == 3 * a + 4, lambda b: 5 * b + 4 - 3 * b == 6 * b, lambda c: 3 * (2 * c - 4) + 4 == 10, lambda d: 3 * d + 6 == 2 * (2 * d + 2))
    word = ''.join(w for f in tests for v, w in zip((0, 1, 2, 3, 4, 7), 'RASTHM') if f(v))
    return o.index(word) + 1

