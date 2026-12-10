"""ข้อ 1 — the hemisphere (r = 12) holds 1152π, so the cone holds 768π = 48πh: h = 16 and l = √(16² + 12²) = 20; h + l = 36.

The answer is h + l. Volumes are in units of π. ``check`` tries heights."""

from fractions import Fraction

PARAMS = {'d': 24, 'vol': 1920}
ANSWER = 36
VARIANTS = [{'vol': 1728}, {'d': 18, 'vol': 810}, {'d': 12, 'vol': 432}]
TOL = 1e-6


def solve(d=24, vol=1920):
    import math
    r = Fraction(d, 2)
    h = (vol - Fraction(2, 3) * r ** 3) * 3 / (r * r)
    l2 = h * h + r * r
    sl = math.isqrt(int(l2)) if l2.denominator == 1 else None
    v = h + (sl if sl is not None and sl * sl == l2 else Fraction(math.sqrt(l2)))
    return int(v) if v.denominator == 1 else float(v)


def check(d=24, vol=1920):
    import math
    r = d / 2
    h = next(k / 100 for k in range(1, 10 ** 6) if abs(2 / 3 * r ** 3 + r * r * (k / 100) / 3 - vol) < 1e-9)
    v = h + math.hypot(h, r)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
