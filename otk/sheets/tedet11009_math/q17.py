"""ข้อ 17 — 2035 = 67 · 30 + 25: 8 + 7 + 8 and 2 more. The answer is the option number.

``check`` walks step by step; d is the 2035."""
PARAMS = {'d': 2035}
ANSWER = 5
VARIANTS = [{'d': 1690}]


def solve(d=2035):
    r = d % 30
    if r <= 8:
        p = (4, 6 - r)
    elif r <= 15:
        p = (4 - (r - 8), -2)
    elif r <= 23:
        p = (-3, -2 + r - 15)
    else:
        p = (-3 + r - 23, 6)
    return ((-3, 1), (4, 3), (2, -2), (0, -2), (-1, 6)).index(p) + 1


def check(d=2035):
    x, y, k = 4, 6, 0
    way = ((0, -1), (-1, 0), (0, 1), (1, 0))
    for _ in range(d):
        x, y = x + way[k][0], y + way[k][1]
        if x in (4, -3) and y in (6, -2):
            k = (k + 1) % 4
    opts = ((-3, 1), (4, 3), (2, -2), (0, -2), (-1, 6))
    return opts.index((x, y)) + 1 if (x, y) in opts else None

