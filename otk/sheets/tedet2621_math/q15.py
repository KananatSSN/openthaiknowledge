"""ข้อ 15 — 5 + 10 + 10 + 5.

``check`` tests all numbers; b is the 685."""
PARAMS = {'b': 685}
ANSWER = 30
VARIANTS = [{'b': 604}]


def solve(b=685):
    return 5 + sum(max(0, min(10, b - (100 * h + 80))) for h in range(4, 10))


def check(b=685):
    return sum(v // 10 % 10 == 8 for v in range(385, b))

