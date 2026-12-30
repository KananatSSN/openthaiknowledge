"""ข้อ 9 — 488 + 70 + 70.

``check`` tries the codes; y is yesterday's code."""
PARAMS = {'y': 488}
ANSWER = 628
VARIANTS = [{'y': 319}]


def solve(y=488):
    return y + 2 * 70


def check(y=488):
    return next(t for t in range(100, 1000) if t - 70 - 70 == y)

