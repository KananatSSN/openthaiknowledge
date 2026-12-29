"""ข้อ 16 — (ก) has the wrong sign before the root: only (−1 + √(1 + 4x²))/(2x) lies in (−1, 1); (ข) f′ = (1 + x²)/(1 − x²)² > 0.

``sign`` is the sign before the root. The answer lists the true statements. ``check`` tests both on a grid."""
from math import sqrt

PARAMS = {'sign': -1}
ANSWER = 'ข'
VARIANTS = [{'sign': 1}]


def solve(sign=-1):
    y = 1.0
    root = (-1 + sign * sqrt(1 + 4 * y * y)) / (2 * y)
    return 'ก, ข' if -1 < root < 1 else 'ข'


def check(sign=-1):
    xs = [i / 100 for i in range(-99, 100)]
    ys = [x / (1 - x * x) for x in xs]
    first = all(abs(x - ((-1 + sign * sqrt(1 + 4 * y * y)) / (2 * y) if y else 0)) < 1e-9 for x, y in zip(xs, ys))
    second = all(a < b for a, b in zip(ys, ys[1:]))
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
