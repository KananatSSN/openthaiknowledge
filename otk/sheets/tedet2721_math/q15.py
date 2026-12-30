"""ข้อ 15 — Wednesday and Friday have 117 minutes.

``check`` tries Friday; t is Thursday."""
PARAMS = {'t': 68}
ANSWER = 78
VARIANTS = [{'t': 65}]


def solve(t=68):
    return (300 - 40 - 75 - t) * 2 // 3


def check(t=68):
    return next(f for f in range(2, 300, 2) if 40 + 75 + f // 2 + t + f == 5 * 60)

