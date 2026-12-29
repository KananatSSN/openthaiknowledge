"""ข้อ 37 — 2 cos(x − 60°) = √3 gives x = 30° and 90° in each turn.

``check`` tests twelfths of π in the printed equation."""
from math import cos, pi, sin, sqrt

PARAMS = {'turns': 2}
ANSWER = '2, 6, 26, 30'                         # in twelfths of π
VARIANTS = [{'turns': 1}, {'turns': 3}]


def solve(turns=2):
    return ', '.join(f'{24 * t + k}' for t in range(turns) for k in (2, 6))


def check(turns=2):
    return ', '.join(str(k) for k in range(24 * turns + 1) if abs(cos(k * pi / 12) - sqrt(3) * (1 - sin(k * pi / 12))) < 1e-9)
