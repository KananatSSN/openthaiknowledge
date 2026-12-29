"""ข้อ 47 — Σx = 804 and Σx² = 17000 + 49 − 1 + 9 − 25 = 17032: 425.8 − 20.1² = 21.79.

``check`` works with the deviations from 20."""
PARAMS = {'n': 40}
ANSWER = 21.79
VARIANTS = [{'n': 50}]


def solve(n=40):
    s, q = 20 * n + 4, 425 * n + 32
    return q / n - (s / n) ** 2


def check(n=40):
    d = 25 * n + (7 - 20) ** 2 - (1 - 20) ** 2 + (3 - 20) ** 2 - (5 - 20) ** 2
    return d / n - ((7 - 1 + 3 - 5) / n) ** 2
