"""ข้อ 13 — cot B + cot C = sin A/(sin B sin C), and sin B = 3k/2, sin C = 2k: k/(3k²) = 1/(3k).

``sides`` are the 2, 3 and 4. The answer is the factor of 1/k. ``check`` uses the cosine rule."""
import math
from fractions import Fraction

PARAMS = {'sides': (2, 3, 4)}
ANSWER = Fraction(1, 3)
VARIANTS = [{'sides': (3, 4, 5)}, {'sides': (5, 5, 6)}, {'sides': (7, 5, 3)}]


def solve(sides):
    a, b, c = sides
    return Fraction(a * a, b * c)


def check(sides):
    a, b, c = sides
    angle = lambda x, y, z: math.acos((y * y + z * z - x * x) / (2 * y * z))
    A, B, C = angle(a, b, c), angle(b, a, c), angle(c, a, b)
    return (math.cos(B) / math.sin(B) + math.cos(C) / math.sin(C)) * math.sin(A)
