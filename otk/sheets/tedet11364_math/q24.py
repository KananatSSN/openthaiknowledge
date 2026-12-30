"""ข้อ 24 — The 64 fractions over 128 are positive, and 64²/128 = 32.

``check`` writes the numbers; k is the group 7."""
from fractions import Fraction

PARAMS = {'k': 7}
ANSWER = 32
VARIANTS = [{'k': 5}]


def solve(k=7):
    return (-1) ** (k + 1) * Fraction((2 ** (k - 1)) ** 2, 2 ** k)


def check(k=7):
    numbers, sign, d = [], 1, 2
    while len(numbers) < 2 ** k:
        numbers += [Fraction(sign * a, d) for a in range(1, d, 2)]
        sign, d = -sign, 2 * d
    return sum(numbers[2 ** (k - 1) - 1:2 ** k - 1])

