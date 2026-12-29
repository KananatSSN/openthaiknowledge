"""ข้อ 21 — F₁(0, −6) and F₂(2, 0): x(x − 2) + (y + 6)y = 0.

``check`` works from the middle and the radius."""
from fractions import Fraction as F

PARAMS = {'p': -24, 'q': 8}
ANSWER = '-2, 6, 0'
VARIANTS = [{'p': 16}, {'q': -12}]


def solve(p=-24, q=8):
    return f'{F(-q, 4)}, {F(-p, 4)}, 0'


def check(p=-24, q=8):
    a, b = (F(0), F(p, 4)), (F(q, 4), F(0))
    m = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    r2 = ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) / 4
    return f'{-2 * m[0]}, {-2 * m[1]}, {m[0] ** 2 + m[1] ** 2 - r2}'
