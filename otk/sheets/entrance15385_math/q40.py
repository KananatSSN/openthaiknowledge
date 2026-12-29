"""ข้อ 40 — (x − 1)²/5 − (y − 2)²/4 = 1 has F(4, 2), and the radius is 2.

``check`` tests the points where each circle touches the axis and crosses the line y = 2."""
from math import sqrt

PARAMS = {'e': -36}                             # 4x² − 5y² − 8x + 20y + e = 0
ANSWER = '4'
VARIANTS = [{'e': 29 / 9 - 25}]
_O = ((-4, -4, 4), (-4, -4, 8), (-8, -4, 4), (-8, -4, 16))


def solve(e=-36):
    k = -16 - e                                 # 4(x − 1)² − 5(y − 2)² = k
    h = 1 + sqrt(k / 4 + k / 5)
    return ', '.join(str(i) for i, (p, q, r) in enumerate(_O, 1) if abs(p + 2 * h) < 1e-9 and q == -4 and abs(r - h * h) < 1e-9) or 'ไม่มี'


def check(e=-36):
    # |PF₁ − PF₂| is the same at two points of the hyperbola only for the right half-distance c
    k = -16 - e
    a = sqrt(k / 4)

    def gap(c):
        y = 5.0
        x = 1 + sqrt((k + 5 * (y - 2) ** 2) / 4)
        return sqrt((x - 1 + c) ** 2 + (y - 2) ** 2) - sqrt((x - 1 - c) ** 2 + (y - 2) ** 2) - 2 * a
    lo, hi = a, 50.0
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if gap(c) < 0 else (lo, c)
    h = 1 + lo
    pts = ((h, 0), (h, 4), (h - 2, 2), (h + 2, 2))
    return ', '.join(str(i) for i, (p, q, r) in enumerate(_O, 1)
                     if all(abs(x * x + y * y + p * x + q * y + r) < 1e-7 for x, y in pts)) or 'ไม่มี'
