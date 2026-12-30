"""ข้อ 7 — 6,894 to 6,899.

``check`` reads the digits; m is the number to beat."""
PARAMS = {'m': 6893}
ANSWER = 6
VARIANTS = [{'m': 6871}]


def solve(m=6893):
    return 6899 - m


def check(m=6893):
    return sum(str(x)[:2] == '68' and x > m for x in range(1000, 10000))

