"""ข้อ 48 — on the left −√(1 − x) → 0, on the right −(1 + √x) → −2.

``check`` evaluates close to 1."""
from math import sqrt

PARAMS = {'sign': 1}                            # |1 − x|/(sign · (1 − √x))
ANSWER = '4'
VARIANTS = [{'sign': -1}]


def solve(sign=1):
    return '4' if sign > 0 else '3'


def check(sign=1):
    h = 1e-9
    left = (abs(1 - h) - 1) / sqrt(h)
    right = abs(h) / (sign * (1 - sqrt(1 + h)))
    left, right = round(left, 3), round(right, 3)
    truth = (abs(left) > 1e3 and abs(right) > 1e3, left > 0 > right, left + right == 2, left + right == -2)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)
