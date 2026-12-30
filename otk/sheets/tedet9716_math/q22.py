"""ข้อ 22 — p(500 − 10p) is largest for p = 25.

``check`` goes through the days; n is the 400."""
PARAMS = {'n': 400}
ANSWER = 25
VARIANTS = [{'n': 500}]


def solve(n=400):
    return (n + 100) / 20


def check(n=400):
    return max(range(n // 10), key=lambda d: (10 + d) * (n - 10 * d)) + 10

