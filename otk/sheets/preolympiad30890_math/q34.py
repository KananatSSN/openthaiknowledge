"""ข้อ 34 — x ≥ (k + 35)/3 must be x ≥ −5, so k = −50, which lies in (−∞, −25].

The solution is x ≥ ``edge``; the answer is k. ``check`` finds the k with equality at the edge."""

PARAMS = {'edge': -5}
ANSWER = -50
VARIANTS = [{'edge': 2}, {'edge': 10}, {'edge': 0}]


def solve(edge=-5):
    return 3 * edge - 35


def check(edge=-5):
    def holds(x, k):
        return 4 * x + k <= 7 * (x - 5)

    return next(k for k in range(-300, 301) if holds(edge, k) and not holds(edge - 0.01, k))
