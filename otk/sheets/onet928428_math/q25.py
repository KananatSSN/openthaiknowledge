"""ข้อ 25 — 24 pupils make 80°, so there are 108 pupils; 3X = 108 − 78 = 30 and 2X = 20.

``check`` tries X; angle is the 80."""
PARAMS = {'angle': 80}
ANSWER = 20
VARIANTS = [{'angle': 90}]


def solve(angle=80):
    return 2 * (24 * 360 // angle - 78) // 3


def check(angle=80):
    return next(2 * x for x in range(1, 200) if 24 * 360 == angle * (78 + 3 * x))

