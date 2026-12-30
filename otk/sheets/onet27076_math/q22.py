"""ข้อ 22 — 0.025/0.0005 = 50.

``check`` fills the tubes one by one; a is the 2.5."""
from fractions import Fraction

PARAMS = {'a': 2.5}
ANSWER = 50
VARIANTS = [{'a': 3.5}]


def solve(a=2.5):
    return round(a * 1e-2 / 5e-4)


def check(a=2.5):
    left, n = Fraction(a) / 100, 0
    while left >= Fraction(5, 10000):
        left, n = left - Fraction(5, 10000), n + 1
    return n

