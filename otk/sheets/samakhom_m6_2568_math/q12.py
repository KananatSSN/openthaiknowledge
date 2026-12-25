"""ข้อ 12 — a₁ = 2(1 − r) and 2(1 − r)² = 1 + r + r² give r² − 5r + 1 = 0; only r = (5 − √21)/2 converges, a₁ = √21 − 3: 21 − 1 = 20.

``s`` and ``c`` are the sums 2 and 4. ``check`` finds r by bisection, adding the terms."""
import math

PARAMS = {'s': 2, 'c': 4}
ANSWER = 20
VARIANTS = [{'c': 6}, {'s': 3, 'c': 9}, {'s': 1, 'c': 0.5}]


def solve(s, c):
    u, v = s ** 3 - c, 2 * s ** 3 + c                     # ur² − vr + u = 0, and the roots multiply to 1
    r = 2 * u / (v + math.sqrt(v * v - 4 * u * u))
    a = s * (1 - r)
    return (a + 2) * (a + 4)


def check(s, c):
    def cubes(r):
        term, total = s * (1 - r), 0
        for _ in range(3000):
            total += term ** 3
            term *= r
        return total
    lo, hi = -0.99, 0.99                                  # the sum of cubes falls as r grows
    for _ in range(60):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if cubes(r) > c else (lo, r)
    a = s * (1 - lo)
    return (a + 2) * (a + 4)
