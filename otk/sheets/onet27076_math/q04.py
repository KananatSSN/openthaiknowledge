"""ข้อ 4 — The axis lies in the middle of the two points: (2 + 12)/2 = 7.

``check`` lets the axis move until both heights agree; x is the 12."""
PARAMS = {'x': 12}
ANSWER = 7
VARIANTS = [{'x': 16}]


def solve(x=12):
    return (2 + x) / 2


def check(x=12):
    return next(h / 2 for h in range(100) if -(2 - h / 2) ** 2 == -(x - h / 2) ** 2)

