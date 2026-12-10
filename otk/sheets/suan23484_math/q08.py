"""ข้อ 8 — mode A runs 2.25 m/s and mode B 13 m/s; 4,212 m each takes 1,872 + 324 = 2,196 s.

The answer is the seconds. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'km': (8424, 1000)}
ANSWER = 2196
VARIANTS = [{'km': (4212, 1000)}, {'km': (16848, 1000)}, {'km': (5850, 1000)}]


def solve(km=(8424, 1000)):
    a = 1 + 1 / Fraction(8, 10)
    b = 1 / (Fraction(1, 2) / (Fraction(5, 2) + 1 / Fraction(1, 4)))
    half = Fraction(km[0] * 1000, km[1]) / 2
    v = half / a + half / b
    return int(v) if v.denominator == 1 else float(v)


def check(km=(8424, 1000)):
    a = 1 + 1 / 0.8
    b = 1 / (0.5 / (2.5 + 1 / 0.25))
    half = km[0] / km[1] * 1000 / 2
    v = half / a + half / b
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
