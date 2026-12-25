"""ข้อ 40 — the limit is 2d² = 4, d = √2, and √(8d/2) = √(4√2) = ⁴√32 ≈ 2.378. d = −√2 would leave no real root.

``lim`` is the 4. ``check`` finds d > 0 from the quotient at a very large n."""
import math

PARAMS = {'lim': 4}
ANSWER = 32 ** 0.25
TOL = 1e-6
VARIANTS = [{'lim': 2}, {'lim': 8}, {'lim': 18}]


def solve(lim):
    return math.sqrt(4 * math.sqrt(lim / 2))


def check(lim):
    n, first = 10 ** 9, 3

    def quotient(d):
        a = first + (n - 1) * d
        return d * (2 * a + d) / n                        # (a + d)² − a²
    lo, hi = 0.0, 100.0
    for _ in range(200):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if quotient(d) < lim else (lo, d)
    return math.sqrt(((first + 16 * lo) - (first + 8 * lo)) / 2)
