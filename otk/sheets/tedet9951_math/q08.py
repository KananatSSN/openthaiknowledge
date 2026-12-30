"""ข้อ 8 — 8:24:15.

``check`` adds with carrying; m and s are the minutes and seconds of the way."""
PARAMS = {'m': 28, 's': 45}
ANSWER = 47
VARIANTS = [{'m': 28, 's': 15}]


def solve(m=28, s=45):
    t = 7 * 3600 + 55 * 60 + 30 + 60 * m + s
    return t // 3600 + t // 60 % 60 + t % 60


def check(m=28, s=45):
    h, a, b = 7, 55 + m, 30 + s
    if b >= 60:
        a, b = a + 1, b - 60
    if a >= 60:
        h, a = h + 1, a - 60
    return h + a + b

