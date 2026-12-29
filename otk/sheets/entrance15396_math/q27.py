"""ข้อ 27 — 2x² + x − 1 = 0 gives x = −1, 1/2, where 4x − 8 is −12 and −6.

``check`` finds the crossings by bisection and the slopes by differences."""
from math import sqrt

PARAMS = {'m': 9}                               # the line y + mx = 6
ANSWER = '1'
VARIANTS = [{'m': 7}]
_O = ((-12, -6), (-10, -4), (-10, -7), (-9, -6))


def _pick(s):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if len(s) == 2 and all(abs(a - b) < 1e-6 for a, b in zip(o, sorted(s))))


def solve(m=9):
    d = sqrt((m - 8) ** 2 + 8)
    return _pick([(8 - m + e) - 8 for e in (d, -d)])


def check(m=9):
    def f(x):
        return 2 * x * x - 8 * x + 5
    s = []
    for k in range(-300, 300):
        a, b = (k + 0.3) / 30, (k + 1.3) / 30
        if (f(a) + m * a - 6) * (f(b) + m * b - 6) < 0:
            for _ in range(80):
                c = (a + b) / 2
                a, b = (a, c) if (f(a) + m * a - 6) * (f(c) + m * c - 6) <= 0 else (c, b)
            s.append(f(a + 0.5) - f(a - 0.5))
    return _pick(s)
