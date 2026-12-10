"""ข้อ 9 — 40 × 40 × 50 = 80,000 cm³ = 80 litres (option 3).

The answer is width × length × height in litres (÷ 1,000). ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 40, 'b': 40, 'c': 50, 'k': 1, 'div': 1000}
ANSWER = 80
VARIANTS = [{'a': 30}, {'c': 60}, {'a': 30, 'b': 50}]


def solve(a=40, b=40, c=50, k=1, div=1000):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=40, b=40, c=50, k=1, div=1000):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
