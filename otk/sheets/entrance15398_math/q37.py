"""ข้อ 37 — Both √x and −1/√x rise, from −∞ to ∞.

``check`` follows the values from 10⁻⁹ to 10⁹."""
from math import sqrt

PARAMS = {'s': -1}                              # √x + s/√x
ANSWER = '4'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '4' if s < 0 else '2'                # √x + 1/√x ≥ 2


def check(s=-1):
    v = [sqrt(10 ** (k / 10)) + s / sqrt(10 ** (k / 10)) for k in range(-90, 91)]
    top, low = 0 < v.index(max(v)) < 180, 0 < v.index(min(v)) < 180
    return '3' if top and low else '1' if top else '2' if low else '4'
