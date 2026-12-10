"""ข้อ 30 — the even numbers below 100 containing a 6 are the ten ending in 6 and 60, 62, 64, 68: 14 of 99.

The answer is the probability. ``solve`` counts by digit position; ``check`` tests every number."""

from fractions import Fraction

PARAMS = {'N': 99, 'digit': 6}
ANSWER = Fraction(14, 99)
VARIANTS = [{'digit': 4}, {'digit': 3}, {'digit': 0}]


def solve(N=99, digit=6):
    assert N == 99
    evens = (0, 2, 4, 6, 8)
    units = (10 if digit else 9) if digit in evens else 0        # x6 for tens 0–9 (not 00)
    tens = 0 if digit == 0 else sum(1 for u in evens if u != digit)   # d·u with u even, u ≠ digit
    return Fraction(units + tens, N)


def check(N=99, digit=6):
    return Fraction(sum(1 for n in range(1, N + 1) if n % 2 == 0 and str(digit) in str(n)), N)
