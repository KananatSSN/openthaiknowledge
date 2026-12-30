"""ข้อ 20 — 50 pairs with difference 1, and 500 is left.

``check`` adds both kinds; b is the last number."""
PARAMS = {'b': 600}
ANSWER = 550
VARIANTS = [{'b': 700}]


def solve(b=600):
    return 500 + (b - 500) // 2


def check(b=600):
    return sum(range(500, b + 1, 2)) - sum(range(501, b + 1, 2))

