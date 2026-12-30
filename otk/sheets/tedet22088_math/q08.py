"""ข้อ 8 — Both triangles lose ABF, so the area is that of FBC.

``check`` subtracts for several positions of A; h is the height of F."""
from fractions import Fraction

PARAMS = {'h': 8}
ANSWER = 60
VARIANTS = [{'h': 10}]


def solve(h=8):
    return 15 * h // 2


def check(h=8):
    found = set()
    for top in range(h + 1, h + 6):
        whole = Fraction(15 * top, 2)
        inner = whole * (top - h) / top
        found.add(whole - inner)
    return found.pop() if len(found) == 1 else None

