"""ข้อ 10 — 1 is (x − 1)² = 2(y + 1)², two lines; 2 opens along the Y axis; 4 needs + 41; the asymptotes of 3 have slopes ±1.

``check`` tests centres, foci and points."""
from math import hypot, sqrt

PARAMS = {'c': -1}                              # the constant term in option 1
ANSWER = '3'
VARIANTS = [{'c': 1}]


def solve(c=-1):
    return '3' if c == -1 else '1, 3'


def check(c=-1):
    def f(x, y):
        return x * x - 2 * y * y - 2 * x - 4 * y + c
    one = all(abs(f(1 + d, -1 + e) - f(1 - d, -1 - e)) < 1e-9 for d in (1, 2) for e in (1, 3)) and f(1, -1) != 0
    d = {round(abs(hypot(x - 3 * sqrt(5), y) - hypot(x + 3 * sqrt(5), y)), 6) for x in (0, 1, 2) for y in (sqrt(4 * x * x + 36),)}
    m = [s for s in (-3, -2, -1, 1, 2, 3) if 1 - s * s == 0]     # x² − y² = 0 on the asymptotes y = sx
    four = all(5 * y * y - 4 * x * x + 32 * x + 50 * y == 0 for x, y in ((4, -3), (4, -7)))
    return ', '.join(str(i) for i, v in enumerate((one, len(d) == 1, m[0] * m[1] == -1, four), 1) if v)
