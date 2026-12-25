"""ข้อ 25 — a chord through the focus at the angle n° has the length 4/sin² n°, so the sum is 2·Σ sin² n° = 2·45.5 = 91.

``p`` is the 4 of y² = −4x and ``m`` the 90 lines. ``check`` finds where each line meets the curve."""
import math

PARAMS = {'p': 4, 'm': 90}
ANSWER = 91
VARIANTS = [{'p': 8}, {'m': 45}, {'p': 2, 'm': 30}]


def solve(p, m):
    one = math.radians(1)
    squares = m / 2 - math.sin(m * one) * math.cos((m + 1) * one) / (2 * math.sin(one))
    return 8 * squares / p


def check(p, m):
    total = 0
    for n in range(1, m + 1):
        c, s = math.cos(math.radians(n)), math.sin(math.radians(n))
        # (−p/4 + kc, ks) on the curve: s²k² + pck − p²/4 = 0
        d = math.sqrt((p * c) ** 2 + (p * s) ** 2)
        ends = [(-p / 4 + k * c, k * s) for k in ((-p * c + d) / (2 * s * s), (-p * c - d) / (2 * s * s))]
        assert all(abs(y * y + p * x) < 1e-6 * (1 + y * y) for x, y in ends)
        total += 8 / math.dist(*ends)
    return total
