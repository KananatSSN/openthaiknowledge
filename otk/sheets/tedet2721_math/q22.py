"""ข้อ 22 — 28 + 36 + 42.

``check`` finds the missing numbers first; p is the number for fried pork."""
PARAMS = {'p': 126}
ANSWER = 106
VARIANTS = [{'p': 135}]


def solve(p=126):
    return p * 100 // 450 + (p - 90) + (450 - p - 90 - 45) * 100 // 450


def check(p=126):
    basil = 450 - p - 90 - 81 - 450 // 10
    most = max(p, 90, basil, 81)
    return round(most / 4.5 + (p - 90) + (basil + 81) / 4.5, 6)

