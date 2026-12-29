"""ข้อ 40 — s = 3, so 123 is z = 1, between the median and z = 1.5, which is P₆₀.

``check`` builds a class of 100 that fits and compares the places."""
PARAMS = {'h': 123}
ANSWER = '3'
VARIANTS = [{'h': 120}]


def solve(h=123):
    return '3' if 0 < (h - 120) / 3 <= 1.5 else 'ไม่มี'


def check(h=123):
    s = 120 * 2.5 / 100
    top = 120 + 1.5 * s                         # 40 of the 100 are at or above this
    # P₅₀ = 120 and P₆₀ is at most the 61st height, so P₇₅ is among the 40
    p50, least_p75 = 120, top
    return '3' if p50 < h <= least_p75 else 'ไม่มี'
