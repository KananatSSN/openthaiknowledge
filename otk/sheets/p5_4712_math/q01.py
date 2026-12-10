"""ข้อ 1 — water 4.5 m deep in a 4 × 6 m well: 108 m³ (option 4).

The answer is width × length × water depth. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 4, 'b': 6, 'c': 4.5, 'k': 1, 'div': 1}
ANSWER = 108
VARIANTS = [{'c': 3.5}, {'a': 5}, {'a': 3, 'b': 8, 'c': 2.5}]


def solve(a=4, b=6, c=4.5, k=1, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=4, b=6, c=4.5, k=1, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
