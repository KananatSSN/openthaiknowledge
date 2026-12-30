"""ข้อ 20 — 7 packs and one more.

``check`` tries the numbers of packs; m is the 360 baht."""
PARAMS = {'m': 360}
ANSWER = 43
VARIANTS = [{'m': 290}]


def solve(m=360):
    return m // 50 * 6 + m % 50 // 10


def check(m=360):
    return max(6 * p + (m - 50 * p) // 10 for p in range(m // 50 + 1))

