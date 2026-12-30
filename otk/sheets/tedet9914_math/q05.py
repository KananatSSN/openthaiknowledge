"""ข้อ 5 — 3 · (36 − 9) · 7 = 567.

``check`` multiplies the area by the way of its centre; h is the 7."""
PARAMS = {'h': 7}
ANSWER = 567
VARIANTS = [{'h': 5}]


def solve(h=7):
    return 3 * (6 ** 2 - 3 ** 2) * h


def check(h=7):
    return 3 * h * 2 * 3 * (3 + 3 / 2)

