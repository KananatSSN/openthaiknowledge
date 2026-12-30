"""ข้อ 2 — 10 + 0.2 · 10.

``check`` works in tenths of a metre; h is the height."""
PARAMS = {'h': 10}
ANSWER = 12
VARIANTS = [{'h': 15}]


def solve(h=10):
    return h + h * 2 // 10


def check(h=10):
    tenths = sum(12 for _ in range(h))
    return tenths // 10

