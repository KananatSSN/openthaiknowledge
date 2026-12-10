"""ข้อ 17 — five 5-cm layers of 105 × 120 make 315,000 cm³ (option 4).

The answer is width × length × height, times 5. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 105, 'b': 120, 'c': 5, 'k': 5, 'div': 1}
ANSWER = 315000
VARIANTS = [{'k': 4}, {'a': 100}, {'a': 90, 'b': 110, 'k': 6}]


def solve(a=105, b=120, c=5, k=5, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=105, b=120, c=5, k=5, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
