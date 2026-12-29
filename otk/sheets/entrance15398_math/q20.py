"""ข้อ 20 — The parabola's vertex is (4, 2), so a = 5, b = 3 and the centre is (−1, 2): 9x² + 25y² + 18x − 100y − 116 = 0.

``check`` reads the centre and axes off the options."""
from math import sqrt

PARAMS = {'c': -1}                              # the centre is on x = c
ANSWER = '2'
VARIANTS = [{'c': 9}]
_O = ((-18, -100, -116), (18, -100, -116), (18, -100, -316))      # 9x² + 25y² + dx + ey + f = 0


def solve(c=-1):
    a = abs(4 - c)
    if a != 5:
        return '4'
    p = (-18 * c, -100, 9 * c * c + 100 - 225)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == p) or '4'


def check(c=-1):
    top = next((x / 2, (x * x / 4 - 4 * x + 20) / 2) for x in range(-40, 41) if 2 * (x / 2) == 8)      # y′ = 0
    ok = []
    for i, (d, e, f) in enumerate(_O, 1):
        h, k = -d / 18, -e / 50
        s = 9 * h * h + 25 * k * k - f
        a, b = sqrt(s / 9), sqrt(s / 25)
        if h == c and abs(2 * b - 6) < 1e-9 and top in ((h + a, k), (h - a, k)):
            ok.append(str(i))
    return ', '.join(ok) or '4'
