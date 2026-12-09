"""ข้อ 8 (digest 22) — y = x² − 6x + 5 and y = −k(x² − 6x + 5) (k = 2: −2x² + 12x − 10) meet at x = 1, 5; the area is
(1 + k)∫₁⁵(−(x² − 6x + 5))dx = (1 + k)·32/3 = 32.

The answer is the area. ``check`` finds the crossings by bisection and integrates |difference| by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 2.0}
ANSWER = 32.0
VARIANTS = [{"k": 1.0}, {"k": 0.5}, {"k": 5.0}]
TOL = 1e-9
NOTE = "The graph the item also asks for is not recorded."


def solve(k=2.0):
    return (1 + k) * 32 / 3


def check(k=2.0):
    def gap(x):
        return -k * (x * x - 6 * x + 5) - (x * x - 6 * x + 5)

    def root(lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if (gap(mid) > 0) == (gap(lo) > 0) else (lo, mid)
        return (lo + hi) / 2

    return gauss(gap, root(-10.0, 3.0), root(3.0, 20.0))
