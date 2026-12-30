"""ข้อ 11 — 2⁶ : 2².

``check`` takes the number without one of the ones; s is the binary number."""
from fractions import Fraction

PARAMS = {'s': '1000100'}
ANSWER = 16
VARIANTS = [{'s': '10010000'}]


def solve(s='1000100'):
    a, b = (len(s) - 1 - i for i, d in enumerate(s) if d == '1')
    return 2 ** (a - b)


def check(s='1000100'):
    n = int(s, 2)
    low = 1
    while n % (2 * low) == 0:
        low *= 2
    return Fraction(n - low, low)

