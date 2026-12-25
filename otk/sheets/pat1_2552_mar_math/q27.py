"""ข้อ 27 — the two squares add to 2(|z₁|² + |z₂|²), so the value is (5 + 1)/2 = 3.

``p`` and ``q`` are the 5 and 1. ``check`` builds such numbers."""
import cmath
import math
from fractions import Fraction

PARAMS = {'p': 5, 'q': 1}
ANSWER = 3
VARIANTS = [{'p': 0}, {'q': 9}, {'p': 7, 'q': 2}]


def solve(p, q):
    return Fraction(p + q, 2)


def check(p, q):
    s, d = cmath.rect(math.sqrt(p), 0.4), cmath.rect(math.sqrt(q), 2.1)
    return abs((s + d) / 2) ** 2 + abs((s - d) / 2) ** 2
