"""ข้อ 24 — a = (5·220 − 20·45)/(5·100 − 20²) = 2 and b = 9 − 2·4 = 1, so a² + b² = 5 and 2x + 1 is odd for whole x: both are
right.

Σx = 20 and Σx² = 100. ``check`` searches for the line on which all five points lie, using Σy² as well."""
from fractions import Fraction

PARAMS = {'sy': 45, 'syy': 485, 'sxy': 220, 'claim': 5}
ANSWER = 'กข'
VARIANTS = [{'sy': 65, 'syy': 1025, 'sxy': 320, 'claim': 10}, {'sy': 30, 'syy': 260, 'sxy': 160},
            {'sy': 85, 'syy': 1765, 'sxy': 420}]


def solve(sy, syy, sxy, claim):
    a = Fraction(5 * sxy - 20 * sy, 100)
    b = Fraction(sy, 5) - 4 * a
    odd = a % 2 == 0 and b % 2 == 1
    return ('ก' if a * a + b * b == claim else '') + ('ข' if odd else '') or 'ไม่มี'


def check(sy, syy, sxy, claim):
    fits = [(a, b) for a in range(-20, 21) for b in range(-20, 21)
            if syy - 2 * a * sxy - 2 * b * sy + 100 * a * a + 40 * a * b + 5 * b * b == 0]
    if len(fits) != 1:
        return None
    a, b = fits[0]
    odd = all((a * x + b) % 2 for x in range(-10, 11))
    return ('ก' if a * a + b * b == claim else '') + ('ข' if odd else '') or 'ไม่มี'
