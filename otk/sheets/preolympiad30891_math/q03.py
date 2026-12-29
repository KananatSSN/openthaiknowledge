"""ข้อ 3 — Integers are closed under ×, + and −, but 2a/b need not be an integer (a = 1, b = 3).

The coefficient 2 is ``m``; the answer is the statement that can fail. ``check`` searches a grid."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = 'ง'
VARIANTS = [{'m': 3}, {'m': 5}, {'m': 10}]


def solve(m=2):
    b = next(b for b in range(2, m + 3) if m % b)            # a = 1 gives m/b, not an integer
    return 'ง' if Fraction(m, b).denominator > 1 else 'ไม่มี'


def check(m=2):
    grid = [(a, b) for a in range(-8, 9) for b in range(-8, 9) if b]
    forms = {'ก': lambda a, b: Fraction(m * a * b), 'ข': lambda a, b: Fraction(m * a + b),
             'ค': lambda a, b: Fraction(m * a - b), 'ง': lambda a, b: Fraction(m * a, b)}
    return ', '.join(k for k, f in forms.items() if any(f(a, b).denominator > 1 for a, b in grid))
