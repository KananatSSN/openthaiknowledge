"""ข้อ 36 — x̄ + s = 70 with s = 0.3x̄: x̄ = 70/1.3 ≈ 53.8, and 0.3 × 53.8 = 16.14.

``check`` closes in on the mean."""
PARAMS = {'cv': 30}
ANSWER = 53.8
VARIANTS = [{'cv': 40}]


def solve(cv=30):
    return round(70 / (1 + cv / 100), 1)


def check(cv=30):
    lo, hi = 0.0, 70.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (70 - m) / (cv / 100 * m) > 1 else (lo, m)
    return round(lo, 1)
