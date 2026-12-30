"""ข้อ 33 — (1) equals (x² − x − 1)/(x − 2) → 1, not −1; (2) equals (x − 3)/(x − 5) → 5/7: only statement 2.

``check`` evaluates close to the points; v is the value claimed in (1)."""
from fractions import Fraction

PARAMS = {'v': -1}
ANSWER = '2'
VARIANTS = [{'v': 1}]


def solve(v=-1):
    return '1, 2' if v == 1 else '2'


def check(v=-1):
    h = Fraction(1, 10 ** 7)

    def f(x):
        return x * x / (x - 1) + 1 / (x * x - 3 * x + 2)

    def g(x):
        return (abs(x * x - 4) + abs(x + 2)) / (x * x - 3 * x - 10)
    one = abs(f(1 - h) - v) < 1e-5 and abs(f(1 + h) - v) < 1e-5
    two = abs(g(-2 - h) - Fraction(5, 7)) < 1e-5
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
