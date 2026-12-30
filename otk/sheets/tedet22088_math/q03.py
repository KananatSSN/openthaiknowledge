"""ข้อ 3 — The length is 36 cm.

``check`` tries the length; w is the width."""
PARAMS = {'w': 16}
ANSWER = 576
VARIANTS = [{'w': 12}]


def solve(w=16):
    return w * (w * 9 // 4)


def check(w=16):
    return next(w * x for x in range(1, 999) if 4 * x == 9 * w)

