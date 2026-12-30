"""ข้อ 78 — 2ˣ = (2x + 4)/(4 − x) needs −2 < x < 4; among −1, 0, 1, 2, 3 it holds for 0, 1, 2: sum 3.

``check`` tests integers in a wide range; k is the 4 on both sides, with the right side kx/2 + k."""
from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = 3
VARIANTS = [{'k': 2}]


def solve(k=4):
    # −2 < x < k
    return sum(x for x in range(-1, k) if Fraction(2) ** x == (Fraction(k * x, 2) + k) / (k - x))


def check(k=4):
    return sum(x for x in range(-60, 61) if 2 * Fraction(2) ** x * (k - x) == k * x + 2 * k)
