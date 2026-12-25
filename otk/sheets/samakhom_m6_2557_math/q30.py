"""ข้อ 30 — x = 0 always works. For ax < 1 there is also x = (a − 1)/a, unless a is 0 or 1; for a ≥ 2 the other case adds roots: a = 0, 1.

``k`` is the 2 of 1 − 2a. ``check`` counts the roots for a in sixtieths."""
import math
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = (0, 1)
VARIANTS = [{'k': 3}, {'k': 4}, {'k': 5}]


def solve(k):
    return 0, Fraction(1, k - 1)


def check(k):
    def roots(a, b, c):
        if a == 0:
            return [Fraction(-c) / b] if b else []
        d = b * b - 4 * a * c
        if d < 0:
            return []
        return [(-b - math.sqrt(d)) / (2 * a), (-b + math.sqrt(d)) / (2 * a)]
    out = []
    for j in range(-300, 301):
        a = Fraction(j, 60)
        right = (a, 1 - k * a, 1)
        found = [x for x in roots(right[0], right[1] - a, 2) if a * x >= 1 - 1e-12]
        found += [x for x in roots(right[0], right[1] + a, 0) if a * x < 1 + 1e-12]
        if len({round(float(x), 9) + 0.0 for x in found}) == 1:
            out.append(a)
    return tuple(out)
