"""ข้อ 56 — 11,500/2.

``check`` finds the amount that costs 11,500 at doubled prices."""
PARAMS = {'up': 15, 'index': 200}
ANSWER = 5750
VARIANTS = [{'up': 20}, {'index': 125}]


def solve(up=15, index=200):
    return 10000 * (100 + up) / index


def check(up=15, index=200):
    pay = 10000 + 10000 * up // 100
    return next(r for r in range(1, 20000) if r * index == pay * 100)
