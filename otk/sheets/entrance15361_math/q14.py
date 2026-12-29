"""ข้อ 14 — on x ≥ 1 the lower branch y = −√(x² + 2x − 3) always has y ≤ x; on x ≤ −3 neither branch does; the upper branch stays below x only up to y = 3/2.

``check`` scans points of the curve."""
from math import sqrt

PARAMS = {'left': 1, 'top': None}
ANSWER = 'ก'
VARIANTS = [{'top': 1.5}, {'left': -3}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(left=1, top=None):
    return _label(left == 1, top == 3 / 2)


def check(left=1, top=None):
    xs, ys = [], []
    for i in range(-20000, 20001):
        x = i / 1000
        inside = x * x + 2 * x - 3
        if inside >= 0:
            good = [y for y in (sqrt(inside), -sqrt(inside)) if y <= x + 1e-12]
            ys += good
            xs += [x] * bool(good)
    # values above the sample are never reached; the sample bottom goes on down without end
    return _label(abs(min(xs) - left) < 1e-9, top is not None and abs(max(ys) - top) < 1e-2)
