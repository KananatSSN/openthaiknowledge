"""ข้อ 3 — 110 ≤ 4w + 30 ≤ 150 gives 20 ≤ w ≤ 30.

``check`` scans the widths in centimetres; m is the 15."""
PARAMS = {'m': 15}
ANSWER = 50
VARIANTS = [{'m': 11}]


def solve(m=15):
    return (110 - 2 * m) / 4 + (150 - 2 * m) / 4


def check(m=15):
    ok = [w for w in range(1, 8000) if 11000 <= 2 * (w + w + 100 * m) <= 15000]
    return (ok[0] + ok[-1]) / 100

