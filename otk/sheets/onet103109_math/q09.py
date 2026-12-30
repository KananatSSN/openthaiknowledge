"""ข้อ 9 — 22/7 · 3.5² · 12/3 = 154.

``check`` adds thin layers; h is the height."""
PARAMS = {'h': 12}
ANSWER = 154
TOL = 0.0001
VARIANTS = [{'h': 18}]


def solve(h=12):
    return 77 * h / 6


def check(h=12):
    n = 2000
    return sum(22 / 7 * (3.5 * (i + 0.5) / n) ** 2 * h / n for i in range(n))

