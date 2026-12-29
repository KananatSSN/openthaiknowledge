"""ข้อ 25 — Both 2.5 and −2.5 square to 6.25, so the square roots are ±2.5.

The answer is (smaller, larger). ``check`` scans hundredths."""
from fractions import Fraction

PARAMS = {'n': Fraction(25, 4)}
ANSWER = (Fraction(-5, 2), Fraction(5, 2))
VARIANTS = [{'n': Fraction(9, 4)}, {'n': Fraction(16)}, {'n': Fraction(144, 100)}]


def solve(n=Fraction(25, 4)):
    r = float(n) ** 0.5
    return (-r, r)


def check(n=Fraction(25, 4)):
    return tuple(Fraction(k, 100) for k in range(-1000, 1001) if Fraction(k * k, 10_000) == n)
