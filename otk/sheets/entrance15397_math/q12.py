"""ข้อ 12 — x|x| is x² for x ≥ 0 and −x² for x < 0, so the inverse is √x and −√(−x).

``check`` puts points of the inverse into the options."""
from math import sqrt

PARAMS = {'s': 1}                               # y = s·x|x|
ANSWER = '2'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '2' if s == 1 else '3'


def check(s=1):
    signs = ((1, 1), (1, -1), (-1, 1), (-1, -1))
    P = [(s * t * abs(t), t) for t in (k / 4 for k in range(-20, 21))]
    return ', '.join(str(i) for i, (a, b) in enumerate(signs, 1)
                     if all(abs(y - (a * sqrt(x) if x >= 0 else b * sqrt(-x))) < 1e-9 for x, y in P))
