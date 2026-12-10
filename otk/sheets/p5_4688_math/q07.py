"""ข้อ 7 — a square base of side 32 and height 45: 32 × 32 × 45 = 46,080 cm³ (option 3).

The answer is width × length × height. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 32, 'b': 32, 'c': 45, 'k': 1, 'div': 1}
ANSWER = 46080
VARIANTS = [{'a': 30, 'b': 30}, {'c': 40}, {'a': 25, 'b': 25, 'c': 36}]


def solve(a=32, b=32, c=45, k=1, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=32, b=32, c=45, k=1, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
