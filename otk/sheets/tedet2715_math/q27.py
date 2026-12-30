"""ข้อ 27 — Each corner is 10 by 10 less a triangle 4 by 3.

``check`` takes the flowers from the square; b is the 7."""
PARAMS = {'b': 7}
ANSWER = 376
VARIANTS = [{'b': 6}]


def solve(b=7):
    wide = (29 - 9) // 2
    return 4 * (wide * (b + 3) - (wide - 6) * 3 // 2)


def check(b=7):
    high = b + 3
    cross = 9 * 29 + (29 - 2 * high) * (29 - 9)
    leg = 29 - 9 - 2 * 6                      # both triangles beside the strip
    return 29 * 29 - cross - 2 * leg * 3 // 2

