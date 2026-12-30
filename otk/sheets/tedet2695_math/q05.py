"""ข้อ 5 — 4.8 m, and 0.8 of that.

``check`` works in centimetres; d is the difference in cm."""
PARAMS = {'d': 160}
ANSWER = 384
VARIANTS = [{'d': 140}]


def solve(d=160):
    return (640 - d) * 8 // 10


def check(d=160):
    return next(x for x in range(1, 640) if 10 * x == 8 * (640 - d))

