"""ข้อ 7 — Half an hour takes the long hand to the 6.

``check`` turns the hand minute by minute; m is the 30 minutes."""
PARAMS = {'m': 30}
ANSWER = 6
VARIANTS = [{'m': 45}]


def solve(m=30):
    return m // 5


def check(m=30):
    degrees = 0
    for _ in range(m):
        degrees += 6
    return next(h for h in range(1, 13) if 30 * h == degrees)

