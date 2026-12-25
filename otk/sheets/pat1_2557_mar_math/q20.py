"""ข้อ 20 — aₙ = (16n + 1)/(√(n² + 16n + 3) + √(n² + 2)) → 8, and the cube root is 2.

16 is ``b``. ``check`` evaluates aₙ for a large n."""
from math import isqrt

PARAMS = {'b': 16}
ANSWER = 2
TOL = 1e-4
VARIANTS = [{'b': 54}, {'b': 2}, {'b': 250}]


def solve(b):
    return round((b / 2) ** (1 / 3), 10)


def check(b):
    n = 10 ** 8
    scale = 10 ** 12
    root = lambda v: isqrt(v * scale * scale)            # many correct digits, so the difference stays exact enough
    return ((root(n * n + b * n + 3) - root(n * n + 2)) / scale) ** (1 / 3)
