"""ข้อ 29 — The area under y = k − x² is (4/3)k√k = 36, so k = 9 and f(−1) + f(1) = 2k − 2 = 16.

``check`` bisects k on a midpoint-rule area."""

PARAMS = {'area': 36}
ANSWER = 16
VARIANTS = [{'area': 288}, {'area': 10}, {'area': 100}]
TOL = 1e-5


def solve(area=36):
    k = (3 * area / 4) ** (2 / 3)
    return 2 * (k - 1)


def check(area=36):
    def under(k, n=2000):
        r = k ** 0.5
        h = 2 * r / n
        return h * sum(k - (-r + (i + 0.5) * h) ** 2 for i in range(n))

    lo, hi = 0.0, 200.0
    for _ in range(45):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if under(k) < area else (lo, k)
    return 2 * lo - 2
