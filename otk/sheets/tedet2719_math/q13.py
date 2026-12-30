"""ข้อ 13 — Both are 0.16233….

``check`` multiplies both by 300; a is 0.487 in thousandths and b is 48.7 in tenths."""
from fractions import Fraction

PARAMS = {'a': 487, 'b': 487}
ANSWER = 0
VARIANTS = [{'a': 787}]


def solve(a=487, b=487):
    return abs(Fraction(a, 1000) / 3 - Fraction(b, 10) / 300)


def check(a=487, b=487):
    return Fraction(abs(a * 100 - b * 100), 300 * 1000)

