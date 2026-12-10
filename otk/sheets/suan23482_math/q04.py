"""ข้อ 4 — each pair of brackets is (k + 2)/k for k = 5, 7, …, 2023, so the product telescopes to 2025/5 = 405 (the pen mark's 410 is wrong).

The answer is the product. ``check`` multiplies the printed fractions exactly."""

from fractions import Fraction

PARAMS = {'first': 5, 'last': 2024}
ANSWER = 405
VARIANTS = [{'last': 104}, {'first': 3, 'last': 300}, {'first': 7, 'last': 1000}]
NOTE = 'Variants keep the pattern pairing (1/k − 1/(k+1)) over (1/(k+1) − 1/(k+2)) up to the printed last term.'


def solve(first=5, last=2024):
    v = Fraction(last + 1, first)
    return int(v) if v.denominator == 1 else float(v)


def check(first=5, last=2024):
    v = Fraction(1)
    k = first
    while k + 1 <= last:
        v *= (Fraction(1, k) - Fraction(1, k + 1)) / (Fraction(1, k + 1) - Fraction(1, k + 2))
        k += 2
    return int(v) if v.denominator == 1 else float(v)
