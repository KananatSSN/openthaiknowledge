"""ข้อ 5 — The product of the two cube roots is ∛(25 − 52) = −3, so x³ = 10 − 9x and x = 1.

``check`` computes the roots; ``solve`` bisects the cubic."""
from math import copysign, sqrt

PARAMS = {'a': 5}
ANSWER = 1
VARIANTS = [{'a': 6}]


def solve(a=5):
    p = (52 - a * a) ** (1 / 3)
    lo, hi = 0.0, 10.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x ** 3 + 3 * p * x - 2 * a < 0 else (lo, x)
    return lo


def check(a=5):
    return sum(copysign(abs(v) ** (1 / 3), v) for v in (a + 2 * sqrt(13), a - 2 * sqrt(13)))
