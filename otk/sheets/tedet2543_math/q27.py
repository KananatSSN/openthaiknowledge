"""ข้อ 27 — Triangles, squares and hexagons.

``check`` fits the angles around a point; t is the angle 360° to be filled."""
from fractions import Fraction

PARAMS = {'t': 360}
ANSWER = 3
VARIANTS = [{'t': 180}]


def solve(t=360):
    # k corners of n-gons: k(n − 2) · 180 = t · n
    return sum(1 for n in range(3, 400) if (t * n) % (180 * (n - 2)) == 0)


def check(t=360):
    found = 0
    for n in range(3, 400):
        corner = Fraction(180 * (n - 2), n)
        total = corner
        while total < t:
            total += corner
        found += total == t
    return found

