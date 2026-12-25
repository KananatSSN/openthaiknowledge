"""ข้อ 15 — tan B = b sin C/(a − b cos C) = 1, so B = 45° and sin 3B = sin 135° = √2/2.

``r`` = b/a = √3 − 1 and C is in degrees. ``check`` finds c by the cosine rule, then the angle B from the three sides."""
import math

PARAMS = {'r': math.sqrt(3) - 1, 'C': 30}
ANSWER = math.sqrt(2) / 2
VARIANTS = [{'C': 60}, {'r': 0.5}, {'r': 2, 'C': 100}]


def solve(r, C):
    t = math.radians(C)
    return math.sin(3 * math.atan2(r * math.sin(t), 1 - r * math.cos(t)))


def check(r, C):
    a, b = 1.0, r
    c = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(C)))
    cos_b = (a * a + c * c - b * b) / (2 * a * c)
    s = math.sqrt(1 - cos_b ** 2)
    return 3 * s - 4 * s ** 3
