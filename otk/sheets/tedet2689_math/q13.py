"""ข้อ 13 — 360 − 90 − 127 − 60.

``check`` walks round the figure by its outer angles; a is the 127°."""
PARAMS = {'a': 127}
ANSWER = 83
VARIANTS = [{'a': 117}]


def solve(a=127):
    return 360 - 90 - a - (180 - 120)


def check(a=127):
    outer = 90 + 120 + (180 - a)
    return 180 - (360 - outer)

