"""ข้อ 9 — with u = (3/2)ᵃ the inequality is 3u² − 5u + 2 < 0, so 2/3 < u < 1 and −1 < a < 0; then 1 < |a − 1| < 2.

The form is log₃(b·6ᵃ − c·4ᵃ) > log₃ d + 2a. The answer is the interval for a. ``check`` scans the logarithmic
inequality itself and bisects both ends."""
import math

PARAMS = {'b': 5, 'c': 2, 'd': 3}
ANSWER = (-1, 0)
TOL = 1e-7
VARIANTS = [{'b': 7}, {'c': 3, 'd': 2}, {'b': 4, 'c': 1}]


def solve(b, c, d):
    root = math.sqrt(b * b - 4 * c * d)
    return tuple(math.log((b + s * root) / (2 * d), 1.5) for s in (-1, 1))


def check(b, c, d):
    def holds(a):
        inside = b * 6 ** a - c * 4 ** a
        return inside > 0 and math.log(inside, 3) > math.log(d, 3) + 2 * a
    xs = [-8 + i / 50 + 0.0007 for i in range(800)]
    ends = []
    for x, y in zip(xs, xs[1:]):
        if holds(x) != holds(y):
            inner = holds(y)
            for _ in range(60):
                mid = (x + y) / 2
                x, y = (x, mid) if holds(mid) == inner else (mid, y)
            ends.append(x)
    assert len(ends) == 2
    return tuple(ends)
