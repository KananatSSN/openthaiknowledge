"""ข้อ 21 — 2x² + (1 − m)x + 2m + 8 = 0 needs (1 − m)² − 8(2m + 8) = m² − 18m − 63 = (m − 21)(m + 3) > 0: m < −3 or m > 21, giving
27 + 9 = 36 integers in [−30, 30].

The answer is |S|. ``solve`` factors the discriminant; ``check`` tests each m."""

import math

PARAMS = {'N': 30, 'a': 2, 'b': 1, 'c': 2, 'd': -8}
ANSWER = 36
VARIANTS = [{'N': 50}, {'d': 0}, {'a': 1, 'b': 0, 'c': 1, 'd': 1, 'N': 10}]


def solve(N=30, a=2, b=1, c=2, d=-8):
    # ax² + (b − m)x + cm − d = 0: disc = m² − (2b + 4ac)m + b² + 4ad
    B, C = -(2 * b + 4 * a * c), b * b + 4 * a * d
    D = B * B - 4 * C
    if D < 0:
        return 2 * N + 1
    lo, hi = (-B - math.sqrt(D)) / 2, (-B + math.sqrt(D)) / 2
    return sum(1 for m in range(-N, N + 1) if m < lo - 1e-12 or m > hi + 1e-12)


def check(N=30, a=2, b=1, c=2, d=-8):
    return sum(1 for m in range(-N, N + 1) if (b - m) ** 2 - 4 * a * (c * m - d) > 0)
