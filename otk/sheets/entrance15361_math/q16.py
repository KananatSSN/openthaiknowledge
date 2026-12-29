"""ข้อ 16 — f⁻¹ is 1 − x on [0, 1] and 1 + (x − 1)² beyond; it meets f at x = 2, and f⁻¹(a) = a only at 1/2 and 2.

``check`` looks for sign changes on a fine grid."""
from math import sqrt

PARAMS = {'start': 1, 'count': 2}
ANSWER = 'ข'
VARIANTS = [{'start': 3}, {'count': 3}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(start=1, count=2):
    return _label(start >= 2, count == 2)


def check(start=1, count=2):
    def f(x):
        return 1 - x if x <= 1 else 1 + sqrt(x - 1)

    def inv(x):
        return 1 - x if x <= 1 else 1 + (x - 1) ** 2

    def zeros(d, lo, hi, n=40013):
        pts = [d(lo + (hi - lo) * (i + 0.5) / n) for i in range(n)]
        return sum(p * q < 0 for p, q in zip(pts, pts[1:]))
    assert abs(inv(f(0.3)) - 0.3) < 1e-12 and abs(inv(f(7.7)) - 7.7) < 1e-12
    meets = zeros(lambda x: inv(x) - f(x), start + 1e-9, start + 50)
    return _label(meets == 0, zeros(lambda x: inv(x) - x, 0, 0.999) + zeros(lambda x: inv(x) - x, 1.001, 50) == count)
