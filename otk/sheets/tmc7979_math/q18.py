"""ข้อ 18 — 361 = 1 + 36 + 324 = 36 + 36 + 289 = 36 + 100 + 225, so the edges can be 1, 6, 10, 15, 17, 18; of the options only 10.

``check`` tests each option with two more edges; d is the diagonal."""
from math import isqrt

PARAMS = {'d': 19}
ANSWER = (10,)
VARIANTS = [{'d': 21}]


def solve(d=19):
    edges = set()
    for a in range(1, d):
        for b in range(a, d):
            c = isqrt(max(0, d * d - a * a - b * b))
            if c >= b and a * a + b * b + c * c == d * d:
                edges |= {a, b, c}
    return tuple(k for k in (12, 11, 10, 9, 8) if k in edges)


def check(d=19):
    squares = {k * k for k in range(1, d)}
    return tuple(k for k in (12, 11, 10, 9, 8) if any(d * d - k * k - s in squares for s in squares))

