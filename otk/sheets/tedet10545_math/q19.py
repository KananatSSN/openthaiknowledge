"""ข้อ 19 — The lines meet at 60° − 40°.

``check`` adds up the triangle under MN; a is the 60°."""
PARAMS = {'a': 60}
ANSWER = 160
VARIANTS = [{'a': 70}]


def solve(a=60):
    return 180 - (a - 40)


def check(a=60):
    # triangle with PQ: angles 40 and 180 − a, and the vertically opposite angle
    third = 180 - 40 - (180 - a)
    return (360 - 2 * third) // 2

