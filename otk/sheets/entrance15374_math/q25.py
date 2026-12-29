"""ข้อ 25 — 9u + 8v = 5 and 6u + 4v = 3 give u = 1/3, v = 1/4: x = −1, y = −2 and y² − 2x = 6.

``check`` puts x and y back into the matrix product after a search over whole numbers."""
from fractions import Fraction
from math import log

PARAMS = {'right': (5, 3)}
ANSWER = 6
VARIANTS = [{'right': (17, 10)}, {'right': (35, 22)}]


def solve(right=(5, 3)):
    p, q = right
    det = 9 * 4 - 8 * 6
    u, v = Fraction(4 * p - 8 * q, det), Fraction(9 * q - 6 * p, det)
    return (log(v) / log(2)) ** 2 - 2 * log(u) / log(3)


def check(right=(5, 3)):
    (x, y), = [(x, y) for x in range(-9, 10) for y in range(-9, 10)
               if 9 * Fraction(3) ** x + 8 * Fraction(2) ** y == right[0]
               and 6 * Fraction(3) ** x + 4 * Fraction(2) ** y == right[1]]
    return y * y - 2 * x
