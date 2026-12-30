"""ข้อ 28 — 5 + 5 · (10/50)² = 5.2 m.

``check`` fits the parabola through three points; h is the 10 m of the pillars."""
from fractions import Fraction

PARAMS = {'h': 10}
ANSWER = 520
VARIANTS = [{'h': 15}]


def solve(h=10):
    return 500 + Fraction(100 * (h - 5), 25)


def check(h=10):
    # y = a x(x - 100) + h with 5 in the middle
    a = Fraction(h - 5, 2500)
    chains = sorted(a * x * (x - 100) + h for x in range(10, 100, 10))
    return 100 * chains[1]

