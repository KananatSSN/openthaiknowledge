"""ข้อ 2 — 28.25 − 15.24 − 48.12 = −35.11.

p − 15 6/25 − □ = r. ``check`` works in hundredths and searches."""
from fractions import Fraction

PARAMS = {'p': Fraction('28.25'), 'r': Fraction('48.12')}
ANSWER = Fraction('-35.11')
VARIANTS = [{'p': Fraction('40.5')}, {'r': Fraction('3.01')}, {'p': Fraction('15.24'), 'r': Fraction(1)}]


def solve(p=Fraction('28.25'), r=Fraction('48.12')):
    return p - (15 + Fraction(6, 25)) - r


def check(p=Fraction('28.25'), r=Fraction('48.12')):
    return next(Fraction(n, 100) for n in range(-10_000, 10_001) if 100 * p - 1524 - n == 100 * r)
