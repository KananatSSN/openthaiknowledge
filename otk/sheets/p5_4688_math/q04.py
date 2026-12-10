"""ข้อ 4 — 17 × 24 × 3 = 1,224 m³ (option 4).

The answer is width × length × height. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 17, 'b': 24, 'c': 3, 'k': 1, 'div': 1}
ANSWER = 1224
VARIANTS = [{'a': 18}, {'c': 4}, {'a': 18, 'b': 25}]


def solve(a=17, b=24, c=3, k=1, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=17, b=24, c=3, k=1, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
