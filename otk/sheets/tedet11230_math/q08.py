"""ข้อ 8 — 20 + 6 · 30.

``check`` goes down kilometre by kilometre; d is the depth 6."""
PARAMS = {'d': 6}
ANSWER = 200
VARIANTS = [{'d': 9}]


def solve(d=6):
    return 20 + 30 * d


def check(d=6):
    t = 20
    for _ in range(d):
        t += 30
    return t

