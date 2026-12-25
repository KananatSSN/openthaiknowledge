"""ข้อ 13 — a⃗ + b⃗ + c⃗ = 0⃗ gives |a⃗|² = 15 + 10 = 25 and |b⃗|² = 15 + 21 = 36; the area is ½√(25·36 − 15²) = 15√3/2.

ab, bc, ca are the dot products. ``check`` uses Heron's formula with the three side lengths."""
import math

PARAMS = {'ab': -15, 'bc': -21, 'ca': -10}
ANSWER = 15 * math.sqrt(3) / 2
VARIANTS = [{'ab': -9, 'bc': -16, 'ca': 0}, {'ab': -2, 'bc': -2, 'ca': -2}, {'ab': 3}]


def solve(ab, bc, ca):
    return math.sqrt((ab + ca) * (ab + bc) - ab * ab) / 2


def check(ab, bc, ca):
    a, b, c = math.sqrt(-ab - ca), math.sqrt(-ab - bc), math.sqrt(-bc - ca)
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))
