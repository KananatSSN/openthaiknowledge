"""ข้อ 27 — cos of an odd multiple of π/2 is always 0; the others go −1, 1, −1, …

``check`` compares neighbouring terms."""
from math import cos, pi, sin

PARAMS = {'odd': True}                          # (2n − 1)π/2 in 1 and 3, or 2nπ/2
ANSWER = '1'
VARIANTS = [{'odd': False}]


def solve(odd=True):
    return '1' if odd else '3'


def check(odd=True):
    d = 1 if odd else 0
    F = (lambda n: cos((2 * n - d) * pi / 2), lambda n: cos(pi * n), lambda n: sin((2 * n - d) * pi / 2), lambda n: (-1) ** n)
    return ', '.join(str(i) for i, f in enumerate(F, 1) if max(abs(f(n) - f(n + 1)) for n in range(1000, 1010)) < 1e-9)
