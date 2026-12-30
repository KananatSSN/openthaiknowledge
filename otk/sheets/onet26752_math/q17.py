"""ข้อ 17 — Half of the difference 6 · 7 − 2 · 2 is 19.

``check`` takes the corners away from the rectangle around the triangle; y is the 9."""
PARAMS = {'y': 9}
ANSWER = 19
VARIANTS = [{'y': 8}]


def solve(y=9):
    return abs(2 * 2 - (y - 3) * 7) / 2


def check(y=9):
    box = (10 - 3) * (y - 3)
    return box - 2 * (y - 3) / 2 - 5 * (y - 5) / 2 - 7 * 2 / 2

