"""ข้อ 30 — 13 weeks of 6 hours; the last Monday has none.

``check`` walks through the days; h lists the hours from Monday to Sunday."""
PARAMS = {'h': (0, 2, 2, 1, 1, 0, 0)}
ANSWER = 78
VARIANTS = [{'h': (1, 2, 1, 1, 1, 0, 0)}]


def solve(h=(0, 2, 2, 1, 1, 0, 0)):
    days = 30 + 31 + 31
    return days // 7 * sum(h) + sum(h[:days % 7])


def check(h=(0, 2, 2, 1, 1, 0, 0)):
    total, w = 0, 0
    for month in (30, 31, 31):
        for _ in range(month):
            total += h[w]
            w = (w + 1) % 7
    return total
