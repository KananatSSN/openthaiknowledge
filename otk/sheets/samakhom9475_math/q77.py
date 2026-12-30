"""ข้อ 77 — a + b < a + c and c + d > b + d give (1); a = 1, b = 2, c = 3, d = 10 breaks (2): only statement 1.

``check`` tests ordered quadruples; swap turns (2) into a − d < b − c."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'swap': False}
ANSWER = '1'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    # a < b and −d < −c
    return '1, 2' if swap else '1'


def check(swap=False):
    rows = list(combinations(range(1, 13), 4))
    one = all(Fraction(a + b, c + d) < Fraction(a + c, b + d) for a, b, c, d in rows)
    two = all(a - d < b - c if swap else a - c < b - d for a, b, c, d in rows)
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
