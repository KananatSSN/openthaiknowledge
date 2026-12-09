"""ข้อ 8 — A² + (5A + 5)² = (6A − 5)² gives 10A² − 110A = 0, so A = 11 (A = 0 is not an age).

The answer is A. ``check`` searches whole ages."""

from fractions import Fraction

PARAMS = {'g': (5, 5), 'p': (6, -5)}
ANSWER = 11
VARIANTS = [{'g': (2, 2), 'p': (3, -2)}, {'g': (4, 4), 'p': (5, -4)}, {'g': (3, 3), 'p': (4, -3)}]


def solve(g=(5, 5), p=(6, -5)):
    a = 1 + g[0] ** 2 - p[0] ** 2
    b = 2 * g[0] * g[1] - 2 * p[0] * p[1]
    c = g[1] ** 2 - p[1] ** 2
    import math
    if a == 0:
        roots = [Fraction(-c, b)]
    else:
        d = b * b - 4 * a * c
        if d < 0:
            return None
        roots = [(-b + s * math.sqrt(d)) / (2 * a) for s in (1, -1)]
    pos = sorted({round(r, 9) for r in roots if r > 1e-12})
    if len(pos) != 1:
        return None
    v = pos[0]
    return int(v) if v == int(v) else float(v)


def check(g=(5, 5), p=(6, -5)):
    hits = [A for A in range(1, 500) if A * A + (g[0] * A + g[1]) ** 2 == (p[0] * A + p[1]) ** 2]
    return hits[0] if len(hits) == 1 else None
