"""ข้อ 26 — each layer has ¼·⅔ = 1/6 of the volume below it; with layers without end the sum is 10/(5/6) = 12.

The paper does not say how many layers there are; the key takes them without end. ``v``, ``r`` and ``h`` are the 10, ½ and ⅔. ``check``
adds many layers."""
from fractions import Fraction

PARAMS = {'v': 10, 'r': Fraction(1, 2), 'h': Fraction(2, 3)}
ANSWER = 12
VARIANTS = [{'h': Fraction(4, 5)}, {'v': 35, 'r': Fraction(1, 3)}, {'r': Fraction(9, 10)}]


def solve(v, r, h):
    return v / (1 - r * r * h)


def check(v, r, h):
    radius, height, total = 1.0, 1.0, 0
    for _ in range(300):
        total += float(v) * radius * radius * height
        radius, height = radius * float(r), height * float(h)
    return total
