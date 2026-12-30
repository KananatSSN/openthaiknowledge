"""ข้อ 29 — A nail is as long as 3 clips.

``check`` lays the nails one by one; n is the 15."""
PARAMS = {'n': 15}
ANSWER = 45
VARIANTS = [{'n': 11}]


def solve(n=15):
    return n * 18 // 6


def check(n=15):
    return next(c for c in range(500) if c * 6 == 18 * n)

