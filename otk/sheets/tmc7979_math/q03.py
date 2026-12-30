"""ข้อ 3 — a = 3/4, b = (−4)/(−3) = 4/3 and c = 6/7, so a < b and a < c.

``check`` counts whole numbers instead of rounding; t is the number in place of π."""
from math import ceil, floor, pi

PARAMS = {'t': pi}
ANSWER = ('<', '<')
VARIANTS = [{'t': 3.0}]


def solve(t=pi):
    def compare(p, q, r, s):                                # p/q with r/s, q and s made positive
        d = (p * s - r * q) * (1 if q * s > 0 else -1)
        return '=' if d == 0 else '<' if d < 0 else '>'
    a = (floor(t), ceil(t))
    return (compare(*a, floor(-t), ceil(-t)), compare(*a, floor(2 * t), ceil(2 * t)))


def check(t=pi):
    def ratio(x):
        below = max(n for n in range(-50, 51) if n <= x)
        above = min(n for n in range(-50, 51) if n >= x)
        return below / above
    a = ratio(t)
    return tuple('=' if abs(a - v) < 1e-12 else '<' if a < v else '>' for v in (ratio(-t), ratio(2 * t)))

