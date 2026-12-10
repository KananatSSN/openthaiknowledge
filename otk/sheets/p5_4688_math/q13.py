"""ข้อ 13 — four 5-cm cubes make 4 × 125 = 500 cm³ (option 1).

The answer is width × length × height, times 4. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 5, 'b': 5, 'c': 5, 'k': 4, 'div': 1}
ANSWER = 500
VARIANTS = [{'k': 6}, {'a': 4, 'b': 4, 'c': 4}, {'a': 6, 'b': 6, 'c': 6, 'k': 3}]


def solve(a=5, b=5, c=5, k=4, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=5, b=5, c=5, k=4, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
