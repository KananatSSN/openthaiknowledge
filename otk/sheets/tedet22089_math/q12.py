"""ข้อ 12 — 5 + 6 + … + 16.

``check`` pairs the days; n is the number of days."""
PARAMS = {'n': 12}
ANSWER = 126
VARIANTS = [{'n': 10}]


def solve(n=12):
    return sum(range(5, 5 + n))


def check(n=12):
    return n * (5 + 5 + n - 1) // 2

