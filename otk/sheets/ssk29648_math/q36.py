"""ข้อ 2.1 — 25.4 × 5.5 = 139.7 = 13970/100, whose digits add to 20.

The answer is the digit sum. ``check`` multiplies tenths."""

from fractions import Fraction

PARAMS = {'a': 254, 'b': 55}
ANSWER = 20
VARIANTS = [{'a': 256}, {'b': 45}, {'a': 312, 'b': 75}]


def solve(a=254, b=55):
    v = Fraction(a * b, 100) * 100
    return sum(int(c) for c in str(int(v)).zfill(5))


def check(a=254, b=55):
    v = round(a / 10 * b / 10 * 100)
    return sum(int(c) for c in f'{v:05d}')
