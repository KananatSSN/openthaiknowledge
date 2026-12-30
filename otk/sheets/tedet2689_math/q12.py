"""ข้อ 12 — 24 parts have 23 points between them.

``check`` places the stations; d is the distance in millions of kilometres."""
PARAMS = {'d': 1200}
ANSWER = 23
VARIANTS = [{'d': 1500}]


def solve(d=1200):
    return d // 50 - 1


def check(d=1200):
    return len(range(50, d, 50))

