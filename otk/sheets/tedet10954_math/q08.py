"""ข้อ 8 — 2,749 − 2,690.

``check`` counts up from the tales; s is the number of song books."""
PARAMS = {'s': 964}
ANSWER = 59
VARIANTS = [{'s': 980}]


def solve(s=964):
    return s + 1785 - 2690


def check(s=964):
    return next(d for d in range(9999) if 2690 + d - s == 1785)

