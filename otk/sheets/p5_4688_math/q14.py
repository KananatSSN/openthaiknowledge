"""ข้อ 14 — water 20 cm deep in a 50 × 70 tank: 70,000 cm³ = 70 litres (option 2); the tank's 40-cm height does not matter.

The answer is width × length × water depth in litres (÷ 1,000). ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 50, 'b': 70, 'c': 20, 'k': 1, 'div': 1000}
ANSWER = 70
VARIANTS = [{'c': 30}, {'a': 40}, {'a': 60, 'b': 80, 'c': 25}]


def solve(a=50, b=70, c=20, k=1, div=1000):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=50, b=70, c=20, k=1, div=1000):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
