"""ข้อ 11 — y = (x/2)², and of the five pairs only (4, 4) has 4 = 2².

``k`` is the 2 of 2a. The answer lists the pairs in r. ``check`` tries values of a."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = '(4, 4)'
VARIANTS = [{'k': 1}, {'k': -1}]
PAIRS = ((-2, -1), (-1, 1), (1, 1), (2, 2), (4, 4))


def solve(k=2):
    return ', '.join(f'({x}, {y})'.replace('-', '−') for x, y in PAIRS if x * x == k * k * y)


def check(k=2):
    r = {(k * a, a * a) for a in (Fraction(n, 12) for n in range(-120, 121))}
    return ', '.join(f'({x}, {y})'.replace('-', '−') for x, y in PAIRS if (x, y) in r)
