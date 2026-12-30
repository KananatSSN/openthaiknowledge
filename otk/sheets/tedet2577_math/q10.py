"""ข้อ 10 — 0.1 cm on the map is 50 m.

``check`` computes the two bounds; s is the scale 50000."""
from fractions import Fraction

PARAMS = {'s': 50000}
ANSWER = 50
VARIANTS = [{'s': 20000}]


def solve(s=50000):
    return s // 1000


def check(s=50000):
    low, high = Fraction('3.65'), Fraction('3.75')
    return (high * s - low * s) / 100

