"""ข้อ 12 — f(x) = √(1 + 3x²) with g(x) = x² gives the same h, so (1) is false; f∘g needs x ≤ 3, so (2) is false as well.

``top`` is the end of the values of x in (2); None means all x ≥ −1. The answer is ((1), (2)). ``check`` tests values."""
import math

PARAMS = {'top': None}
ANSWER = (False, False)
VARIANTS = [{'top': 3}, {'top': 1}, {'top': 5}]


def solve(top):
    return False, top is not None and top <= 3


def check(top):
    other = all(abs(math.sqrt(1 + 3 * (x * x) ** 2) - math.sqrt(1 + 3 * x ** 4)) < 1e-12 for x in (0, 0.5, 2))
    second = True
    for k in range(-8, 8 * (100 if top is None else top) + 1):
        x = k / 8
        inside = 3 - x >= 0 and 4 - math.sqrt(max(3 - x, 0)) ** 2 >= -1e-12
        second &= inside and abs(math.sqrt(max(4 - math.sqrt(max(3 - x, 0)) ** 2, 0)) - math.sqrt(1 + x)) < 1e-7
    return not other, second
