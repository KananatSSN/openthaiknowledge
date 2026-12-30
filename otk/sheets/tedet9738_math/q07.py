"""ข้อ 7 — The triangle has two angles of 25°.

``check`` doubles the angle beside a vertical line; a is the 65°."""
PARAMS = {'a': 65}
ANSWER = 130
VARIANTS = [{'a': 60}]


def solve(a=65):
    return 180 - 2 * (90 - a)


def check(a=65):
    # a vertical line through A makes alternate angles with the sides
    return a + a

