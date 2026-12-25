"""ข้อ 7 — y = ½x² − 2x + 5 has the vertex (2, 3) and the directrix y = 2.5: 11 − 2.5 = 8.5 = √72.25.

``ys`` are the heights at x = −2, 0 and 2. ``check`` finds the focus from the distances."""
import math
from fractions import Fraction

PARAMS = {'ys': (11, 5, 3)}
ANSWER = Fraction(17, 2)
VARIANTS = [{'ys': (4, 0, 4)}, {'ys': (9, 1, 1)}, {'ys': (3, 2, 9)}]


def solve(ys):
    p, q, r = ys
    a, b = Fraction(p + r - 2 * q, 8), Fraction(r - p, 4)
    return p - (q - b * b / (4 * a) - 1 / (4 * a))


def check(ys):
    p, q, r = ys
    a, b = (p + r - 2 * q) / 8, (r - p) / 4
    h = -b / (2 * a)
    k = q + b * h / 2
    far = max((-2, 0, 2), key=lambda x: abs(x - h))
    y = dict(zip((-2, 0, 2), ys))[far]
    # the focus is e above the vertex and the directrix e below it
    lo, hi = 0.0, 100.0
    for _ in range(200):
        e = (lo + hi) / 2
        lo, hi = (e, hi) if math.hypot(far - h, y - k - e) > y - k + e else (lo, e)
    return p - k + lo
