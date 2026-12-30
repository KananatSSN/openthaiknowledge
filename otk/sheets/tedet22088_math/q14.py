"""ข้อ 14 — 3.14 · (20² − 10²).

``check`` takes the ring; d is the shorter side of the large rectangle."""
PARAMS = {'d': 40}
ANSWER = 942
VARIANTS = [{'d': 60}]


def solve(d=40):
    return 314 * ((min(d, 60) // 2) ** 2 - 10 ** 2) // 100


def check(d=40):
    big, small = min(d, 60) / 2, 20 / 2
    return round(3.14 * (big + small) * (big - small), 6)

