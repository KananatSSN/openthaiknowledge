"""ข้อ 19 — 88 plants, 20 animals.

``check`` tries the numbers; d is the 68."""
PARAMS = {'d': 68}
ANSWER = 8
VARIANTS = [{'d': 61}]


def solve(d=68):
    return 11 + 77 - d - 12


def check(d=68):
    return next(v for v in range(100) if 12 + v + d == 11 + 77)

