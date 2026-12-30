"""ข้อ 28 — The seventh note is five fifths up and two octaves down: 2⁷/3⁵.

``check`` climbs by fifths and folds back into the octave; k is the number of fifths."""
from fractions import Fraction

PARAMS = {'k': 5}
ANSWER = 371
VARIANTS = [{'k': 3}]


def solve(k=5):
    octaves = 0
    while 3 ** k > 2 ** (k + octaves + 1):
        octaves += 1
    return 2 ** (k + octaves) + 3 ** k


def check(k=5):
    x = Fraction(1)
    for _ in range(k):
        x *= Fraction(2, 3)
        if x <= Fraction(1, 2):
            x *= 2
    return x.numerator + x.denominator

