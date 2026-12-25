"""ข้อ 42 — (5n + 18)/(n(n + 2)) = 9/n − 4/(n + 2) and 4 = 9(⅔)², so the terms telescope and leave 9(⅔ + (⅔)²/2) = 8.

aₙ = pⁿ/(n(n + 2)) and bₙ = qⁿ/((q² − p²)n + 2q²), p = 2 and q = 3 as printed. ``check`` adds 400 terms."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3}
ANSWER = 8
VARIANTS = [{'p': 1}, {'q': 4}, {'p': 3, 'q': 4}]


def solve(p, q):
    return p * q + Fraction(p * p, 2)


def check(p, q):
    return sum((p / q) ** n * ((q * q - p * p) * n + 2 * q * q) / (n * (n + 2)) for n in range(1, 401))
