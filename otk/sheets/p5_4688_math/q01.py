"""ข้อ 1 — the box in the figure is 6 × 2 × 1.5 = 18 cm³ (option 3).

The answer is width × length × height. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 6, 'b': 2, 'c': 1.5, 'k': 1, 'div': 1}
ANSWER = 18
VARIANTS = [{'c': 2.5}, {'a': 8}, {'a': 4, 'b': 3.5, 'c': 2}]


def solve(a=6, b=2, c=1.5, k=1, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=6, b=2, c=1.5, k=1, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
