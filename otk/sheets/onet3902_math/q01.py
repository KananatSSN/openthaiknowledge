"""ข้อ 1 — 104247 + 134784 = 239031.

``check`` adds thirteen times; b is the 243678."""
PARAMS = {'b': 243678}
ANSWER = 239031
VARIANTS = [{'b': 233678}]


def solve(b=243678):
    return 8019 * 13 + 378462 - b


def check(b=243678):
    s = 378462 - b
    for _ in range(13):
        s += 8019
    return s

