"""ข้อ 8 — The 1725 are 5 times the first amount: 345.

``check`` tries the amounts; g is the 1725."""
PARAMS = {'g': 1725}
ANSWER = 345
VARIANTS = [{'g': 1400}]


def solve(g=1725):
    return g // 5


def check(g=1725):
    return next(m for m in range(1, 5000) if m + g == 6 * m)

