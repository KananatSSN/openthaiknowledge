"""ข้อ 39 — with u = √(2 + x), v = √(2 − x): 10 − 3x = u² + 4v², so 3(u − 2v) = (u − 2v)². u = 2v gives x = 6/5, and u − 2v = 3 is
impossible since u ≤ 2. 6 + 5 = 11.

The first two coefficients are k and −2k, k = 3 as printed. ``check`` scans the printed equation and tests the ends of the
domain."""
import math
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 11
VARIANTS = [{'k': 2}, {'k': -4}, {'k': 4}]


def solve(k):
    roots = {Fraction(6, 5)}
    d = 20 - k * k                                       # u = k + 2v with u² + v² = 4
    if d >= 0:
        for s in (1, -1):
            v = (-2 * k + s * math.sqrt(d)) / 5
            if v >= -1e-12 and k + 2 * v >= -1e-12:
                roots.add(Fraction(2 - v * v).limit_denominator(1000))
    total = sum(roots)
    return total.numerator + total.denominator


def check(k):
    g = lambda x: k * math.sqrt(2 + x) - 2 * k * math.sqrt(2 - x) + 4 * math.sqrt(4 - x * x) - 10 + 3 * x
    roots = [x for x in (-2.0, 2.0) if abs(g(x)) < 1e-12]
    xs = [-2 + (j + 0.37) / 1000 for j in range(4000) if (j + 0.37) / 1000 < 4]
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            roots.append(a)
    total = Fraction(sum(roots)).limit_denominator(1000)
    return total.numerator + total.denominator
