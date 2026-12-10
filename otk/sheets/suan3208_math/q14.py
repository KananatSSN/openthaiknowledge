"""ข้อ 14 — in each square of side 7 four half-circle arcs of radius 3.5 make four petals: half-circles 4 × ½πr² minus the square,
77 − 49 = 28; four squares give 112.

The answer is the shaded area (π = 22/7). ``check`` builds each petal as two circular segments."""

from fractions import Fraction

PARAMS = {'a': 7, 'squares': 4}
ANSWER = 112
VARIANTS = [{'a': 14}, {'squares': 1}, {'a': 21, 'squares': 2}]


def solve(a=7, squares=4):
    pi = Fraction(22, 7)
    r = Fraction(a, 2)
    v = squares * (4 * pi * r * r / 2 - a * a)
    return int(v) if v.denominator == 1 else float(v)


def check(a=7, squares=4):
    pi = 22 / 7
    r = a / 2
    segment = pi * r * r / 4 - r * r / 2
    v = squares * 4 * 2 * segment
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
