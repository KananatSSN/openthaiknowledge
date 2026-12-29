"""ข้อ 17 — (3/5)(5/13) + (4/5)(12/13) = 63/65. (The angles add to about 104°, more than the printed π/2; the sine is the same.)

``check`` adds the angles."""
from math import acos, asin, sin

PARAMS = {'c': 5}                               # cos θ₂ = c/13
ANSWER = 63 / 65
VARIANTS = [{'c': 12}]


def solve(c=5):
    return (3 * c + 4 * (169 - c * c) ** 0.5) / 65


def check(c=5):
    return sin(asin(3 / 5) + acos(c / 13))
