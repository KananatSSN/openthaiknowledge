"""ข้อ 5 — 12000 + 1250 + 5 · 220 = 14350.

``check`` goes month by month; n is the 6."""
PARAMS = {'n': 6}
ANSWER = 14350
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 13250 + 220 * (n - 1)


def check(n=6):
    extra = 1250
    for _ in range(n - 1):
        extra += 220
    return 12000 + extra

