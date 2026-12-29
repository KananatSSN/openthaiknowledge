"""ข้อ 29 — ((1 + i)/√2)² = 2i/2 = i.

``check`` squares the options."""
from math import sqrt

PARAMS = {'z': 1j}
ANSWER = '1'
VARIANTS = [{'z': -1j}]


def solve(z=1j):
    return '1' if z == 1j else '2'


def check(z=1j):
    a, b = (1 + 1j) / sqrt(2), (1 - 1j) / sqrt(2)
    return ', '.join(str(i) for i, o in enumerate(((a, -a), (b, -b), (a, -b), (b, -a)), 1) if all(abs(v * v - z) < 1e-9 for v in o)) or '5'
