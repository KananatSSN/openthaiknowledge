"""ข้อ 8 — x = (y − 3)² + 1: y is any number and x ≥ 1. The inverse exchanges the two.

``check`` finds the pairs on a grid."""
from math import sqrt

PARAMS = {'c': 10}                              # x = y² − 6y + c
ANSWER = '3'
VARIANTS = [{'c': 9}]


def solve(c=10):
    return {1: '3', 0: '1'}.get(c - 9, 'ไม่มี')


def check(c=10):
    G = [k / 4 for k in range(-40, 41)]
    D = list(G) if all(isinstance(y * y - 6 * y + c, (int, float)) for y in G) else []
    R = [x for x in G if 36 - 4 * (c - x) >= 0 and abs((3 + sqrt(9 - c + x)) ** 2 - 6 * (3 + sqrt(9 - c + x)) + c - x) < 1e-9]
    opts = ((G, [y for y in G if y >= 0]), ([x for x in G if x >= 0], G), (G, [x for x in G if x >= 1]), ([y for y in G if y >= 1], G))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if o == (D, R)) or 'ไม่มี'
