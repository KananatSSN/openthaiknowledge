"""ข้อ 42 — The identity is 1 − i; w = 1/√2 − i/2, so |w|² + |z|² = 3/4 + 6.

``check`` finds the identity and then w from the rule."""
from math import sqrt

PARAMS = {'b': -2}                              # z = √2 + bi
ANSWER = 6.75
VARIANTS = [{'b': -1}]


def solve(b=-2):
    return 1 / 2 + 1 / b ** 2 + 2 + b * b


def check(b=-2):
    a = sqrt(2)

    def undo(re, im):                           # the w with z ∗ w = re + im·i
        return re / a, -im / b
    e = undo(a, b)
    c, d = undo(*e)
    return c * c + d * d + a * a + b * b
