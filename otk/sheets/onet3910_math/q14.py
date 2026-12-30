"""ข้อ 14 — Part 1 gives the height 4, so the width is 8: 32 − 6 − 12 = 14.

``check`` uses the trapezium of part 3; p is the 24."""
PARAMS = {'p': 24}
ANSWER = 14
VARIANTS = [{'p': 28}]


def solve(p=24):
    h = 2 * 6 / 3
    w = p / 2 - h
    return w * h - 6 - 3 * h


def check(p=24):
    h = next(k for k in range(1, 50) if 3 * k == 12)
    w = p // 2 - h
    top, bottom = w - 6, w - 3
    return (top + bottom) * h / 2

