"""ข้อ 4 — 3 · 30² · 200 cm³.

``check`` works in decimetres with half the circumference; h is the height 2 m."""
PARAMS = {'h': 2}
ANSWER = 540
VARIANTS = [{'h': 3}]


def solve(h=2):
    return 3 * 30 ** 2 * 100 * h // 1000


def check(h=2):
    around = 2 * 3 * 3                          # dm
    return around * 3 / 2 * (10 * h)

