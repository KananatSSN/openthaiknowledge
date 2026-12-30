"""ข้อ 3 — The angle opposite 5 cm is 180° − 25° − 105°.

``check`` tries the angle; b is the 105."""
PARAMS = {'b': 105}
ANSWER = 50
VARIANTS = [{'b': 95}]


def solve(b=105):
    return 180 - 25 - b


def check(b=105):
    return next(x for x in range(1, 180) if x + 25 + b == 180)

