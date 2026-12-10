"""ข้อ 13 — 600 g + 7 ขีด = 600 + 700 = 1,300 g (option 2).

The answer is grams + 100 × ขีด. ``check`` adds a ขีด at a time."""

PARAMS = {'g': 600, 'khit': 7}
ANSWER = 1300
VARIANTS = [{'khit': 4}, {'g': 850}, {'g': 75, 'khit': 12}]


def solve(g=600, khit=7):
    return g + 100 * khit


def check(g=600, khit=7):
    for _ in range(khit):
        g += 100
    return g
