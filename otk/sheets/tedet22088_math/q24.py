"""ข้อ 24 — 47.7n = 858.6, so n = 18.

``check`` tries the number; d is ten times the difference."""
PARAMS = {'d': 8586}
ANSWER = 954
VARIANTS = [{'d': 9540}]


def solve(d=8586):
    return d // 9


def check(d=8586):
    return next(53 * n for n in range(1, 9999) if 530 * n - 53 * n == d)

