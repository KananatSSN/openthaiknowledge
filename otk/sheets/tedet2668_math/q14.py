"""ข้อ 14 — 1,300 m for one section.

``check`` shares metre by month; d is the whole length in kilometres and metres."""
PARAMS = {'d': (15, 600)}
ANSWER = 260
VARIANTS = [{'d': (18, 0)}]


def solve(d=(15, 600)):
    return (1000 * d[0] + d[1]) // 12 // 5


def check(d=(15, 600)):
    months = 12 * 5
    return next(v for v in range(1, 1000) if v * months == d[0] * 1000 + d[1])

