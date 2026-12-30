"""ข้อ 3 — 211 + 182.

``check`` takes both ages from 440; m is the age 38."""
PARAMS = {'m': 38}
ANSWER = 393
VARIANTS = [{'m': 41}]


def solve(m=38):
    return (220 - 9) + (220 - m)


def check(m=38):
    return 2 * 220 - (9 + m)

