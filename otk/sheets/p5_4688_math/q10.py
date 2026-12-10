"""ข้อ 10 — 9 × 10 × 12 = 1,080 cm³ (option 1).

The answer is width × length × height. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 9, 'b': 10, 'c': 12, 'k': 1, 'div': 1}
ANSWER = 1080
VARIANTS = [{'a': 8}, {'c': 15}, {'a': 8, 'b': 11}]


def solve(a=9, b=10, c=12, k=1, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=9, b=10, c=12, k=1, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
