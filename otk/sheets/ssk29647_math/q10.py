"""ข้อ 1.10 — with π = 22/7: outside 10560, inside 7040 and two end rings 1540: 19140 cm².

The answer is the surface area. ``check`` adds the faces with floats."""

from fractions import Fraction

PARAMS = {'D': 42, 'd': 28, 'h': 80}
ANSWER = 19140
VARIANTS = [{'h': 50}, {'d': 14}, {'D': 56, 'd': 42, 'h': 21}]
NOTE = 'No π is printed; π = 22/7 gives exactly one choice.'


def solve(D=42, d=28, h=80):
    pi = Fraction(22, 7)
    v = pi * D * h + pi * d * h + 2 * pi * (Fraction(D * D - d * d, 4))
    return int(v) if v.denominator == 1 else float(v)


def check(D=42, d=28, h=80):
    pi = 22 / 7
    faces = [2 * pi * D / 2 * h, 2 * pi * d / 2 * h, pi * (D / 2) ** 2 - pi * (d / 2) ** 2, pi * (D / 2) ** 2 - pi * (d / 2) ** 2]
    v = sum(faces)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
