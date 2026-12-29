"""ข้อ 7 — For x ≥ −1/2: 2 < (2x + 1)(x + 2) gives x(2x + 5) > 0, so x > 0.

``check`` tests eighths."""
from math import sqrt

PARAMS = {'k': 2}                               # √((2x + 1)/k)
ANSWER = '2'
VARIANTS = [{'k': 5}]


def solve(k=2):
    return '2' if (-5 + sqrt(25 - 8 * (2 - k))) / 4 == 0 else 'ไม่มี'


def check(k=2):
    G = [j / 8 for j in range(-40, 81)]
    A = [x for x in G if x > -2 and 2 * x + 1 >= 0 and 1 / sqrt(x + 2) < sqrt((2 * x + 1) / k) - 1e-12]
    opts = (lambda x: x > -2, lambda x: x > 0, lambda x: x >= 0, lambda x: -0.5 <= x <= 0)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if A == [x for x in G if o(x)]) or 'ไม่มี'
