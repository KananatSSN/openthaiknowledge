"""ข้อ 4 — ABCD is a trapezoid between the parallels with bases 5 and 10 and height 4: area 30.

The answer is the area. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'h': 4, 'ab': 5, 'k': 2}
ANSWER = 30
VARIANTS = [{'h': 6}, {'ab': 7}, {'k': 3}]


def solve(h=4, ab=5, k=2):
    v = Fraction((ab + k * ab) * h, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(h=4, ab=5, k=2):
    A, B = (2.0, 0.0), (2.0 + ab, 0.0)
    D, C = (1.0, float(h)), (1.0 + k * ab, float(h))
    P = [A, B, C, D]
    v = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
