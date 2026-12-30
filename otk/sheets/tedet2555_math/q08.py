"""ข้อ 8 — 15 + 0.5(n − 1) = 24.

``check`` climbs step by step; h is the 24 cm."""
PARAMS = {'h': 24}
ANSWER = 19
VARIANTS = [{'h': 30}]


def solve(h=24):
    return 2 * (h - 15) + 1


def check(h=24):
    n, height = 1, 15.0
    while height < h:
        n += 1
        height += 0.5
    return n if height == h else None

