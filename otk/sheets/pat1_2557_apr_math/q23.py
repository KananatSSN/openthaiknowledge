"""ข้อ 23 — ก: (1 + ½ + ⅓ + ¼ − ⅓) log₂ x = 7 gives x = 16 and 16 − 12 = 4. ข: a = log₂(10/9), b = log₂(25/24), c = log₂(81/40), so
2a + b − c = log₂(12500/19683) = 2 + 5 log₂ 5 − 9 log₂ 3. Both are right.

7 is ``total`` and the 2 in the last line is ``const``. ``check`` evaluates the logarithms as printed."""
import math
from fractions import Fraction

PARAMS = {'total': 7, 'const': 2}
ANSWER = 'กข'
VARIANTS = [{'total': Fraction(7, 2)}, {'const': 3}, {'total': 14, 'const': 0}]


def solve(total, const):
    root = 2 ** (Fraction(2, 7) * total)                 # √x, from (7/4) log₂ x = total
    value = Fraction(10, 9) ** 2 * Fraction(25, 24) / Fraction(81, 40)
    return (('ก' if abs(root * root - 3 * root - 4) < 1e-9 else '')
            + ('ข' if value == Fraction(2) ** const * Fraction(5 ** 5, 3 ** 9) else '')) or 'ไม่มี'


def check(total, const):
    lg = lambda base, v: math.log(v) / math.log(base)
    left = lambda x: lg(2, x) + lg(4, x) + lg(8, x) + lg(16, x) - 2 * lg(64, x)
    lo, hi = 1.0, 1e6
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if left(x) < total else (lo, x)
    a = 1 - (2 - lg(3, 5)) / lg(3, 2)
    b = (2 - lg(5, 3)) / lg(5, 2) - 3
    c = (4 * lg(7, 3) - lg(7, 5)) / lg(7, 2) - 3
    second = abs(2 * a + b - c - (const + 5 * lg(2, 5) - 9 * lg(2, 3))) < 1e-9
    return ('ก' if abs(lo - 3 * math.sqrt(lo) - 4) < 1e-6 else '') + ('ข' if second else '') or 'ไม่มี'
