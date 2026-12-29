"""ข้อ 17 — 20(500 + 2450) = 59,000.

``check`` adds the months."""
PARAMS = {'n': 40}
ANSWER = 59000
VARIANTS = [{'n': 30}]


def solve(n=40):
    return n * (2 * 500 + (n - 1) * 50) // 2


def check(n=40):
    return sum(500 + 50 * k for k in range(n))
