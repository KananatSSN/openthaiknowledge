"""ข้อ 20 — a → 1/3 and b → −1: 1/3 + 1 − 1/3.

``check`` takes a large n."""
from fractions import Fraction as F

PARAMS = {'k': 3, 'top': 1}                     # (n² + n + 1)/(kn² + 1), (2ⁿ − top · 5ⁿ)/(5ⁿ + 9)
ANSWER = 1
TOL = 1e-5
VARIANTS = [{'top': 2}, {'k': 2, 'top': -1}]


def solve(k=3, top=1):
    a, b = F(1, k), -top
    return a - b + a * b


def check(k=3, top=1):
    n = 10 ** 6
    a, m = F(n * n + n + 1, k * n * n + 1), 400
    b = F(2 ** m - top * 5 ** m, 5 ** m + 9)
    return float(a - b + a * b)
