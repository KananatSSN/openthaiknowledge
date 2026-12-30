"""ข้อ 9 — 7 · (3 − 1) = 14 and 14 · (1 + 1).

``check`` builds both signs by adding; a is the 7."""
PARAMS = {'a': 7}
ANSWER = 28
VARIANTS = [{'a': 9}]


def solve(a=7):
    circle = lambda x, y: x * (y - 1)
    diamond = lambda x, y: x * (y + 1)
    assert (circle(3, 4), circle(5, 6), circle(7, 6), circle(3, 10)) == (9, 25, 35, 27)
    assert (diamond(3, 4), diamond(5, 6), diamond(7, 6), diamond(3, 10)) == (15, 35, 49, 33)
    return diamond(circle(a, 3), 1)


def check(a=7):
    circle = sum([a] * 3) - a
    return circle * 1 + circle

