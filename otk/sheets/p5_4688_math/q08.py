"""ข้อ 8 — 40 × 60 × 35 = 84,000 cm³ = 84 litres (option 4).

The answer is width × length × height in litres (÷ 1,000). ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 40, 'b': 60, 'c': 35, 'k': 1, 'div': 1000}
ANSWER = 84
VARIANTS = [{'a': 50}, {'c': 30}, {'a': 50, 'b': 80}]


def solve(a=40, b=60, c=35, k=1, div=1000):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=40, b=60, c=35, k=1, div=1000):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
