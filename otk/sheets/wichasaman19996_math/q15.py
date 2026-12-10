"""ข้อ 15 — sin A = a/c and sin B = b/c, so ca = 3 and cb = 3√3; c² = a² + b² = 36/c² gives c² = 6, and
the area ab/2 = 9√3/(2c²) = 3√3/4.

The answer is the area when c² sin A = p and c² sin B = q. ``solve`` uses area = pq/(2√(p² + q²));
``check`` bisects on c until a² + b² = c²."""

import math

PARAMS = {'p': 3, 'q': 3 * math.sqrt(3)}
ANSWER = 3 * math.sqrt(3) / 4
VARIANTS = [{'q': 4}, {'p': 5, 'q': 12}, {'p': 1, 'q': 1}]


def solve(p=3, q=3 * math.sqrt(3)):
    return p * q / (2 * math.sqrt(p * p + q * q))


def check(p=3, q=3 * math.sqrt(3)):
    gap = lambda c: (p / c) ** 2 + (q / c) ** 2 - c * c       # falls as c grows
    lo, hi = 1e-6, 1e6
    for _ in range(300):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(mid) > 0 else (lo, mid)
    c = lo
    return (p / c) * (q / c) / 2
