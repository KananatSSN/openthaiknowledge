"""ข้อ 22 — y = −(4/3)(x + 1)(x − 3) has its top at x = 1: w = 16/3 and 3w = 16.

``check`` fits y = ax² + bx + c and uses c − b²/(4a)."""
from fractions import Fraction

PARAMS = {'left': -1, 'right': 3, 'cut': 4}
ANSWER = 16
VARIANTS = [{'cut': 6}, {'right': 5}, {'left': -2, 'right': 4, 'cut': 8}]


def solve(left=-1, right=3, cut=4):
    a = Fraction(cut, left * right)
    x = Fraction(left + right, 2)
    return 3 * a * (x - left) * (x - right)


def check(left=-1, right=3, cut=4):
    # a·left² + b·left = −cut and a·right² + b·right = −cut
    det = left ** 2 * right - right ** 2 * left
    a = Fraction(-cut * right + cut * left, det)
    b = Fraction(-cut * left ** 2 + cut * right ** 2, det)
    return 3 * (cut - b * b / (4 * a))
