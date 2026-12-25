"""ข้อ 33 — x = 8nπ/3 (8 values below 24π) or 8nπ/5 (14 values); 8π and 16π are in both: 20.

``q`` and ``top`` are the 4 and 24. ``check`` tests the multiples of π/(q² − 1)."""
import math
from fractions import Fraction

PARAMS = {'q': 4, 'top': 24}
ANSWER = 20
VARIANTS = [{'q': 2, 'top': 12}, {'q': 3}, {'top': 16}]


def solve(q, top):
    out = set()
    for step in (Fraction(2 * q, q - 1), Fraction(2 * q, q + 1)):
        n = 1
        while n * step < top:
            out.add(n * step)
            n += 1
    return len(out)


def check(q, top):
    m = q * q - 1                                         # every solution is a multiple of π/m
    return sum(abs(math.cos(k * math.pi / m) - math.cos(k * math.pi / m / q)) < 1e-9 for k in range(1, top * m))
