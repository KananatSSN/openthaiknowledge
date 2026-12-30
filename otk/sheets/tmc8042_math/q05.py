"""ข้อ 5 — |u + v|² − |u − v|² = 4u·v, so the three say the same thing; with the zero vector perpendicular to all, all hold.

``check`` tests vectors with whole coordinates and decides "perpendicular" by Pythagoras; zero = False does not count the
zero vector as perpendicular to anything, which leaves only (3)."""
from itertools import product

PARAMS = {'zero': True}
ANSWER = '1, 2, 3'
VARIANTS = [{'zero': False}]


def solve(zero=True):
    return '1, 2, 3' if zero else '3'


def check(zero=True):
    good = [True] * 3
    for a, b, c, d in product(range(-3, 4), repeat=4):
        minus, plus = (a - c) ** 2 + (b - d) ** 2, (a + c) ** 2 + (b + d) ** 2
        lengths = a * a + b * b, c * c + d * d
        right = minus == sum(lengths) and (zero or all(lengths))
        good[0] &= a * c + b * d != 0 or right
        good[1] &= minus != plus or right
        good[2] &= not right or minus == plus
    return ', '.join(k for k, ok in zip('123', good) if ok)
