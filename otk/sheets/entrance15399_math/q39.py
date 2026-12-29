"""ข้อ 39 — 0.5 + 0.7 − 0.3 = 0.9 of 200.

``check`` marks the families one by one."""
PARAMS = {'both': 0.3}
ANSWER = 180
VARIANTS = [{'both': 0.4}]


def solve(both=0.3):
    return round(200 * (1.2 - both), 9)


def check(both=0.3):
    b = round(200 * both)
    longan = set(range(100))
    lychee = set(range(100 - b, 240 - b))       # 140 families, b of them shared
    return len(longan | lychee) if len(longan & lychee) == b and max(lychee) < 200 else None
