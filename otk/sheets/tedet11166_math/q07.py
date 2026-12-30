"""ข้อ 7 — Squares of 3, 6 and 9 cm.

``check`` adds the areas; s is the side of the small square."""
PARAMS = {'s': 3}
ANSWER = 135
VARIANTS = [{'s': 4}]


def solve(s=3):
    return (3 * s + 2 * s) * 3 * s


def check(s=3):
    middle = s + s
    big = middle + s
    return 2 * s ** 2 + middle ** 2 + big ** 2

