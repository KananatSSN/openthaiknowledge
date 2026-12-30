"""ข้อ 3 — The numbers go up by tens.

``check`` counts back from the last number; d is the step 10."""
PARAMS = {'d': 10}
ANSWER = 270
VARIANTS = [{'d': 5}]


def solve(d=10):
    return 220 + 5 * d


def check(d=10):
    last = 220 + 6 * d
    return next(v for v in range(last) if v + d == last)

