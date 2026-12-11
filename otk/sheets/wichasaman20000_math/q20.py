"""ข้อ 20 — f = a(x + 4)(x − 2) with f(0) = −8a = 16, so a = −2: f opens down with its maximum at x = −1, f(−1) = 18.

The answer is ('max' or 'min', value). ``check`` scans f on a fine grid."""

from fractions import Fraction

PARAMS = {'r1': -4, 'r2': 2, 'y0': 16}
ANSWER = ('max', 18)
VARIANTS = [{'y0': -8}, {'r1': -1, 'r2': 5, 'y0': 10}, {'r1': 1, 'r2': 3, 'y0': 6}]


def solve(r1=-4, r2=2, y0=16):
    a = Fraction(y0, r1 * r2)
    h = Fraction(r1 + r2, 2)
    return ('max' if a < 0 else 'min', a * (h - r1) * (h - r2))


def check(r1=-4, r2=2, y0=16):
    a = Fraction(y0, r1 * r2)
    f = lambda x: a * (x - r1) * (x - r2)
    vals = [f(Fraction(k, 8)) for k in range(-800, 801)]
    return ('max', max(vals)) if a < 0 else ('min', min(vals))
