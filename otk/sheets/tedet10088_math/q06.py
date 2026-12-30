"""ข้อ 6 — A cylinder without a cone: 36 − 12.

``check`` adds thin rings; h is the 4."""
PARAMS = {'h': 4}
ANSWER = 24
VARIANTS = [{'h': 5}]


def solve(h=4):
    return 9 * h - 3 * h


def check(h=4):
    n = 30000
    return round(sum((9 - (3 * (k + 0.5) / n) ** 2) * h / n for k in range(n)), 5)

