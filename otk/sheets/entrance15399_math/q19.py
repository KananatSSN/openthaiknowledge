"""ข้อ 19 — 1² + 3² + … + 35² = 18·(4·18² − 1)/3 = 7770.

``check`` adds the squares."""
PARAMS = {'n': 18}
ANSWER = 7770
VARIANTS = [{'n': 10}]


def solve(n=18):
    return n * (4 * n * n - 1) // 3


def check(n=18):
    return sum((2 * k - 1) ** 2 for k in range(1, n + 1))
