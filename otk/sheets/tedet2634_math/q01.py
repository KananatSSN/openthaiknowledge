"""ข้อ 1 — Counting on by hundreds.

``check`` looks for the middle of the neighbours; d is the step 100."""
PARAMS = {'d': 100}
ANSWER = 300
VARIANTS = [{'d': 50}]


def solve(d=100):
    return 100 + 2 * d


def check(d=100):
    a, b = 100 + d, 100 + 3 * d
    return next(v for v in range(a, b) if v - a == b - v)

