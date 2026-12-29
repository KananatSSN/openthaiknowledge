"""ข้อ 2 — After 5π/4 the cosine is above the sine, up to 2π (and on to 9π/4).

``check`` tests points of the intervals, with the ends when they belong."""
from math import cos, pi, sin

PARAMS = {'start': 5}                           # statement 4 starts at 5π/4
ANSWER = '4'
VARIANTS = [{'start': 4}]


def solve(start=5):
    return '4' if start >= 5 else 'ไม่มี'


def check(start=5):
    def test(a, ends, rule):
        T = [a + (2 * pi - a) * k / 50 for k in range(0 if ends else 1, 51 if ends else 50)]
        return all(rule(cos(t) - sin(t)) for t in T)

    def less(d):
        return d < -1e-9

    def same(d):
        return abs(d) < 1e-9
    a, b = 3 * pi / 2, 5 * pi / 4
    t = (test(a, True, less), test(a, True, same), test(b, True, less), test(start * pi / 4, False, lambda d: d > 1e-9), test(b, False, same))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'
