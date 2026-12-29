"""ข้อ 39 — focus (1, 2) and P(5, 2); the centre (3, −¼) gives r² = 9 + 1/16.

``check`` takes the side lengths of the triangle: R = abc/(4 · area)."""
from fractions import Fraction as F

PARAMS = {'e': 20}                              # y² − 4y + 8x = e
ANSWER = F(145, 16)
VARIANTS = [{'e': 28}, {'e': 12}]


def solve(e=20):
    v = F(e + 4, 8)
    f, p = v - 2, v + 2
    k = F(4 - f * p, 4)                         # x² + y² − (f + p)x − 2ky = 0 through (f, 2): 4 + f² − (f + p)f = 4k
    return (F(f + p) / 2) ** 2 + k ** 2


def check(e=20):
    v = (e + 4) / 8
    f, p = v - 2, v + 2
    # every point of the parabola is as far from (f, 2) as from x = p
    assert all(abs(((x - f) ** 2 + (y - 2) ** 2) ** 0.5 - (p - x)) < 1e-9 for y in (0, 5) for x in ((e + 4 * y - y * y) / 8,))
    a2, b2, c2 = f * f + 4, p * p + 4, (p - f) ** 2
    area = abs(f * 2 - p * 2) / 2
    return a2 * b2 * c2 / (16 * area ** 2)
