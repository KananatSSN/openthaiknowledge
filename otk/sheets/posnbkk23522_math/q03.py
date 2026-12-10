"""ข้อ 3 — V − V/4 − 36 = 0.3V gives V = 80 m³; the new tank holds 128 = w · 2w · w, so w = 4 and its base is 4 × 8 = 32 m².

The answer is the new base area. ``check`` tries widths by bisection."""

from fractions import Fraction

PARAMS = {'used': (1, 4), 'extra': 36, 'left': 30, 'inc': 60}
ANSWER = 32
VARIANTS = [{'extra': 18}, {'inc': 35}, {'used': (1, 5), 'extra': 30, 'left': 50, 'inc': 60}]
TOL = 1e-6


def solve(used=(1, 4), extra=36, left=30, inc=60):
    V = Fraction(extra) / (1 - Fraction(*used) - Fraction(left, 100))
    new = V * (100 + inc) / 100
    w = round(float(new / 2) ** (1 / 3), 12)
    v = Fraction(2 * w * w).limit_denominator(10 ** 6)
    return int(v) if v.denominator == 1 else float(v)


def check(used=(1, 4), extra=36, left=30, inc=60):
    V = extra / (1 - used[0] / used[1] - left / 100)
    new = V * (1 + inc / 100)
    lo, hi = 0.0, 1e4
    for _ in range(200):
        w = (lo + hi) / 2
        lo, hi = (w, hi) if w * 2 * w * w < new else (lo, w)
    v = 2 * lo * lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
