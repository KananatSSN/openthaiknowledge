"""ข้อ 7 — (x − 3)(x + 1) > 0 gives x < −1 or x > 3. The answer lists the two ends.

``check`` tests where the logarithm can be computed; c is the constant 3."""
from math import log10, sqrt

PARAMS = {'c': 3}
ANSWER = (-1, 3)
VARIANTS = [{'c': 8}]


def solve(c=3):
    return 1 - sqrt(1 + c), 1 + sqrt(1 + c)


def check(c=3):
    bad = []
    for k in range(-80, 81):
        x = k / 8
        try:
            -log10(x * x - 2 * x - c)
        except ValueError:
            bad.append(x)
    return min(bad), max(bad)
