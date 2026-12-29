"""ข้อ 23 — 4 − 3x − x² = (4 + x)(1 − x), so f(x) = log(x + 4) on (−4, 1); x = −3 gives log₃ 3 = 1.

``check`` tests the domain on quarters and bisects for the zero."""
from math import log, log10

PARAMS = {'base': 3}
ANSWER = '(1), (2)'
VARIANTS = [{'base': 5}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(base=3):
    return _label(True, (-3 + 4) * (-3 + 6) == base)


def check(base=3):
    G = [k / 4 for k in range(-40, 41)]
    dom = [x for x in G if 4 - 3 * x - x * x > 0 and 1 - x > 0]
    lo, hi = -4 + 1e-9, 1 - 1e-9
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if log10(4 - 3 * x - x * x) - log10(1 - x) < 0 else (lo, x)
    return _label(dom == [x for x in G if -4 < x < 1], abs(log((lo + 4) * (lo + 6)) / log(base) - 1) < 1e-9)
