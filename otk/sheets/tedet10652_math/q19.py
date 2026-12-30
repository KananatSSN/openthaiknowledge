"""ข้อ 19 — 12:56 and 11:19.

``check`` compares sunrise and sunset; m is the minute of the first sunrise."""
PARAMS = {'m': 51}
ANSWER = 97
VARIANTS = [{'m': 41}]


def solve(m=51):
    return (18 * 60 + 47 - 5 * 60 - m) - (17 * 60 + 56 - 6 * 60 - 37)


def check(m=51):
    earlier = 6 * 60 + 37 - (5 * 60 + m)
    later = 18 * 60 + 47 - (17 * 60 + 56)
    return earlier + later

