"""ข้อ 6 — Nine matches.

``check`` tries the length; s is the whole length."""
PARAMS = {'s': 126}
ANSWER = 14
VARIANTS = [{'s': 135}]


def solve(s=126):
    return s // (3 * 3)


def check(s=126):
    return next(n for n in range(1, 99) if sum([n] * 9) == s)

