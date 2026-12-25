"""ข้อ 9 — the limit solves L = ½ + √L, so √L = (1 + √3)/2 and L ≈ 1.87 > 1: choice 1.

``c`` is the ½ and ``first`` is a₁. ``check`` follows the sequence."""
import math

PARAMS = {'c': 0.5, 'first': 0}
ANSWER = (1,)
VARIANTS = [{'c': 0}, {'c': 0, 'first': 0.25}, {'c': 0.1}]


def solve(c, first):
    root = 0 if c == first == 0 else (1 + math.sqrt(1 + 4 * c)) / 2
    return (1,) if root > 1 else (2,) if root < 1 else (3,)


def check(c, first):
    a = first
    for _ in range(300):
        a = c + math.sqrt(a)
    return (3,) if abs(a - 1) < 1e-9 else (1,) if a > 1 else (2,)
