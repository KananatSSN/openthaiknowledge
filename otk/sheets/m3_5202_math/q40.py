"""ข้อ 40 — the volume (1/3)(√3/4)s²·12 = √3s² equals 64√3, so s = 8 (option 2).

The answer is the side for height h and volume k√3. ``check`` bisects on s."""

from fractions import Fraction

PARAMS = {'h': 12, 'k': 64}
ANSWER = 8
VARIANTS = [{'k': 100}, {'h': 6, 'k': 18}, {'h': 3, 'k': 36}]
TOL = 1e-9


def solve(h=12, k=64):
    import math
    s2 = Fraction(12 * k, h)
    s = math.isqrt(int(s2))
    assert s * s == s2
    return s


def check(h=12, k=64):
    import math
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (math.sqrt(3) / 4 * m * m) * h / 3 < k * math.sqrt(3) else (lo, m)
    v = lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
