"""ข้อ 14 — 3 · 3 · 1.

``check`` tries the numbers; d is the 3."""
PARAMS = {'d': 3}
ANSWER = 9
VARIANTS = [{'d': 4}]


def solve(d=3):
    return d * d


def check(d=3):
    return next(s for s in range(1, 200) if s % d == 0 and s // d % d == 0 and s // d // d == 1)

