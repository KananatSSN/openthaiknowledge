"""ข้อ 10 — the lines meet at (2, 1). (1 − 2m)²/(1 + m²) = 1 − 2m with m < 0 gives m² + 2m = 0, m = −2: 2x + y − 5 = 0.

The lines are x − 3y + q = 0 and 2x + 5y − 9q = 0, q = 1 as printed. The answer is the slope m. ``check`` finds the point and
scans m."""
import math

PARAMS = {'q': 1}
ANSWER = -2
TOL = 1e-7
VARIANTS = [{'q': 2}, {'q': 3}, {'q': 1.5}]


def solve(q):
    return -q * q - math.sqrt(q ** 4 + q * q - 1)        # q²(1 − 2m) = 1 + m²


def check(q):
    # x = 3y − q in the second line
    y = (9 * q + 2 * q) / 11
    x = 3 * y - q
    g = lambda m: (y - m * x) ** 2 / (1 + m * m) + 2 * m - 1
    ms = [-0.0003 - k / 100 for k in range(3000)]
    roots = []
    for a, b in zip(ms, ms[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            roots.append(a)
    return roots[0] if len(roots) == 1 else None
