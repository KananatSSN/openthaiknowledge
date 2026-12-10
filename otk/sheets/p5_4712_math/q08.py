"""ข้อ 8 — the box in the figure is 20 × 3.5 × 14 = 980 m³ (option 3).

The answer is width × length × height. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 20, 'b': 3.5, 'c': 14, 'k': 1, 'div': 1}
ANSWER = 980
VARIANTS = [{'b': 4.5}, {'c': 12}, {'a': 15, 'b': 2.5, 'c': 8}]


def solve(a=20, b=3.5, c=14, k=1, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=20, b=3.5, c=14, k=1, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
