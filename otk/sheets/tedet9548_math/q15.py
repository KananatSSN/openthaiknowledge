"""ข้อ 15 — 270° − 202.5°. The answer is the option number.

``check`` counts the minutes since the hands met; o is in tenths of a degree."""
PARAMS = {'o': [660, 665, 670, 675, 680]}
ANSWER = 4
VARIANTS = [{'o': [665, 670, 675, 680, 660]}]


def solve(o=[660, 665, 670, 675, 680]):
    return o.index(abs(6 * 45 * 10 - (300 * 6 + 5 * 45))) + 1


def check(o=[660, 665, 670, 675, 680]):
    gap = 1800
    for _ in range(45):
        gap -= 55
    return next(k for k, x in enumerate(o, 1) if x == abs(gap))

