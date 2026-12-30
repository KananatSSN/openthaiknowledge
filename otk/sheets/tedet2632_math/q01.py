"""ข้อ 1 — Steps of five.

``check`` looks for the middle of the neighbours; d is the step 5."""
PARAMS = {'d': 5}
ANSWER = 50
VARIANTS = [{'d': 3}]


def solve(d=5):
    return 35 + 3 * d


def check(d=5):
    a, b = 35 + 2 * d, 35 + 4 * d
    return next(v for v in range(a, b) if v - a == b - v)

