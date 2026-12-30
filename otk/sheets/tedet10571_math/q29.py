"""ข้อ 29 — The heights 15, 24, 27, 24, 15 hold 14 + 23 + 26 + 23 + 14 points.

``check`` tests all points; c is the 7."""
PARAMS = {'c': 7}
ANSWER = 100
VARIANTS = [{'c': 10}]


def solve(c=7):
    return sum(max(0, -3 * x * x + 12 * x + 8 + c - 1) for x in range(-9, 15))


def check(c=7):
    return sum(2 * x * x - 6 * x - 8 < y < -x * x + 6 * x + c for x in range(-20, 21) for y in range(-60, 61))

