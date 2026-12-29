"""ข้อ 25 — cancel z + 8: |z − 4| = |z − 8|, so a = 6, and b = √(61 − 36).

``check`` walks round the circle |z|² = 61."""
from cmath import exp
from math import pi, sqrt

PARAMS = {'p': 4, 'q': 8, 'sq': 61}
ANSWER = 11
VARIANTS = [{'sq': 100}, {'p': 2, 'sq': 41}]


def solve(p=4, q=8, sq=61):
    a = (p + q) / 2
    return a + sqrt(sq - a * a)


def check(p=4, q=8, sq=61):
    def gap(t):
        z = sqrt(sq) * exp(1j * t)
        return abs((z * z + (q - p) * z - p * q) / (z * z - q * q)) - 1
    lo, hi = 1e-6, pi - 1e-3            # positive near z = r, negative near z = −r
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if gap(t) > 0 else (lo, t)
    z = sqrt(sq) * exp(1j * lo)
    return round(z.real + z.imag, 9)
