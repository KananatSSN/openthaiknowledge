"""ข้อ 31 — B = (−√3/2, −1/2), so A = (−√3/2, 3/2) and |OA|² = 3.

``check`` turns with complex numbers."""
from math import sqrt

PARAMS = {'d': 2}
ANSWER = 3
VARIANTS = [{'d': 1}]


def solve(d=2):
    return 3 / 4 + (d - 1 / 2) ** 2


def check(d=2):
    b = complex(1 / 2, -sqrt(3) / 2) / 1j
    return abs(b + d * 1j) ** 2
