"""ข้อ 13 — A = 3, B = 7 and C = 4.

``check`` finds the digits by computing; e is the exponent 9 of 2⁹."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'e': 9}
ANSWER = 347
VARIANTS = [{'e': 6}]


def solve(e=9):
    digits = sorted((3, 6 + (e - 5 > 3), 4))
    return digits[0] * 100 + digits[1] * 10 + digits[2]


def check(e=9):
    a = next(k for k in range(1, 10) if Fraction(5, k) == 1 + Fraction(6, 9))
    b = len(str(2 ** e * 5 ** 5))
    c = 5 * 10 ** 3 // 7 % 10
    return min(100 * x + 10 * y + z for x, y, z in permutations((a, b, c)))

