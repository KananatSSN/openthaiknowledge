"""ข้อ 1 — 28² + 45² = 53², so B = 90° and t = 1 + sin²A + cos²A = 2.

``check`` finds the angles with the law of cosines; c is the side AB."""
from math import acos, sin

PARAMS = {'c': 28}
ANSWER = 't = 2'
VARIANTS = [{'c': 30}]


def solve(c=28):
    # t = 2 + 2 cos A cos B cos C, so the sign of cos B decides
    gap = c * c + 45 * 45 - 53 * 53
    return 't = 2' if gap == 0 else 't > 2' if gap > 0 else 't < 2'


def check(c=28):
    sides = (45, 53, c)
    t = 0
    for k in range(3):
        a, b, d = sides[k], sides[k - 1], sides[k - 2]
        t += sin(acos((b * b + d * d - a * a) / (2 * b * d))) ** 2
    return 't = 2' if abs(t - 2) < 1e-9 else 't > 2' if t > 2 else 't < 2'
