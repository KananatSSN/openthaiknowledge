"""ข้อ 1 — 1/(n + √n) + 1/(n − √n) = 2/(n − 1): 2 for n = 2 and 1 for n = 3; (√2 + √3)/(√3 − √2 + √8) = (√2 + √3)/(√3 + √2) = 1.
Total 4.

The answer is the value. ``solve`` uses the pair rule; ``check`` evaluates every term."""

from fractions import Fraction

PARAMS = {'ns': (2, 3)}
ANSWER = 4.0
VARIANTS = [{'ns': (2, 5)}, {'ns': (4, 3)}, {'ns': (5, 6)}]
TOL = 1e-9


def solve(ns=(2, 3)):
    return float(sum(Fraction(2, n - 1) for n in ns) + 1)


def check(ns=(2, 3)):
    import math
    s = sum(1 / (n + math.sqrt(n)) + 1 / (n - math.sqrt(n)) for n in ns)
    return s + (math.sqrt(2) + math.sqrt(3)) / (math.sqrt(3) - math.sqrt(2) + math.sqrt(8))
