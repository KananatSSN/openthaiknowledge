"""ข้อ 20 — The top 18% are 27 students: 8 + 12 and 7 of the 18 in 90–99, so 99.5 − 7/18 · 10 = 95.61.

The printed key is blank. ``check`` counts 82% from the bottom."""
PARAMS = {'pct': 18}
ANSWER = 95.61
VARIANTS = [{'pct': 20}]
COUNTS = (1, 4, 10, 22, 45, 30, 18, 12, 8)


def solve(pct=18):
    need, upper = 150 * pct / 100, 119.5
    for f in reversed(COUNTS):
        if need <= f:
            return round(upper - 10 * need / f, 2)
        need, upper = need - f, upper - 10


def check(pct=18):
    need, lower = 150 * (100 - pct) / 100, 29.5
    for f in COUNTS:
        if need <= f:
            return round(lower + 10 * need / f, 2)
        need, lower = need - f, lower + 10
