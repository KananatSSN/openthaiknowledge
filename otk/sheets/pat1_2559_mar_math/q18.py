"""ข้อ 18 — f(x) = x + 1, so g(x) = f(3x² − 4) = 3x² − 3. A = [−3, ∞), B = [−2, ∞) and A − B = [−3, −2).

f(x) = x + s and (f⁻¹ ∘ g)(x) = kx f(x) − kx − m. The answer is the two ends. ``check`` finds the least values by search."""
from fractions import Fraction

PARAMS = {'s': 1, 'k': 3, 'm': 4}
ANSWER = (-3, -2)
TOL = 1e-7
VARIANTS = [{'m': 1}, {'s': 3, 'k': 2}, {'s': 2, 'k': 1, 'm': -5}]


def solve(s, k, m):
    low = -m - Fraction(k * (s - 1) ** 2, 4) + s         # kx² + k(s − 1)x − m, then + s
    return low, low + s


def check(s, k, m):
    f = lambda x: x + s
    g = lambda x: f(k * x * f(x) - k * x - m)

    def least(h):
        lo, hi = -100.0, 100.0
        for _ in range(200):
            p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, q) if h(p) < h(q) else (p, hi)
        return h((lo + hi) / 2)
    return least(lambda x: g(f(x))), least(lambda x: f(g(x)))
