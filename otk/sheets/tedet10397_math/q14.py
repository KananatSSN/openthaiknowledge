"""ข้อ 14 — 1:19:45.

``check`` goes back from the finish; s is the second of the finish."""
PARAMS = {'s': 17}
ANSWER = 65
VARIANTS = [{'s': 20}]


def solve(s=17):
    t = (11 * 3600 + 55 * 60 + s) - (8 * 3600 + 25 * 60) - (43 * 60 + 38) - (3600 + 26 * 60 + 54)
    return t // 3600 + t // 60 % 60 + t % 60


def check(s=17):
    h, m, x = 11, 55, s
    for a, b, c in ((1, 26, 54), (0, 43, 38), (8, 25, 0)):
        h, m, x = h - a, m - b, x - c
        if x < 0:
            m, x = m - 1, x + 60
        if m < 0:
            h, m = h - 1, m + 60
    return h + m + x

