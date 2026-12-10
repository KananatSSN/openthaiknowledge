"""ข้อ 6 — 17 × 22 × 3.5 = 1,309 m³ (option 2).

The answer is width × length × height. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 17, 'b': 22, 'c': 3.5, 'k': 1, 'div': 1}
ANSWER = 1309
VARIANTS = [{'c': 2.5}, {'a': 16}, {'a': 12, 'b': 15, 'c': 4.5}]


def solve(a=17, b=22, c=3.5, k=1, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=17, b=22, c=3.5, k=1, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
