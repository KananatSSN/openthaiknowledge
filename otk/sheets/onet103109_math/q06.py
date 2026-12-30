"""ข้อ 6 — 6 · 8 · 10/3 = 160.

``check`` adds thin layers; h is the height."""
PARAMS = {'h': 10}
ANSWER = 160
TOL = 0.0001
VARIANTS = [{'h': 12}]


def solve(h=10):
    return 16 * h


def check(h=10):
    n = 2000
    return sum(6 * 8 * ((i + 0.5) / n) ** 2 * h / n for i in range(n))

