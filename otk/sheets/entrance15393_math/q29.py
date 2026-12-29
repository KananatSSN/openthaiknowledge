"""ข้อ 29 — det A = −sin x and det(−A) = det A: sin² x − sin x + 4 = 6 leaves sin x = −1.

``check`` tries the four options."""
from math import acos, asin, cos, pi, sin

PARAMS = {'total': 6}
ANSWER = '2'
VARIANTS = [{'total': 4}]


def solve(total=6):
    s = {v for v in (-1, 0, 1) if v * v - v + 4 == total}
    return ', '.join(str(i) for i, v in ((1, 1), (2, -1), (3, 0)) if v in s)    # cos⁻¹(−1) = π is outside


def check(total=6):
    ok = []
    for i, x in enumerate((asin(1), asin(-1), acos(1), acos(-1)), 1):
        d = sin(2 * x) * cos(3 * x) - sin(3 * x) * cos(2 * x)
        e = -sin(2 * x) * -cos(3 * x) - -sin(3 * x) * -cos(2 * x)
        if abs(x) <= pi / 2 and abs(d * d + e + 4 - total) < 1e-9:
            ok.append(str(i))
    return ', '.join(ok)
