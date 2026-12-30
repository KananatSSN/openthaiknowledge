"""ข้อ 13 — 224 krathongs, 7,840 baht.

``check`` shares the krathongs first; m is the 80 more."""
PARAMS = {'m': 80}
ANSWER = 980
VARIANTS = [{'m': 72}]


def solve(m=80):
    return (9 * 16 + m) * 35 // 8


def check(m=80):
    each = (sum([16] * 9) + m) // 8
    return sum([35] * each)

