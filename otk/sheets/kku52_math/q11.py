"""ข้อ 11 — each tube's base is π·(22/π) = 22 cm², so 22(h + (h − 1) + (h − 2)) = 330 gives h = 6: heights 6, 5, 4 and 6 : 4 = 3 : 2.

The answer is tallest : shortest as (n, d). ``check`` tries every h."""

from fractions import Fraction

PARAMS = {'water': 330, 'base': 22, 'n': 3}
ANSWER = (3, 2)
VARIANTS = [{'water': 462}, {'n': 2, 'water': 198}, {'base': 11}]


def solve(water=330, base=22, n=3):
    h = Fraction(water, base * n) + Fraction(n - 1, 2)
    v = h / (h - n + 1)
    return (v.numerator, v.denominator)


def check(water=330, base=22, n=3):
    for h in range(n, 1000):
        if base * sum(h - k for k in range(n)) == water:
            v = Fraction(h, h - n + 1)
            return (v.numerator, v.denominator)
    return None
