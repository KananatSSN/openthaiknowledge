"""ข้อ 15 — 65 − 24 = 41.

``check`` tries the numbers; b is the 40."""
PARAMS = {'b': 40}
ANSWER = 24
VARIANTS = [{'b': 33}]


def solve(b=40):
    return 65 - b - 1


def check(b=40):
    return max(v for v in range(66) if 65 - v > b)

