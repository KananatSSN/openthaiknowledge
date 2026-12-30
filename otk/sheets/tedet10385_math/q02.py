"""ข้อ 2 — 3n + 2n = 40, so the base has 8 sides.

``check`` builds prisms and applies Euler's rule; s is the 40."""
from fractions import Fraction

PARAMS = {'s': 40}
ANSWER = 10
VARIANTS = [{'s': 30}]


def solve(s=40):
    return Fraction(s, 5) + 2


def check(s=40):
    for n in range(3, 100):
        edges = {(k, (k + 1) % n) for k in range(n)} | {(n + k, n + (k + 1) % n) for k in range(n)} | {(k, n + k) for k in range(n)}
        if len(edges) + 2 * n == s:
            return len(edges) - 2 * n + 2
    return None

