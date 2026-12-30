"""ข้อ 3 — 4.5 : 6 = (h − 1) : h gives h = 4 cm.

``check`` tries the heights; d is the 4.5."""
PARAMS = {'d': 4.5}
ANSWER = 40
VARIANTS = [{'d': 4}]


def solve(d=4.5):
    return 10 * 6 / (6 - d)


def check(d=4.5):
    return next(h for h in range(11, 2000) if abs(d * h - 6 * (h - 10)) < 1e-9)

