"""ข้อ 4 — symmetry gives x = 0 or 1, and x = 0 is singular; with x = 1, A⁻¹ − A = −4I.

``check`` tries every quarter value of x."""
from fractions import Fraction as F

PARAMS = {'k': 2}
ANSWER = 64
VARIANTS = [{'k': 1}, {'k': 3}]


def solve(k=2):
    # A = [[1, 2], [2, 3]]: trace 4, det −1, so A⁻¹ = A − 4I by Cayley–Hamilton
    return (k * -4) ** 2


def check(k=2):
    for i in range(-40, 41):
        x = F(i, 4)
        a, b, c, d = x, x * x + x, 3 * x * x - x, 2 * x + 1
        det = a * d - b * c
        if b == c and det:
            m = [d / det - a, -b / det - b, -c / det - c, a / det - d]
            return k * k * (m[0] * m[3] - m[1] * m[2])
