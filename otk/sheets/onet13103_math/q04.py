"""ข้อ 4 — 300/0.15 = 2000.

``check`` tries the prices; d is the 300."""
PARAMS = {'d': 300}
ANSWER = 2000
VARIANTS = [{'d': 450}]


def solve(d=300):
    return d * 100 // 15


def check(d=300):
    return next(p for p in range(0, 100000, 20) if p * 15 == 100 * d)

