"""ข้อ 24 — 1 + 2 + … + 10 = 55.

``check`` adds the rows."""
PARAMS = {'n': 10}
ANSWER = 55
VARIANTS = [{'n': 12}]


def solve(n=10):
    return n * (n + 1) // 2


def check(n=10):
    return sum(range(1, n + 1))
