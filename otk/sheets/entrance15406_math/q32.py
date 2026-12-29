"""ข้อ 32 — 2x = 6: the point is (3, 10), with the sum 13.

``check`` looks for the tangent of slope 6 by a double root."""
PARAMS = {'m': 6}
ANSWER = 13
VARIANTS = [{'m': 4}]


def solve(m=6):
    x = m / 2
    return x + x * x + 1


def check(m=6):
    # x² + 1 = mx + k has one root when m² = 4(1 − k)
    k = 1 - m * m / 4
    r = [x / 4 for x in range(-80, 81) if (x / 4) ** 2 + 1 == m * x / 4 + k]
    return r[0] + m * r[0] + k if len(r) == 1 else None
