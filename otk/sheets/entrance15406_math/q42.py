"""ข้อ 42 — (x + iy)(x − iy) = x² − i²y² = x² + y² for all complex numbers, so for the four smaller sets as well: the key names the greatest set.

``check`` tests numbers of each kind and takes the last set that passes."""
from math import sqrt

PARAMS = {'bar': False}                         # the right side is |x + iy|²
ANSWER = '5'
VARIANTS = [{'bar': True}]


def solve(bar=False):
    return '3' if bar else '5'                  # with |x + iy|² only real numbers pass


def check(bar=False):
    kinds = ((-2, 0, 3), (0.5, -1.25, 4), (sqrt(2), -sqrt(3), sqrt(5)), (1j, -2j, 3j), (1 + 2j, -1j, 3 - 1j, 2))
    ok = []
    for i, K in enumerate(kinds, 1):
        good = True
        for x in K:
            for y in K:
                r = abs(x + 1j * y) ** 2 if bar else (x + 1j * y) * (x - 1j * y)
                good = good and abs(x * x + y * y - r) < 1e-9
        if good:
            ok.append(i)
    return str(ok[-1])
