"""ข้อ 1 — 37 · 20.

``check`` pays hour by hour; b is the price of an hour."""
PARAMS = {'b': 37}
ANSWER = 740
VARIANTS = [{'b': 42}]


def solve(b=37):
    return b * 2 * 10


def check(b=37):
    cost = 0
    for _ in range(10):
        cost += b + b
    return cost

