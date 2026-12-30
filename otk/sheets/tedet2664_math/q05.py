"""ข้อ 5 — 350 + 162.

``check`` tries the numbers; s is the 162."""
PARAMS = {'s': 162}
ANSWER = 512
VARIANTS = [{'s': 185}]


def solve(s=162):
    return 350 + s


def check(s=162):
    return next(v for v in range(1000) if v - s == 350)

