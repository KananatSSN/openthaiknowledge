"""ข้อ 17 — 180 is 3/8 of 480, half of the school.

``check`` tries the size of the school; f is the number who like football."""
PARAMS = {'f': 180}
ANSWER = 960
VARIANTS = [{'f': 150}]


def solve(f=180):
    return f * 8 // 3 * 2


def check(f=180):
    return next(n for n in range(16, 9999, 16) if n // 2 // 8 * 3 == f)

