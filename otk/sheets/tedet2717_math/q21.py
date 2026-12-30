"""ข้อ 21 — 14 parts are 182, so a part is 13, and 8 parts differ.

``check`` tries the pairs; s is the sum."""
PARAMS = {'s': 182}
ANSWER = 104
VARIANTS = [{'s': 140}]


def solve(s=182):
    return s // 14 * 8


def check(s=182):
    return next(a - (s - a) for a in range(1, s) if 3 * a == 11 * (s - a))

