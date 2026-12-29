"""ข้อ 20 — The normal y − 5 = −(x − 2)/2 meets x + y = 9 at (6, 3), and r² = 20.

``check`` tests the options: the point, the centre and the distance to the line."""
from math import sqrt

PARAMS = {'s': 9}                               # the centre is on x + y = s
ANSWER = '3'
VARIANTS = [{'s': 12}]
_O = ((-6, -6, 25), (-12, -6, 209), (-12, -6, 25), (-60 / 9, -102 / 9, 209 / 9))


def solve(s=9):
    x = 2 * (s - 6)
    y = s - x
    f = x * x + y * y - (x - 2) ** 2 - (y - 5) ** 2
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (-2 * x, -2 * y, f)) or 'ไม่มี'


def check(s=9):
    ok = []
    for i, (d, e, f) in enumerate(_O, 1):
        h, k = -d / 2, -e / 2
        q = h * h + k * k - f
        if q > 0 and abs(4 + 25 + 2 * d + 5 * e + f) < 1e-9 and abs(h + k - s) < 1e-9 and abs(abs(2 * h - k + 1) / sqrt(5) - sqrt(q)) < 1e-9:
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
