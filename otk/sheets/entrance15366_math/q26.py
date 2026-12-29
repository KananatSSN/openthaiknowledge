"""ข้อ 26 — the conjugate is the other root: 3/a = 3/2 and c/a = 48/16, so 2x² − 3x + 6 at −2 is 20.

``check`` puts the root in the equation and divides."""
from math import sqrt

PARAMS = {'im2': 39, 'at': -2}                  # root 3/4 + (√im2/4)i
ANSWER = 20
VARIANTS = [{'at': 2}, {'im2': 23}]


def solve(im2=39, at=-2):
    c = 2 * (9 + im2) / 16
    return 2 * at * at - 3 * at + c


def check(im2=39, at=-2):
    z = complex(3, sqrt(im2)) / 4
    a = 3 * z.imag / (z * z).imag
    c = -(a * z * z - 3 * z).real
    rest = 0
    for k in (a, -3, c):
        rest = rest * at + k
    return round(rest, 9)
