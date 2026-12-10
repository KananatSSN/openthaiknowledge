"""ข้อ 15 — half of a 100 × 200 × 35 can: 350,000 cm³ = 350 litres (option 1).

The answer is half of width × length × depth, in litres (÷ 2 × 1,000). ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 100, 'b': 200, 'c': 35, 'k': 1, 'div': 2000}
ANSWER = 350
VARIANTS = [{'c': 40}, {'a': 80}, {'a': 60, 'b': 90, 'c': 50}]


def solve(a=100, b=200, c=35, k=1, div=2000):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=100, b=200, c=35, k=1, div=2000):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
