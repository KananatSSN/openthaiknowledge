"""ข้อ 13 — The level rises by 12: 22/7 · 49 · 12 = 1848.

``check`` takes the difference of the two volumes; top is the 15."""
PARAMS = {'top': 15}
ANSWER = 1848
VARIANTS = [{'top': 10}]


def solve(top=15):
    return 154 * (top - 3)


def check(top=15):
    return round(22 / 7 * 7 ** 2 * top - 22 / 7 * 7 ** 2 * 3, 6)

