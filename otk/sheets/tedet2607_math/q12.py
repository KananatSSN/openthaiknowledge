"""ข้อ 12 — b − a = √17 + √10, the square is 27 + 2√170 = 27 + √680.

``check`` searches x and y in floating point; h is the height of B."""
from math import dist

PARAMS = {'h': 4}
ANSWER = 707
VARIANTS = [{'h': 3}]


def solve(h=4):
    u, v = 1 + h * h, 10
    return u + v + 4 * u * v


def check(h=4):
    t = (dist((2, 0), (3, h)) + dist((2, 0), (-1, 1))) ** 2
    # x is the rational part: the square of the conjugate difference adds up with it to an integer
    w = (dist((2, 0), (3, h)) - dist((2, 0), (-1, 1))) ** 2
    x = round((t + w) / 2)
    return x + round((t - x) ** 2)

