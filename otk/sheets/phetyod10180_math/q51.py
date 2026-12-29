"""ข้อ 51 — The variance is (n² − 1)d²/12, here evaluated at n = 4, d = 3.

``check`` computes it from data with a = 2."""
PARAMS = {'n': 4, 'd': 3}
ANSWER = 11.25
VARIANTS = [{'n': 7}]


def solve(n=4, d=3):
    return (n * n - 1) * d * d / 12


def check(n=4, d=3):
    data = [2 + k * d for k in range(n)]
    mean = sum(data) / n
    return sum(x * x for x in data) / n - mean ** 2
