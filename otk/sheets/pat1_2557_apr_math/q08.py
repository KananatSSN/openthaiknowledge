"""ข้อ 8 — 4(y − 1) = (x − 3)² has focus (3, 2). c = 2√13 and b = 6 give a² = 16: (y − 2)²/16 − (x − 3)²/36 = 1, that is
4x² − 9y² − 24x + 36y + 144 = 0.

The parabola is 4y = x² + Dx + G, ``c2`` is c² and ``conj`` the length of the conjugate axis. The answer is
(centre x, centre y, a², b²). ``check`` finds the focus from its chord and b by search on the asymptote triangle."""
import math
from fractions import Fraction

PARAMS = {'D': -6, 'G': 13, 'c2': 52, 'conj': 12}
ANSWER = (3, 2, 16, 36)
VARIANTS = [{'conj': 8}, {'D': 4, 'G': 0}, {'c2': 25, 'conj': 6, 'G': 1}]


def solve(D, G, c2, conj):
    h = Fraction(-D, 2)
    b2 = Fraction(conj * conj, 4)
    return h, (G - h * h) / 4 + 1, c2 - b2, b2


def check(D, G, c2, conj):
    y = lambda x: (x * x + D * x + G) / 4
    lo, hi = -100.0, 100.0
    for _ in range(200):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if y(p) < y(q) else (p, hi)
    h = round((lo + hi) / 2, 6)
    u, v = 0.01, 1000.0                                  # half the chord through the focus is twice its height
    for _ in range(200):
        t = (u + v) / 2
        u, v = (t, v) if 2 * (y(h + t) - y(h)) < t else (u, t)
    a = math.sqrt(c2) * math.cos(math.asin(conj / 2 / math.sqrt(c2)))
    return h, y(h) + u / 2, a * a, (conj / 2) ** 2
