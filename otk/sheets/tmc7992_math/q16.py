"""ข้อ 16 — (T − M + C)/2 = 90° − M, so the value is 2ct cos M = t² − m² + c² (options B and E are the same expression).

``check`` compares the options over several triangles; at is the angle subtracted."""
from math import acos, sin

PARAMS = {'at': 'M'}
ANSWER = 't² − m² + c²'
VARIANTS = [{'at': 'C'}]


def solve(at='M'):
    # at = C with 2mt in front: t² + m² − c²
    return 't² − m² + c²' if at == 'M' else 't² + m² − c²'


def check(at='M'):
    names = None
    for t, m, c in ((4, 5, 6), (7, 3, 5), (2, 6, 5)):
        T, M, C = (acos((q * q + r * r - p * p) / (2 * q * r)) for p, q, r in ((t, m, c), (m, c, t), (c, t, m)))
        v = 2 * c * t * sin((T - M + C) / 2) if at == 'M' else 2 * m * t * sin((T + M - C) / 2)
        options = {'t² + m² − c²': t * t + m * m - c * c, 't² − m² + c²': t * t - m * m + c * c,
                   'm² − c² − t²': m * m - c * c - t * t, 'c² − m² − t²': c * c - m * m - t * t}
        good = {n for n, w in options.items() if abs(w - v) < 1e-9}
        names = good if names is None else names & good
    return ', '.join(sorted(names))
