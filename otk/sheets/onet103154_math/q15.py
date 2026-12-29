"""ข้อ 15 — x² + 3x + 2 = (x + 1)(x + 2) and x² − 1 = (x − 1)(x + 1), so −2, −1 and 1 are left out and 0 is in the domain.

The answer lists the options that are in the domain. ``check`` tries the divisions."""
from fractions import Fraction

PARAMS = {'b': 3, 'c': 2, 'square': 1}
ANSWER = '0'
VARIANTS = [{'square': 4}, {'b': 1, 'c': 0}]


def solve(b=3, c=2, square=1):
    return ', '.join(str(x) for x in (-2, -1, 0, 1) if x * x + b * x + c and x * x != square) or 'ไม่มี'


def check(b=3, c=2, square=1):
    out = []
    for x in (-2, -1, 0, 1):
        try:
            Fraction(x, x * x + b * x + c) + Fraction(2 * x - 1, x * x - square)
        except ZeroDivisionError:
            continue
        out.append(str(x))
    return ', '.join(out) or 'ไม่มี'
