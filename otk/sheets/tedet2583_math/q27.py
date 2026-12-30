"""ข้อ 27 — Under the seat lies a right triangle with the sides L − t, L and L + t, so L = 4t; the height is L + (0.8L + 0.6t) + t = 8.8t = 44.

``check`` finds the thickness by bisection; h is the 44."""
from fractions import Fraction

PARAMS = {'h': 44}
ANSWER = 30
VARIANTS = [{'h': 88}]


def solve(h=44):
    return Fraction(60 * h, 88)


def check(h=44):
    # for the thickness 1 find the length whose triangle under the seat is right-angled
    lo, hi = 1.5, 50.0
    for _ in range(200):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if (s - 1) ** 2 + s * s < (s + 1) ** 2 else (lo, s)
    up = lo / (lo + 1)                       # the left block falls under the angle with this sine
    deep = lo * up + (lo - 1) / (lo + 1)     # its length and its thickness downwards
    return round(6 * h / (lo + deep + 1), 9)

