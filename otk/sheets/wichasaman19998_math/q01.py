"""ข้อ 1 — over the common denominator 6 − 5 = 1 the numerators are (√6 + √5)² + (√6 − √5)² = 2(6 + 5) = 22.

The answer is (√p + √q)/(√p − √q) + (√p − √q)/(√p + √q). ``solve`` uses 2(p + q)/(p − q); ``check`` evaluates
the surds in floating point."""

import math
from fractions import Fraction

PARAMS = {'p': 6, 'q': 5}
ANSWER = 22
VARIANTS = [{'p': 7}, {'p': 3, 'q': 2}, {'p': 10, 'q': 6}]


def solve(p=6, q=5):
    return Fraction(2 * (p + q), p - q)


def check(p=6, q=5):
    s, t = math.sqrt(p), math.sqrt(q)
    return (s + t) / (s - t) + (s - t) / (s + t)
