"""ข้อ 4 — 45/0.3 = 150.

``check`` tries the distances; d is the 45."""
PARAMS = {'d': 45}
ANSWER = 150
VARIANTS = [{'d': 60}]


def solve(d=45):
    return d * 10 // 3


def check(d=45):
    return next(k for k in range(1, 5000) if 30 * k == 100 * d)

