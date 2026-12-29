"""ข้อ 34 — 54 is z = −1.2, the 11.51st percentile, and the 33rd is z = −0.44: 57.8.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'pct': (10, 15, 33), 'mark': 57.8}
ANSWER = '(1), (2)'
VARIANTS = [{'pct': (12, 15, 33)}, {'mark': 58.8}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(pct=(10, 15, 33), mark=57.8):
    line = 50 - 38.49
    third = 60 - 5 * {17.0: 0.44}[50 - pct[2]]
    return _label(pct[0] < line < pct[1], abs(third - mark) < 1e-9)


def check(pct=(10, 15, 33), mark=57.8):
    def score(p):
        lo, hi = 0.0, 120.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if 50 * (1 + erf((m - 60) / 5 / sqrt(2))) < p else (lo, m)
        return lo
    a, b, c = map(score, pct)
    return _label(a < 54 <= min(b, c), abs(c - mark) < 0.05)
