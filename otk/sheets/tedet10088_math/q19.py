"""ข้อ 19 — The graphs are 12 apart everywhere: 12 · 8.

``check`` adds thin strips; u is the 18."""
PARAMS = {'u': 18}
ANSWER = 96
VARIANTS = [{'u': 14}]


def solve(u=18):
    return (u - 6) * 8


def check(u=18):
    n = 800
    return round(sum(((x * x - 8 * x + u) - (x * x - 8 * x + 6)) * 8 / n for x in (8 * (k + 0.5) / n for k in range(n))), 6)

