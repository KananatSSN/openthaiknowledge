"""ข้อ 22 — The product of the chords is |Π(1 − ω)| over the other 8th roots of 1, the value of 1 + x + … + x⁷ at 1: 8.

``check`` multiplies the lengths."""
from math import pi, sin

PARAMS = {'n': 8}
ANSWER = 8
VARIANTS = [{'n': 6}]


def solve(n=8):
    return sum(1 ** k for k in range(n))


def check(n=8):
    product = 1
    for k in range(1, n):
        product *= 2 * sin(k * pi / n)
    return product
