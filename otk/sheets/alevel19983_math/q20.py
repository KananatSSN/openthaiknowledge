"""ข้อ 20 — 9(x + 1)² − 16(y − 5)² = −144, a hyperbola opening up and down with vertices (−1, 2) and (−1, 8).

``const`` is the 247 of the paper. ``check`` meets the curve with its two axes."""
import math

PARAMS = {'const': 247}
ANSWER = ((-1, 2), (-1, 8))
VARIANTS = [{'const': 535}, {'const': 375}, {'const': 327}]


def solve(const=247):
    k = const + 9 - 400
    if k < 0:
        b = math.sqrt(-k) / 4
        return ((-1, 5 - b), (-1, 5 + b))
    a = math.sqrt(k) / 3
    return ((-1 - a, 5), (-1 + a, 5))


def check(const=247):
    def roots(a, b, c):
        d = b * b - 4 * a * c
        return sorted((-b + s * math.sqrt(d)) / (2 * a) for s in (1, -1)) if d > 0 else []
    on_x = [(-1, y) for y in roots(-16, 160, 9 - 18 - const)]
    on_y = [(x, 5) for x in roots(9, 18, -400 + 800 - const)]
    return tuple(on_x or on_y)
