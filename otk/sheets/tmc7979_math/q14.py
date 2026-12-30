"""ข้อ 14 — x² − x = n has a whole solution when n is a product of neighbours: 42 = 6 · 7 gives 7.

``check`` takes the roots again and again; numbers are the numbers in the options."""
from math import isqrt, sqrt

PARAMS = {'numbers': (40, 42, 44, 46, 48)}
ANSWER = (42,)
VARIANTS = [{'numbers': (54, 56, 58)}]


def solve(numbers=(40, 42, 44, 46, 48)):
    return tuple(n for n in numbers if isqrt(4 * n + 1) ** 2 == 4 * n + 1)


def check(numbers=(40, 42, 44, 46, 48)):
    out = []
    for n in numbers:
        x = 0.0
        for _ in range(100):
            x = sqrt(n + x)
        if abs(x - round(x)) < 1e-9:
            out.append(n)
    return tuple(out)

