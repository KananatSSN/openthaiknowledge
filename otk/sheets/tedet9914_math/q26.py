"""ข้อ 26 — AC = 28 − 8 = 20 with the sides 12 and 16; EF = 12 − 8 = 4, and the area is EF · 4 = 16.

``check`` uses coordinates; the sides follow from p and r."""
from math import hypot, sqrt

PARAMS = {'p': 56, 'r': 4}
ANSWER = 16
TOL = 1e-09
VARIANTS = [{'p': 34, 'r': 2}]


def solve(p=56, r=4):
    d = p / 2 - 2 * r
    gap = sqrt(2 * d * d - (p / 2) ** 2)          # BC - AB
    return gap * r


def check(p=56, r=4):
    s = p // 2
    a, b = next((a, b) for a in range(1, s) for b in range(a + 1, s) if a + b == s and abs(hypot(a, b) - (s - 2 * r)) < 1e-9)
    # B = (0, 0), A = (0, a), C = (b, 0); the feet of O and O' on AC
    d = hypot(a, b)
    u = (b / d, -a / d)
    O1, O2 = (r, r), (b - r, a - r)
    e, f = ((x * u[0] + (y - a) * u[1]) for x, y in (O1, O2))
    return round(abs(f - e) * (abs((O2[0] - O1[0]) * u[1] - (O2[1] - O1[1]) * u[0])) / 2, 9)

