"""ข้อ 8 — 960 − 24 − 36.

``check`` counts the cubic centimetres; h is the height 8."""
PARAMS = {'h': 8}
ANSWER = 900
VARIANTS = [{'h': 7}]


def solve(h=8):
    return 10 * 12 * h - 4 * 3 * 2 - 3 * 6 * 2


def check(h=8):
    big = sum(1 for x in range(10) for y in range(12) for z in range(h))
    small = len(range(4 * 3 * 2)) + len(range(3 * 6 * 2))
    return big - small

