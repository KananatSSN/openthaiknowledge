"""ข้อ 47 — 10 is the mean of (x − 50)², which is s² + (51 − 50)²: s² = 9.

``check`` builds 15 marks with the right mean and widens them until the mean of (x − 50)² is 10."""
PARAMS = {'m': 51}
ANSWER = 9
VARIANTS = [{'m': 52}]


def solve(m=51):
    return 10 - (m - 50) ** 2


def check(m=51):
    def marks(d):
        return [m] + [m - d] * 7 + [m + d] * 7
    lo, hi = 0.0, 20.0
    for _ in range(100):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if sum((x - 50) ** 2 for x in marks(d)) / 15 < 10 else (lo, d)
    return sum((x - m) ** 2 for x in marks(lo)) / 15
