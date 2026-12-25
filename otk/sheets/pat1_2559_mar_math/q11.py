"""ข้อ 11 — A is on the asymptote and on the normal at (5, 5): A = (2, 1), radius 5, c = 10. Slope 3/4 gives a = 6, b = 8:
(y − 1)²/36 − (x − 2)²/64 = 1, that is 9x² − 16y² − 36x + 32y + 596 = 0.

T is the point of contact of a tangent 3x + 4y = const and the asymptote is 3x − 4y = k. The answer is the
(x, y, constant) coefficients beside 9x² − 16y². ``check`` walks along the normal and fits three points."""
import math
from fractions import Fraction

PARAMS = {'T': (5, 5), 'k': 2}
ANSWER = (-36, 32, 596)
TOL = 1e-6
VARIANTS = [{'k': 9}, {'T': (1, 3), 'k': 5}, {'T': (4, -1), 'k': -12}]


def solve(T, k):
    t = Fraction(k - 3 * T[0] + 4 * T[1], -7)            # A = T + t(3, 4)
    h, v = T[0] + 3 * t, T[1] + 4 * t
    c = 10 * abs(t)                                      # radius 5|t|
    a2 = (c * Fraction(3, 5)) ** 2
    return -18 * h, 32 * v, 9 * h * h - 16 * v * v + 16 * a2


def check(T, k):
    on = lambda t: 3 * (T[0] + 3 * t) - 4 * (T[1] + 4 * t) - k
    lo, hi = -100.0, 100.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if on(t) > 0 else (lo, t)
    h, v = T[0] + 3 * lo, T[1] + 4 * lo
    c = 2 * math.dist((h, v), T)
    a = c * math.sin(math.atan(0.75))
    b = math.sqrt(c * c - a * a)
    pts = ((h, v - a), (h, v + a), (h + b, v + a * math.sqrt(2)))
    rows = [[x, y, 1.0, 16 * y * y - 9 * x * x] for x, y in pts]
    for i in range(3):
        j = max(range(i, 3), key=lambda r: abs(rows[r][i]))
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [u / rows[i][i] for u in rows[i]]
        for r in range(3):
            if r != i:
                rows[r] = [p - rows[r][i] * q for p, q in zip(rows[r], rows[i])]
    return tuple(r[3] for r in rows)
